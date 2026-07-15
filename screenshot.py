"""Screenshot region selector — fullscreen overlay with drag-to-select."""

import tkinter as tk
from PIL import ImageGrab, Image, ImageTk


class RegionSelector:
    """Display a fullscreen overlay and let the user drag to select a region.

    Uses the existing tk root (passed in). Shows a Toplevel fullscreen overlay.
    Returns a PIL Image of the selected region, or None if cancelled (ESC).
    """

    def __init__(self, root: tk.Tk):
        self.root = root

        # State
        self.start_x: int | None = None
        self.start_y: int | None = None
        self.rect_id: int | None = None
        self.result: Image.Image | None = None
        self._top: tk.Toplevel | None = None
        self._canvas: tk.Canvas | None = None

    def run(self) -> Image.Image | None:
        """Open the overlay, block until user selects or cancels. Returns PIL Image or None."""
        self._build_overlay()
        self.root.wait_window(self._top)
        return self.result

    # ── Overlay Construction ──────────────────────────────────────

    def _build_overlay(self):
        """Create the fullscreen overlay Toplevel."""
        top = tk.Toplevel(self.root)

        # Capture screen dimensions BEFORE going fullscreen
        screen_w = top.winfo_screenwidth()
        screen_h = top.winfo_screenheight()

        # Capture full screen screenshot
        screenshot = ImageGrab.grab(all_screens=True)

        top.attributes("-fullscreen", True)
        top.attributes("-topmost", True)
        top.attributes("-alpha", 0.55)
        top.configure(bg="black", cursor="cross")

        canvas = tk.Canvas(
            top, width=screen_w, height=screen_h,
            bg="black", highlightthickness=0,
        )
        canvas.pack(fill="both", expand=True)

        # Show screenshot as background
        self._tk_image = ImageTk.PhotoImage(screenshot)
        canvas.create_image(0, 0, anchor="nw", image=self._tk_image, tags="bg")

        # Dark stipple overlay
        canvas.create_rectangle(
            0, 0, screen_w, screen_h,
            fill="black", stipple="gray50", outline="", tags="dark",
        )

        # Selection rectangle (hidden initially)
        self.rect_id = canvas.create_rectangle(
            0, 0, 0, 0,
            outline="#4fc3f7", width=2, dash=(6, 4), tags="sel",
        )

        # Bind events
        canvas.bind("<ButtonPress-1>", self._on_press)
        canvas.bind("<B1-Motion>", self._on_drag)
        canvas.bind("<ButtonRelease-1>", lambda e: self._on_release(e, screenshot))
        top.bind("<Escape>", lambda e: self._cancel())

        top.focus_set()
        self._top = top
        self._canvas = canvas
        self._screen_w = screen_w
        self._screen_h = screen_h
        self._screenshot = screenshot

    # ── Event Handlers ────────────────────────────────────────────

    def _on_press(self, event):
        self.start_x = event.x
        self.start_y = event.y
        self._top.attributes("-alpha", 0.3)

    def _on_drag(self, event):
        if self.start_x is None or self._canvas is None:
            return
        x1, y1 = self.start_x, self.start_y
        x2, y2 = event.x, event.y
        self._canvas.coords(self.rect_id, x1, y1, x2, y2)
        self._redraw_dark(x1, y1, x2, y2)

    def _redraw_dark(self, x1, y1, x2, y2):
        """Redraw dark overlay with a 'hole' for the selection."""
        canvas = self._canvas
        w = self._screen_w
        h = self._screen_h
        canvas.delete("dark")
        # use four rectangles around the selection
        canvas.create_rectangle(0, 0, w, y1, fill="black",
                                stipple="gray50", outline="", tags="dark")
        canvas.create_rectangle(0, y2, w, h, fill="black",
                                stipple="gray50", outline="", tags="dark")
        canvas.create_rectangle(0, y1, x1, y2, fill="black",
                                stipple="gray50", outline="", tags="dark")
        canvas.create_rectangle(x2, y1, w, y2, fill="black",
                                stipple="gray50", outline="", tags="dark")

    def _on_release(self, event, screenshot: Image.Image):
        if self.start_x is None:
            return
        x1, y1 = self.start_x, self.start_y
        x2, y2 = event.x, event.y
        x1, x2 = sorted([x1, x2])
        y1, y2 = sorted([y1, y2])

        if x2 - x1 < 10 or y2 - y1 < 10:
            return  # too small, ignore

        self.result = screenshot.crop((x1, y1, x2, y2))
        self._top.destroy()

    def _cancel(self):
        self.result = None
        self._top.destroy()
