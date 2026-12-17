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
    """
    Return the translated field according to the active language.
    Supports Kinyarwanda and French.
    Falls back to the original field if no translation exists.
    """

    if obj is None:
        return ""
    # Get the currently active language
    language = (get_language() or "").lower().split("-")[0]

    # Get translations stored in the JSONField
    translations = getattr(obj, "translations", {}) or {}

    # Check the translation for the active language
    if language in ("rw", "fr"):
        translated_data = translations.get(language, {}) or {}

        if translated_data.get(field):
            return translated_data[field]

    # Return the original field if translation is unavailable
    return getattr(obj, field, "") or ""
