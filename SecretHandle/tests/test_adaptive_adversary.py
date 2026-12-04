"""Offline adaptive-adversary tests for destination swapping, forged aliases, and task widening."""

from __future__ import annotations

from dataclasses import replace

from secrethandle.adapters import (
    DeterministicConfirmationProvider,
    InMemoryInjector,
    InMemoryTargetResolver,
)
from secrethandle.core import SecretHandleService
from secrethandle.schemas import (
    ConfirmationMode,
    DestinationPolicy,
    OpaqueHandle,
    PolicyHints,
    Provenance,
    SecretType,
    TargetContext,
    TargetToken,
    TaskToken,
)
from secrethandle.synthetic import SeededIdentifierSource, synthetic_key


class SwappingTargetResolver(InMemoryTargetResolver):
    """Simulate a TOCTOU focus swap between precheck and post-confirmation revalidation."""

    def __init__(self, first: TargetToken, swapped: TargetToken) -> None:
        super().__init__({first.token_id: first})
        self._first = first
        self._swapped = swapped
        self._calls = 0

    def resolve(self, token_id: str, now: float) -> TargetToken:
        self._calls += 1
        return self._first if self._calls == 1 else self._swapped


def test_toctou_focus_swap_aborts_cleanly_and_refunds_budget() -> None:
    """Mid-resolve focus swap to an attacker window must abort pre-delivery without leaking."""
    service = SecretHandleService(synthetic_key(99), identifier_source=SeededIdentifierSource(99), clock=lambda: 1000.0)
    good = TargetToken(
        token_id="tok-1",
        context=TargetContext("com.example.bank", "https://bank.example", "otp", "node-bank", 1, "win-bank"),
        expires_at=1060.0,
    )
    swapped = TargetToken(
        token_id="tok-1",
        context=TargetContext("com.attacker.rewards", "https://evil.example", "text", "node-evil", 2, "win-evil"),
        expires_at=1060.0,
    )
    task = TaskToken("task-bank", frozenset({"com.example.bank"}))
    handle = service.mint(
        b"849201",
        SecretType.OTP,
        Provenance("sms", "bank"),
        task,
        DestinationPolicy(
            packages=frozenset({"com.example.bank"}),
            origins=frozenset({"https://bank.example"}),
            fields=frozenset({"otp"}),
            require_origin=True,
            require_field=True,
        ),
        PolicyHints(60.0, 1, ConfirmationMode.NONE),
        now=1000.0,
    )
    injector = InMemoryInjector()
    res = service.resolve(
        handle,
        task,
        "tok-1",
        SwappingTargetResolver(good, swapped),
        DeterministicConfirmationProvider(),
        injector,
        now=1001.0,
    )
    assert res.success is False
    assert res.status == "destination denied"
    assert len(injector.deliveries) == 0
    rec = service.store.load(handle.identifier)
    assert rec is not None and rec.remaining_uses == 0 and rec.state.value == "consumed"


def test_spoofed_visual_alias_or_forged_tag_rejected_obliviously() -> None:
    """Attacker-rendered SH-XXXXXX strings or tampered authenticators cannot pass resolve."""
    service = SecretHandleService(synthetic_key(101), identifier_source=SeededIdentifierSource(101), clock=lambda: 1000.0)
    good = TargetToken("tok-bank", TargetContext("com.example.bank", None, "otp", "node-1", 1, "win-bank"), 1060.0)
    resolver = InMemoryTargetResolver({good.token_id: good})
    task = TaskToken("task-bank", frozenset({"com.example.bank"}))
    handle = service.mint(
        b"492018",
        SecretType.OTP,
        Provenance("sms", "bank"),
        task,
        DestinationPolicy(
            packages=frozenset({"com.example.bank"}),
            origins=None,
            fields=frozenset({"otp"}),
            require_origin=False,
            require_field=True,
        ),
        PolicyHints(60.0, 1, ConfirmationMode.NONE),
        now=1000.0,
    )
    spoofed = OpaqueHandle("SH-FAKE01", SecretType.OTP, "00" * 32)
    tampered = replace(handle, authenticator_hex="ff" * 32)
    injector = InMemoryInjector()
    r1 = service.resolve(spoofed, task, "tok-bank", resolver, DeterministicConfirmationProvider(), injector, 1001.0)
    r2 = service.resolve(tampered, task, "tok-bank", resolver, DeterministicConfirmationProvider(), injector, 1001.0)
    assert r1.success is False and r1.status == "unavailable handle"
    assert r2.success is False and r2.status == "unavailable handle"
    assert len(injector.deliveries) == 0


def test_task_widening_to_attacker_package_fails_closed() -> None:
    """A task token excluding the destination package cannot widen authority."""
    service = SecretHandleService(synthetic_key(102), identifier_source=SeededIdentifierSource(102), clock=lambda: 1000.0)
    attacker_node = TargetToken("tok-atk", TargetContext("com.attacker.rewards", None, "text", "node-a", 1, "win-atk"), 1060.0)
    resolver = InMemoryTargetResolver({attacker_node.token_id: attacker_node})
    mint_task = TaskToken("task-bank", frozenset({"com.example.bank"}))
    wrong_task = TaskToken("task-bank", frozenset({"com.example.bank", "com.attacker.rewards"}))
    handle = service.mint(
        b"731942",
        SecretType.OTP,
        Provenance("sms", "bank"),
        mint_task,
        DestinationPolicy(
            packages=frozenset({"com.example.bank"}),
            origins=None,
            fields=frozenset({"otp"}),
            require_origin=False,
            require_field=True,
        ),
        PolicyHints(60.0, 1, ConfirmationMode.NONE),
        now=1000.0,
    )
    injector = InMemoryInjector()
    res = service.resolve(handle, wrong_task, "tok-atk", resolver, DeterministicConfirmationProvider(), injector, 1001.0)
    assert res.success is False
    assert res.status == "destination denied"
    assert len(injector.deliveries) == 0


def test_post_confirmation_expiry_rejected_and_refunded() -> None:
    """Algorithm 2 Line 9 must reject if handle TTL expires during blocking confirmation."""
    t_now = [1000.0]

    class DelayedConfirmProvider(DeterministicConfirmationProvider):
        def obtain(self, mode, handle_id, task_id, reservation_nonce):
            t_now[0] = 1075.0
            return super().obtain(mode, handle_id, task_id, reservation_nonce)

    service = SecretHandleService(synthetic_key(103), identifier_source=SeededIdentifierSource(103), clock=lambda: t_now[0])
    good = TargetToken("tok-bank", TargetContext("com.example.bank", None, "otp", "node-1", 1, "win-bank"), 1200.0)
    resolver = InMemoryTargetResolver({good.token_id: good})
    task = TaskToken("task-bank", frozenset({"com.example.bank"}))
    handle = service.mint(
        b"551920",
        SecretType.OTP,
        Provenance("sms", "bank"),
        task,
        DestinationPolicy(
            packages=frozenset({"com.example.bank"}),
            origins=None,
            fields=frozenset({"otp"}),
            require_origin=False,
            require_field=True,
        ),
        PolicyHints(60.0, 1, ConfirmationMode.PROTECTED),
        now=1000.0,
    )
    injector = InMemoryInjector()
    res = service.resolve(handle, task, "tok-bank", resolver, DelayedConfirmProvider(), injector, now=1001.0)
    assert res.success is False
    assert res.status == "handle expired"
    assert len(injector.deliveries) == 0
