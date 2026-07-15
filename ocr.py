"""OCR — extract text from an image using Tesseract."""

import pytesseract
from PIL import Image

from config import TESSERACT_CMD, OCR_LANG


def configure():
    """Set Tesseract executable path."""
    pytesseract.pytesseract.tesseract_cmd = TESSERACT_CMD


def recognize(image: Image.Image, lang: str | None = None) -> str:
    """Run OCR on a PIL Image and return recognized text.

    Args:
        image: PIL Image to OCR.
        lang: Tesseract language code (default from config).

    Returns:
        Recognized text string (stripped). Empty string if nothing found.
    """
    configure()
    text = pytesseract.image_to_string(image, lang=lang or OCR_LANG)
    return text.strip()
