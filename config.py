"""Configuration for Screen Translator."""

import os

# ── Hotkey ──────────────────────────────────────────
HOTKEY = "ctrl+shift+t"  # Trigger screenshot + translate

# ── Tesseract OCR ───────────────────────────────────
TESSERACT_CMD = os.environ.get(
    "TESSERACT_CMD",
    r"C:\Program Files\Tesseract-OCR\tesseract.exe",
)
OCR_LANG = "eng"  # OCR language (source text language)

# ── Translation ─────────────────────────────────────
TRANSLATE_SOURCE = "auto"   # auto-detect source language
TRANSLATE_TARGET = "zh-CN"  # translate to Simplified Chinese

# ── Overlay Window ──────────────────────────────────
OVERLAY_ALPHA = 0.92        # background opacity (0.0 ~ 1.0)
OVERLAY_FONT_FAMILY = "Microsoft YaHei"
OVERLAY_FONT_SIZE_SRC = 13  # source text font size
OVERLAY_FONT_SIZE_DST = 15  # translated text font size (bigger)
OVERLAY_BG_COLOR = "#1e1e2e"
OVERLAY_TEXT_COLOR_SRC = "#a0a0b0"
OVERLAY_TEXT_COLOR_DST = "#e0e0f0"
OVERLAY_WIDTH_MAX = 500     # max overlay width in px (auto-wraps)
OVERLAY_PADDING = 16
