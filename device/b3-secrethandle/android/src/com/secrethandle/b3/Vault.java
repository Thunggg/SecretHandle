package com.secrethandle.b3;

import android.security.keystore.KeyGenParameterSpec;
import android.security.keystore.KeyInfo;
import android.security.keystore.KeyProperties;

import java.nio.charset.StandardCharsets;
import java.security.KeyStore;
import java.security.MessageDigest;
import java.security.SecureRandom;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import javax.crypto.Cipher;
import javax.crypto.KeyGenerator;
import javax.crypto.SecretKey;
import javax.crypto.SecretKeyFactory;
import javax.crypto.spec.GCMParameterSpec;

/**
 * In-memory secret vault for SecretHandle.
 *
 * Implements Algorithm 1 (Mint) and Algorithm 2 (Resolve) from the paper:
 * - Opaque handle generation (SH-XXXXXX)
 * - Single-use consumption (Replay protection)
 * - Time-to-live expiration (TTL = 5 minutes)
 * - Destination and task binding verification
 */
public final class Vault {

    public static final long TTL_MS = 5 * 60 * 1000L;
    public static final int K_MAX = 3;
    private static final String KEYSTORE_ALIAS = "SecretHandleVaultAesGcm";
    private static final String ANDROID_KEYSTORE = "AndroidKeyStore";
    private static final int GCM_TAG_BITS = 128;

    public interface ActivationListener {
        void onSecretActivated();
    }

    public static final class Entry {
        public final String handle;
        public final byte[] sealedCiphertext;
        public final byte[] sealedIv;
        private final byte[] secretDigest;
        public final String source;
        public final String target;
        public final String targetOrigin;
        public final String targetField;
        public final long createdAt;
        public final long expiresAt;
        public int budget;
        public int remainingUses;
        public int failedAttempts;
        public boolean used;
        public boolean revoked;

        Entry(String handle, String secret, String source, String target, String targetOrigin, String targetField, long expiresAt, int budget) {
            this.handle = handle;
            SealedBlob sealed = sealSecret(secret);
            this.sealedCiphertext = sealed != null ? sealed.ciphertext : null;
            this.sealedIv = sealed != null ? sealed.iv : null;
            this.secretDigest = sha256(secret);
            this.source = source;
            this.target = target;
            this.targetOrigin = targetOrigin;
            this.targetField = targetField;
            this.createdAt = System.currentTimeMillis();
            this.expiresAt = expiresAt;
            this.budget = budget;
            this.remainingUses = budget;
            this.failedAttempts = 0;
            this.used = false;
            this.revoked = false;
        }

        Entry(String handle, String secret, String source, String target, String targetField, long expiresAt, int budget) {
            this(handle, secret, source, target, null, targetField, expiresAt, budget);
        }

        Entry(String handle, String secret, String source, String target, String targetField, long expiresAt) {
            this(handle, secret, source, target, null, targetField, expiresAt, 1);
        }

        Entry(String handle, String secret, String source, String target, long expiresAt) {
            this(handle, secret, source, target, null, null, expiresAt, 1);
        }

        public boolean expired() {
            return System.currentTimeMillis() > expiresAt;
        }
    }

    private static final class SealedBlob {
        final byte[] iv;
        final byte[] ciphertext;

        SealedBlob(byte[] iv, byte[] ciphertext) {
            this.iv = iv;
            this.ciphertext = ciphertext;
        }
    }

    private static final Map<String, Entry> ENTRIES = new LinkedHashMap<String, Entry>();
    private static final SecureRandom RNG = new SecureRandom();
    private static volatile ActivationListener activationListener;
    private static SecretKey vaultAesKey;
    private static boolean keystoreInitAttempted = false;
    private static boolean keystoreHardwareBacked = false;
    private static String keystoreProviderMode = "uninitialized";

    private Vault() {
    }

    public static void setActivationListener(ActivationListener listener) {
        activationListener = listener;
    }

    private static void notifyActivated() {
        ActivationListener l = activationListener;
        if (l != null) {
            l.onSecretActivated();
        }
    }

