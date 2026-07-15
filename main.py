"""Screen Translator — global hotkey screenshot + OCR + translate to Chinese.

Usage:
    python main.py

Press Ctrl+Shift+T to capture a screen region, OCR it, and translate to Chinese.
The result appears as a floating overlay. Click it to dismiss.

Requirements: Run as Administrator for global hotkey support on Windows.
Exit: Ctrl+C in terminal.
"""

import sys
import threading
import tkinter as tk
import traceback

import keyboard

from config import HOTKEY
from screenshot import RegionSelector
from ocr import recognize
from translator import translate
from overlay import show_overlay


_root: tk.Tk | None = None
_busy = threading.Lock()


def main():
    global _root

    _root = tk.Tk()
    _root.withdraw()
    _root.title("Screen Translator")

    try:
        keyboard.add_hotkey(HOTKEY, _on_hotkey)
        print(f"🟢 Screen Translator running. Press {HOTKEY.upper()} to translate.")
        print("   (Run as Administrator if hotkey doesn't work)")
        print("   (Ctrl+C in this terminal to exit)")
    except Exception as e:
        print(f"❌ Failed to register hotkey: {e}")
        sys.exit(1)

    try:
        _root.mainloop()
    except KeyboardInterrupt:
        print("\n👋 Bye.")
    finally:
        keyboard.unhook_all()


def _on_hotkey():
    """Called from keyboard hook thread. Schedule work on tk thread."""
    if not _busy.acquire(blocking=False):
        return  # still processing previous

    if _root:
        _root.after(0, _run_workflow)

    _busy.release()


def _run_workflow():
    """Main workflow: screenshot → OCR → translate → overlay. Runs on tk thread."""
    with _busy:
        try:
            # 1. Select region
            selector = RegionSelector(_root)
            image = selector.run()
            if image is None:
                print("⏹  Cancelled.")
                return

            # 2. OCR
            print("🔍 OCR...", end=" ", flush=True)
            text = recognize(image)
            if not text:
                print("(no text found)")
                return
            print(f"→ {len(text)} chars")

            # 3. Translate
            print("🌐 Translating...", end=" ", flush=True)
            result = translate(text)
            print("→ done")

            # 4. Position overlay at current mouse
            cx = _root.winfo_pointerx()
            cy = _root.winfo_pointery()

            # 5. Show
            show_overlay(_root, text, result, cx, cy)

        except Exception as e:
            print(f"❌ Error: {e}")
            traceback.print_exc()


if __name__ == "__main__":
    main()
