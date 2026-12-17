"""Template helpers for language-aware model content.

UI strings use Django's normal gettext translations. Content written by editors
lives in a JSONField on each model, so this filter picks the Kinyarwanda version
when that language is active and falls back to the original text otherwise.
"""

from django import template
from django.utils.translation import get_language

register = template.Library()


@register.filter(name="tr")
def tr(obj, field):
    """Return content in the active language."""

    if obj is None:
        return ""

    language = (get_language() or "en").lower().split("-")[0]

    translations = getattr(obj, "translations", {}) or {}

    if language in ("rw", "fr"):
        translated_data = translations.get(language, {}) or {}

        translated_value = translated_data.get(field)

        if translated_value:
            return translated_value

    return getattr(obj, field, "") or ""