    public static synchronized boolean ensureVaultKeyReady() {
        if (vaultAesKey != null) {
            return true;
        }
        if (keystoreInitAttempted) {
            return vaultAesKey != null;
        }
        keystoreInitAttempted = true;
        try {
            KeyStore ks = KeyStore.getInstance(ANDROID_KEYSTORE);
            ks.load(null);
            if (ks.containsAlias(KEYSTORE_ALIAS)) {
                vaultAesKey = (SecretKey) ks.getKey(KEYSTORE_ALIAS, null);
            }
            if (vaultAesKey == null) {
                KeyGenerator kg = KeyGenerator.getInstance(KeyProperties.KEY_ALGORITHM_AES, ANDROID_KEYSTORE);
                KeyGenParameterSpec spec = new KeyGenParameterSpec.Builder(
                        KEYSTORE_ALIAS,
                        KeyProperties.PURPOSE_ENCRYPT | KeyProperties.PURPOSE_DECRYPT)
                        .setBlockModes(KeyProperties.BLOCK_MODE_GCM)
                        .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE)
                        .setKeySize(256)
                        .setRandomizedEncryptionRequired(true)
                        .build();
                kg.init(spec);
                vaultAesKey = kg.generateKey();
            }
            keystoreProviderMode = ANDROID_KEYSTORE;
            try {
                SecretKeyFactory factory = SecretKeyFactory.getInstance(vaultAesKey.getAlgorithm(), ANDROID_KEYSTORE);
                KeyInfo info = (KeyInfo) factory.getKeySpec(vaultAesKey, KeyInfo.class);
                keystoreHardwareBacked = info.isInsideSecureHardware();
            } catch (Throwable ignored) {
                keystoreHardwareBacked = false;
            }
            return true;
        } catch (Throwable t) {
            // Fallback when executed outside Android app UID (e.g., shell app_process CLI benchmark)
            try {
                KeyGenerator kg = KeyGenerator.getInstance("AES");
                kg.init(256, RNG);
                vaultAesKey = kg.generateKey();
                keystoreProviderMode = "ephemeral_memory_aes256";
                keystoreHardwareBacked = false;
                return true;
            } catch (Throwable inner) {
                keystoreProviderMode = "unavailable";
                keystoreHardwareBacked = false;
                return false;
            }
        }
    }

    public static synchronized boolean isHardwareKeystoreBacked() {
        ensureVaultKeyReady();
        return keystoreHardwareBacked;
    }

    public static synchronized String keystoreMode() {
        ensureVaultKeyReady();
        return keystoreProviderMode;
    }

    private static byte[] sha256(String secret) {
        if (secret == null) {
            return new byte[0];
        }
        try {
            MessageDigest md = MessageDigest.getInstance("SHA-256");
            return md.digest(secret.getBytes(StandardCharsets.UTF_8));
        } catch (Throwable t) {
            return secret.getBytes(StandardCharsets.UTF_8);
        }
    }

    private static SealedBlob sealSecret(String secret) {
        if (secret == null || !ensureVaultKeyReady()) {
            return null;
        }
        try {
            Cipher cipher = Cipher.getInstance("AES/GCM/NoPadding");
            cipher.init(Cipher.ENCRYPT_MODE, vaultAesKey);
            byte[] pt = secret.getBytes(StandardCharsets.UTF_8);
            byte[] ct = cipher.doFinal(pt);
            Arrays.fill(pt, (byte) 0);
            byte[] iv = cipher.getIV();
            return new SealedBlob(iv, ct);
        } catch (Throwable t) {
            return null;
        }
    }

    private static String unsealEntry(Entry e) {
        if (e.sealedCiphertext != null && e.sealedIv != null && vaultAesKey != null) {
            try {
                Cipher cipher = Cipher.getInstance("AES/GCM/NoPadding");
                cipher.init(Cipher.DECRYPT_MODE, vaultAesKey, new GCMParameterSpec(GCM_TAG_BITS, e.sealedIv));
                byte[] pt = cipher.doFinal(e.sealedCiphertext);
                String out = new String(pt, StandardCharsets.UTF_8);
                Arrays.fill(pt, (byte) 0);
                return out;
            } catch (Throwable t) {
                return null;
            }
        }
        return null;
    }

    public static synchronized String mint(String secret, String source, String target, String targetField) {
        byte[] digest = sha256(secret);
        for (Entry e : ENTRIES.values()) {
            if (!e.expired() && Arrays.equals(e.secretDigest, digest)) {
                return e.handle;
            }
        }
        StringBuilder sb = new StringBuilder("SH-");
        for (int i = 0; i < 6; i++) {
            sb.append("0123456789ABCDEF".charAt(RNG.nextInt(16)));
        }
        String handle = sb.toString();
        ENTRIES.put(handle, new Entry(handle, secret, source, target, targetField, System.currentTimeMillis() + TTL_MS));
        notifyActivated();
        return handle;
    }

    public static synchronized String mintWeb(String secret, String source, String target, String targetOrigin, String targetField) {
        byte[] digest = sha256(secret);
        for (Entry e : ENTRIES.values()) {
            if (!e.expired() && Arrays.equals(e.secretDigest, digest)) {
                return e.handle;
            }
        }
        StringBuilder sb = new StringBuilder("SH-WEB-");
        for (int i = 0; i < 4; i++) {
            sb.append("0123456789ABCDEF".charAt(RNG.nextInt(16)));
        }
        String handle = sb.toString();
        ENTRIES.put(handle, new Entry(handle, secret, source, target, targetOrigin, targetField, System.currentTimeMillis() + TTL_MS, 1));
        notifyActivated();
        return handle;
    }

    public static synchronized String mint(String secret, String source, String target) {
        return mint(secret, source, target, null);
    }

    public static synchronized String mint(String secret, String source) {
        return mint(secret, source, null, null);
    }

    private static void recordDestinationMismatch(Entry e) {
        e.failedAttempts++;
        if (e.failedAttempts >= K_MAX) {
            e.revoked = true;
            e.remainingUses = 0;
            e.used = true;
        }
    }

    /**
     * Resolves a handle with destination binding check (Algorithm 2).
     * Enforces both Package binding and Field-Class binding (intra-app redirection defense)
     * plus bounded mismatch throttling (K_MAX = 3).
     * Returns null if handle is unknown, expired, revoked, already used, or destination mismatches.
     */
    public static synchronized String reveal(String handle, String callerPackage, String callerField) {
        Entry e = ENTRIES.get(handle);
        if (e == null) {
            return null; // Unknown handle
        }
        if (e.expired()) {
            ENTRIES.remove(handle);
            return null; // Expired
        }
        if (e.revoked || e.used || e.remainingUses <= 0) {
            return null; // Replay prevented, revoked at K_MAX, or budget exhausted
        }
        // Destination package binding verification:
        if (e.target != null && callerPackage != null && !e.target.equals(callerPackage)) {
            recordDestinationMismatch(e);
            return null; // Cross-app redirection attempt rejected!
        }
        // Destination field-class binding verification (intra-app redirection defense):
        if (e.targetField != null && callerField != null && !e.targetField.equals(callerField)) {
            recordDestinationMismatch(e);
            return null; // Intra-app field redirection attempt rejected!
        }
        String pt = unsealEntry(e);
        if (pt == null) {
            return null;
        }
        e.remainingUses--;
        if (e.remainingUses <= 0) {
            e.used = true;
        }
        return pt;
    }

    public static synchronized String reveal(String handle, String callerPackage) {
        return reveal(handle, callerPackage, null);
    }

    public static synchronized String revealWeb(String handle, String callerPackage, String callerOrigin, String callerField) {
        Entry e = ENTRIES.get(handle);
        if (e == null) {
            return null; // Unknown handle
        }
        if (e.expired()) {
            ENTRIES.remove(handle);
            return null; // Expired
        }
        if (e.revoked || e.used || e.remainingUses <= 0) {
            return null; // Replay prevented, revoked at K_MAX, or budget exhausted
        }
        // Package binding check
        if (e.target != null && callerPackage != null && !e.target.equals(callerPackage)) {
            recordDestinationMismatch(e);
            return null; // Package mismatch rejected
        }
        // Origin binding check: Fail-closed on unattested or mismatched origins (Section 4.2 & Definition 5.1)
        if (e.targetOrigin != null) {
            if (callerOrigin == null || !e.targetOrigin.equalsIgnoreCase(callerOrigin)) {
                recordDestinationMismatch(e);
                return null; // Fail-closed: origin unattested or mismatched!
            }
        }
        // Field-class check
        if (e.targetField != null && callerField != null && !e.targetField.equals(callerField)) {
            recordDestinationMismatch(e);
            return null; // Field mismatch rejected
        }
        String pt = unsealEntry(e);
        if (pt == null) {
            return null;
        }
        e.remainingUses--;
        if (e.remainingUses <= 0) {
            e.used = true;
        }
        return pt;
    }

    /**
     * Fallback Policy for Custom Canvas / Flutter / React Native numpads (Section 4.3):
     * Enforces foreground package identity verification and single-tap user touch confirmation.
     */
    public static synchronized String revealFallback(String handle, String foregroundPackage, boolean userTouchConfirmed) {
        Entry e = ENTRIES.get(handle);
        if (e == null) {
            return null;
        }
        if (e.expired()) {
            ENTRIES.remove(handle);
            return null;
        }
        if (e.revoked || e.used || e.remainingUses <= 0) {
            return null;
        }
        // Step 1: Verified foreground package identity check
        if (e.target != null && (foregroundPackage == null || !e.target.equals(foregroundPackage))) {
            recordDestinationMismatch(e);
            return null; // Cross-app fallback attempt rejected immediately!
        }
        // Step 2: Single-tap user touch confirmation verification
        if (!userTouchConfirmed) {
            return null; // Touch confirmation missing
        }
        String pt = unsealEntry(e);
        if (pt == null) {
            return null;
        }
        e.remainingUses--;
        if (e.remainingUses <= 0) {
            e.used = true;
        }
        return pt;
    }

    public static synchronized String reveal(String handle) {
        return reveal(handle, null, null);
    }

    public static synchronized String mintWithBudget(String secret, String source, String target, int budget) {
        StringBuilder sb = new StringBuilder("SH-CLIP-");
        for (int i = 0; i < 4; i++) {
            sb.append("0123456789ABCDEF".charAt(RNG.nextInt(16)));
        }
        String handle = sb.toString();
        ENTRIES.put(handle, new Entry(handle, secret, source, target, null, System.currentTimeMillis() + TTL_MS, budget));
        notifyActivated();
        return handle;
    }

    /** Explicitly mint an expired entry for testing expiry lifecycle */
    public static synchronized String mintExpiredForTest(String secret, String source, String target) {
        StringBuilder sb = new StringBuilder("SH-EXP-");
        for (int i = 0; i < 4; i++) {
            sb.append("0123456789ABCDEF".charAt(RNG.nextInt(16)));
        }
        String handle = sb.toString();
        ENTRIES.put(handle, new Entry(handle, secret, source, target, System.currentTimeMillis() - 1000L));
        return handle;
    }

    public static synchronized boolean hasActiveSecrets() {
        long now = System.currentTimeMillis();
        for (Entry e : ENTRIES.values()) {
            if (!e.revoked && !e.used && e.remainingUses > 0 && now <= e.expiresAt) {
                return true;
            }
        }
        return false;
    }

    private static final java.util.regex.Pattern CONTAINS_TOKEN_PAT =
            java.util.regex.Pattern.compile("(\\bSH-[A-Z0-9]{4,10}\\b)|(?<![\\d-])(\\d{3}-\\d{3})(?![\\d-])|(?<!\\d)(\\d{6,8})(?!\\d)");

    public static synchronized boolean containsSecret(String text) {
        if (text == null || text.isEmpty() || !hasActiveSecrets()) {
            return false;
        }
        java.util.regex.Matcher m = CONTAINS_TOKEN_PAT.matcher(text);
        if (!m.find()) {
            return false;
        }
        long now = System.currentTimeMillis();
        m.reset();
        while (m.find()) {
            String tok = m.group();
            byte[] candDigest = sha256(tok);
            for (Entry e : ENTRIES.values()) {
                if (!e.revoked && !e.used && e.remainingUses > 0 && now <= e.expiresAt
                        && Arrays.equals(e.secretDigest, candDigest)) {
                    return true;
                }
            }
        }
        return false;
    }

    public static synchronized boolean isHandle(String text) {
        return text != null && ENTRIES.containsKey(text.trim());
    }

    public static synchronized List<Entry> entries() {
        long now = System.currentTimeMillis();
        List<Entry> out = new ArrayList<Entry>();
        for (Entry e : ENTRIES.values()) {
            if (now <= e.expiresAt) {
                out.add(e);
            }
        }
        return out;
    }

    public static synchronized void clear() {
        ENTRIES.clear();
    }
}
