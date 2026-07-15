"""Translation — translate text to Chinese using Google Translate."""

from deep_translator import GoogleTranslator

from config import TRANSLATE_SOURCE, TRANSLATE_TARGET


def translate(text: str, source: str = "auto", target: str | None = None) -> str:
    """Translate text to the target language.

    Args:
        text: Text to translate.
        source: Source language code (default: auto-detect).
        target: Target language code (default from config: zh-CN).

    Returns:
        Translated text string. Returns original text on failure.
    """
    if not text.strip():
        return ""

    target = target or TRANSLATE_TARGET

    try:
        translator = GoogleTranslator(source=source, target=target)
        result = translator.translate(text)
        return result
    except Exception as e:
        # Fallback: return original text with error prefix
        return f"[翻译失败] {text}\n({e})"
