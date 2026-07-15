"""Floating overlay window — shows original text + translation."""

import tkinter as tk
from tkinter import font

from config import (
    OVERLAY_ALPHA,
    OVERLAY_BG_COLOR,
    OVERLAY_TEXT_COLOR_SRC,
    OVERLAY_TEXT_COLOR_DST,
    OVERLAY_FONT_FAMILY,
    OVERLAY_FONT_SIZE_SRC,
    OVERLAY_FONT_SIZE_DST,
    OVERLAY_WIDTH_MAX,
    OVERLAY_PADDING,
)


def show_overlay(
    root: tk.Tk,
    original: str,
    translated: str,
    x: int,
    y: int,
):
    """Show a floating window near (x, y). Blocking until dismissed.

    Args:
        root: The global tk root.
        original: OCR text.
        translated: Translated text.
        x, y: Screen coordinates to position near.
    """
    top = tk.Toplevel(root)
    top.overrideredirect(True)
    top.attributes("-topmost", True)
    top.attributes("-alpha", OVERLAY_ALPHA)
    top.configure(bg=OVERLAY_BG_COLOR)

    try:
        font_src = font.Font(family=OVERLAY_FONT_FAMILY, size=OVERLAY_FONT_SIZE_SRC)
        font_dst = font.Font(family=OVERLAY_FONT_FAMILY, size=OVERLAY_FONT_SIZE_DST)
    except Exception:
        font_src = font.Font(size=OVERLAY_FONT_SIZE_SRC)
        font_dst = font.Font(size=OVERLAY_FONT_SIZE_DST)

    pad = OVERLAY_PADDING
    max_w = OVERLAY_WIDTH_MAX - 2 * pad

    frame = tk.Frame(top, bg=OVERLAY_BG_COLOR)
    frame.pack(padx=pad, pady=pad)

    if original:
        lbl_src = tk.Label(
            frame, text=_truncate(original, 500),
            font=font_src, fg=OVERLAY_TEXT_COLOR_SRC, bg=OVERLAY_BG_COLOR,
            justify="left", wraplength=max_w,
        )
        lbl_src.pack(anchor="w")

        sep = tk.Frame(frame, height=1, bg="#444466")
        sep.pack(fill="x", pady=(8, 8))

    lbl_dst = tk.Label(
        frame, text=_truncate(translated, 800),
        font=font_dst, fg=OVERLAY_TEXT_COLOR_DST, bg=OVERLAY_BG_COLOR,
        justify="left", wraplength=max_w,
    )
    lbl_dst.pack(anchor="w")

    # Position
    top.update_idletasks()
    win_w = top.winfo_reqwidth()
    win_h = top.winfo_reqheight()
    screen_w = top.winfo_screenwidth()
    screen_h = top.winfo_screenheight()

    px = min(x, screen_w - win_w - 20)
    py = min(y + 20, screen_h - win_h - 40)
    px = max(10, px)
    py = max(10, py)

    top.geometry(f"+{px}+{py}")

    # Dismiss
    def dismiss(event=None):
        top.grab_release()
        top.destroy()

    top.bind("<Button-1>", dismiss)
    top.bind("<Escape>", dismiss)
    top.focus_set()
    top.grab_set()  # modal-like: all input goes to overlay until dismissed

    # Auto-dismiss after 30s
    top.after(30_000, dismiss)

    root.wait_window(top)


def _truncate(text: str, max_len: int) -> str:
    if len(text) <= max_len:
        return text
    return text[:max_len] + "…"
