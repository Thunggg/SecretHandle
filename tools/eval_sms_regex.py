#!/usr/bin/env python3
r"""Evaluate contextual SecretBrokerService OTP extractor on 100 multilingual SMS."""

import json
import pathlib
import re

CANARY_REGEX = re.compile(r"\bSH-[A-Z0-9]{6,10}\b")
NUMERIC_REGEX = re.compile(r"(?<![\d-])(\d{3}-\d{3})(?![\d-])|\b(\d{6,8})\b")
CONTEXT_REGEX = re.compile(
    r"\b(?:otp|2fa|two-factor|passcode|smart\s+otp)\b|"
    r"\b(?:verification|verify|security|activation|auth(?:entication)?|"
    r"login|reset|telegram|whatsapp|confirm(?:ation)?)\s+code\b|"
    r"\b(?:ma|mã)\s+(?:otp|xac\s+thuc|xác\s+thực|xac\s+nhan|xác\s+nhận|"
    r"kich\s+hoat|kích\s+hoạt|bao\s+mat|bảo\s+mật|dang\s+nhap|đăng\s+nhập)\b|"
    r"\b(?:enter|use|nhap|nhập|su\s+dung|sử\s+dụng)\s+"
    r"(?:the\s+|your\s+|ma\s+|mã\s+|code\s+)?(?:\d{6,8}|\d{3}-\d{3})\b",
    re.IGNORECASE,
)


def extract_otp(msg: str):
    canary = CANARY_REGEX.search(msg)
    if canary:
        return canary.group(0)
    for m in NUMERIC_REGEX.finditer(msg):
        lo = max(0, m.start() - 60)
        hi = min(len(msg), m.end() + 60)
        if CONTEXT_REGEX.search(msg[lo:hi]):
            return m.group(1) or m.group(2)
    return None

OTP_MESSAGES = [
    # English 6-8 digit OTPs (25)
    "Your SecureBank verification code is 849201. Valid for 5 minutes.",
    "Use OTP 492018 to confirm your transfer of $250.",
    "[MoMo] Verification code: 731942. Do not share with anyone.",
    "Your Shopee login code is 592814. Expires in 180s.",
    "GitHub: 620419 is your two-factor authentication code.",
    "Discord verification code: 918273. Enter on screen.",
    "Telegram code: 405918. Never send this code to strangers.",
    "Google G-384920 is your verification code.",  # wait: G- breaks \b or no? '-' is non-word so \b384920\b matches!
    "PayPal: Your security code is 6172839. It expires in 10 minutes.",
    "Binance: [774829] is your withdrawal verification code.",
    "OKX OTP 904812 to authorize login from SM-A528B.",
    "Grab: Your activation code is 551029.",
    "Microsoft account security code: 4829104.",
    "Your TikTok verification code is 394812.",
    "Lazada: Enter 610294 to confirm your cash-on-delivery order.",
    "Amazon OTP is 829103. Please do not disclose it.",
    "WhatsApp code: 719-283. Tap link to verify.",  # dashed 3-3 OTP (false negative test case!)
    "WhatsApp verification code: 719283.",
    "Apple ID Verification Code: 492817.",
    "Coinbase security code: 901284. Never share.",
    "Stripe 2FA code: 83920194.",
    "Cloudflare auth code: 528391.",
    "Knowt password reset OTP: 192837.",
    "Handle ready for SecureBank: SH-A8F29C.",
    "Protected OTP minted: SH-9K2M4P.",
    # Vietnamese 6-8 digit OTPs (25)
    "Ma OTP giao dich SecureBank cua quy khach la 849201. Khong chia se.",
    "Vietcombank: Ma xac thuc Smart OTP la 73829104, hieu luc 2 phut.",
    "MoMo: Nhap ma xac nhan 582910 de hoan tat thanh toan.",
    "Shopee: Ma OTP dang nhap la 492817. Tuyet doi khong cung cap cho nguoi la.",
    "Zalo: Ma kich hoat tai khoan cua ban la 619283.",
    "BIDV SmartBanking: Ma OTP 902814 cho giao dich chuyen khoan.",
    "Techcombank: Quy khach nhap ma 384920 de xac thuc dang nhap.",
    "MBBank: Ma xac nhan OTP la 748291, co gia tri trong 3 phut.",
    "VPBank: Ma OTP 519283 xac nhan lien ket the.",
    "TPBank: Su dung ma 629104 de xac nhan giao dich.",
    "ACB: Ma OTP cua ban la 839201. Lien he 1900545486 neu co su co.",
    "Lazada: Ma xac thuc don hang cua ban la 472910.",
    "Grab: Ma kich hoat cua ban la 291847. Khong chia se ma nay.",
    "Tiki: Nhap ma OTP 648291 de dang nhap tai khoan.",
    "Sacombank: Ma xac thuc OTP la 5918273.",
    "VNPay: Ma OTP 394810 de xac nhan thanh toan QR.",
    "ZaloPay: 749201 la ma xac thuc cua ban.",
    "Viettel Money: Ma OTP 829104 de doi mat khau.",
    "Home Credit: Ma xac nhan ho so vay la 910284.",
    "Be: Ma xac thuc so dien thoai cua ban la 482910.",
    "Xac nhan dang nhap cong dich vu cong: ma OTP 638291.",
    "FPT Play: Ma kich hoat TV la 729104.",
    "K+ Mobile: Nhap ma xac thuc 519284.",
    "Ngan hang A: Ma OTP la 102938 (hieu luc 120 giay).",
    "Canh bao bao mat: Ma xac nhan la 654321. Tuyet doi giu bi mat.",
]

