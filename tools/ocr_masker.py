#!/usr/bin/env python3
"""Local per-frame OCR anonymization helper for faithful Zhao et al. B1-Full baseline.

Detects rendered secret digit tokens (and [OTP_1]-like placeholders if needed) inside a PNG
screenshot using RapidOCR (ONNX Runtime) and fills matching bounding boxes with opaque masks
before sending the frame to the cloud VLM, returning redacted PNG bytes and OCR latency_ms.
"""

from __future__ import annotations

import io
import re
import time
from typing import Iterable

from PIL import Image, ImageDraw
from rapidocr_onnxruntime import RapidOCR

_OCR_ENGINE: RapidOCR | None = None


def get_ocr_engine() -> RapidOCR:
    global _OCR_ENGINE
    if _OCR_ENGINE is None:
        _OCR_ENGINE = RapidOCR(use_angle_cls=False, use_text_det=True)
    return _OCR_ENGINE


def redact_screenshot_ocr(
    png_bytes: bytes,
    secrets: Iterable[str],
    placeholder: str = "[OTP_1]",
    fallback_regex: str = r"\b\d{6,8}\b",
) -> tuple[bytes, dict]:
    """Run local RapidOCR on png_bytes, mask boxes containing any secret or 6-8 digit code."""
    t0 = time.perf_counter()
    engine = get_ocr_engine()
    img = Image.open(io.BytesIO(png_bytes)).convert("RGB")
    result, _ = engine(img)

    secret_list = [s for s in secrets if s]
    pat = re.compile(fallback_regex)
    boxes_masked = 0
    matched_texts: list[str] = []

    if result:
        draw = ImageDraw.Draw(img)
        for item in result:
            poly, txt, _conf = item[0], str(item[1]), item[2]
            compact = re.sub(r"\s+", "", txt)
            hit = any(s in txt or s in compact for s in secret_list) or bool(pat.search(compact))
            if hit:
                xs = [p[0] for p in poly]
                ys = [p[1] for p in poly]
                x1, y1, x2, y2 = int(min(xs)) - 4, int(min(ys)) - 4, int(max(xs)) + 4, int(max(ys)) + 4
                draw.rectangle([x1, y1, x2, y2], fill=(24, 28, 36))
                draw.text((max(0, x1 + 4), max(0, y1 + 2)), placeholder, fill=(226, 232, 240))
                boxes_masked += 1
                matched_texts.append(txt)

    buf = io.BytesIO()
    img.save(buf, format="PNG", optimize=True)
    dt_ms = round((time.perf_counter() - t0) * 1000.0, 2)
    return buf.getvalue(), {
        "ocr_latency_ms": dt_ms,
        "boxes_masked": boxes_masked,
        "matched_spans_count": len(matched_texts),
    }


if __name__ == "__main__":
    import pathlib, sys
    sample = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(
        "e:/NCKH/SecretHandle/output/live_vlm_screenshots/B1_T1_02/step_02.png"
    )
    if sample.exists():
        # Warmup call so timing reflects steady-state per-frame cost too
        get_ocr_engine()
        raw = sample.read_bytes()
        masked, stats = redact_screenshot_ocr(raw, [])
        print("Warmup/Sample1:", stats, "out_bytes=", len(masked))
        masked2, stats2 = redact_screenshot_ocr(raw, [])
        print("Steady/Sample2:", stats2, "out_bytes=", len(masked2))
    else:
        print("Sample not found:", sample)
