"""Template helpers for English and Kinyarwanda content."""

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

    if language == "rw":
        translated_data = translations.get("rw", {}) or {}

        translated_value = translated_data.get(field)

        if translated_value:
            return translated_value

    # English is the default language.
    return getattr(obj, field, "") or ""