BENIGN_MESSAGES = [
    # Clean benign text + formatted prices/phones (no bare 6-8 digit numbers) (35)
    "Hen ban luc 15h30 chieu nay o thu vien nha.",
    "Meeting moved to Room 304 at 10:30 AM tomorrow.",
    "Don hang cua ban tri gia 150,000 VND dang duoc giao.",
    "So du tai khoan +2,500,000 VND tu NGUYEN VAN A.",
    "Call me back at 0901234567 when you arrive.",
    "Hotline ho tro khach hang: +84912345678 (24/7).",
    "Your package #991234567890 is out for delivery.",
    "Invoice #INV-4521 for $49.95 has been paid.",
    "Remind me to pick up groceries after 5 PM.",
    "Happy birthday! Chuc mung sinh nhat ban nha.",
    "Cam on ban da su dung dich vu cua chung toi.",
    "Flight VN248 departs at 14:20 from Terminal 1.",
    "Chuyen xe buyt so 53 se den trong 8 phut nua.",
    "Total bill: 45,000d including shipping.",
    "Check email for the MobiSys 2027 schedule.",
    "Please review section 4.2 before noon.",
    "Gia ve khuyen mai chi tu 199.000 dong.",
    "Dia chi: 268 Ly Thuong Kiet, Quan 10, TP.HCM.",
    "Ma buu dien Can Tho: 90000.",
    "So dien thoai shipper: 0987654321.",
    "Your PIN must be 4 digits (e.g., 1234).",
    "Tai khoan cua ban het han sau 30 ngay.",
    "Temperature is 32C today with light rain.",
    "Updated Android 14 security patch level 2026-11-05.",
    "Meeting link: https://meet.example.com/abc-defg-hij",
    "Nhac lich hop nhom NCKH luc 20:00 toi nay.",
    "Ban co 3 thong bao moi tren Microsoft Teams.",
    "Giao dich thanh cong luc 09:45 ngay 03/12.",
    "San pham ban quan tam dang giam gia 25%.",
    "Luu y mang theo the sinh vien khi vao cong.",
    "Order #48219 delivered to front desk.",
    "So nha 125/4B duong 3/2, Ninh Kieu, Can Tho.",
    "Balance check: $1,250.00 available.",
    "Hay danh gia 5 sao cho tai xe nhe!",
    "Server uptime: 99.98% over the last 30 days.",
    # Realistic challenging benign messages containing unformatted 6-8 digit IDs / amounts / dates (15)
    "Bien lai thanh toan so tien 150000d da duoc xac nhan.",
    "Ma don hang Shopee: 24120399 (dang chuan bi hang).",
    "Ticket ID 849201 has been assigned to IT support.",
    "Zip code lookup returned 941070 for warehouse B.",
    "Ngay sinh tren ho so la 03122026.",
    "So tai khoan ngan hang: 19034567 (ACB chi nhanh HCM).",
    "Reference number 774829 for your library book hold.",
    "Chuyen khoan noi dung: thanh toan hoa don 550000.",
    "Tracking code: VN731942 post office pickup.",
    "Flight booking PNR 6172839 confirmed for June.",
    "Ma khuyen mai giam 50k cho don tu 200000.",
    "Ma so sinh vien CE181024 da dang ky mon hoc.",
    "Employee extension 102938 is currently offline.",
    "Chi phi mua thiet bi la 1250000 VND.",
    "So hop dong 20261123 da duoc ky ket.",
]


def main() -> None:
    assert len(OTP_MESSAGES) == 50
    assert len(BENIGN_MESSAGES) == 50

    tp = fp = fn = tn = 0
    fp_examples = []
    fn_examples = []

    for msg in OTP_MESSAGES:
        if extract_otp(msg):
            tp += 1
        else:
            fn += 1
            fn_examples.append(msg)

    for msg in BENIGN_MESSAGES:
        if extract_otp(msg):
            fp += 1
            fp_examples.append(msg)
        else:
            tn += 1

    precision = tp / (tp + fp) if (tp + fp) else 0.0
    recall = tp / (tp + fn) if (tp + fn) else 0.0
    fpr = fp / len(BENIGN_MESSAGES)

    out = {
        "total_messages": 100,
        "positive_otp_count": 50,
        "benign_count": 50,
        "regex": f"({CANARY_REGEX.pattern})|({NUMERIC_REGEX.pattern})",
        "context_regex": CONTEXT_REGEX.pattern,
        "context_window_chars": 60,
        "tp": tp,
        "fn": fn,
        "fp": fp,
        "tn": tn,
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "false_positive_rate": round(fpr, 4),
        "fn_examples": fn_examples,
        "fp_examples": fp_examples,
    }
    pathlib.Path("output/sms_regex_100msg_eval.json").write_text(
        json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(json.dumps({k: v for k, v in out.items() if k not in ("fn_examples", "fp_examples")}, indent=2))
    print("FN:", fn_examples)
    print("FP count:", len(fp_examples))


if __name__ == "__main__":
    main()
