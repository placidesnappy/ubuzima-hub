"""Template helpers for language-aware model content.

UI strings use Django's normal gettext translations. Content written by editors
lives in a JSONField on each model, so this filter picks the Kinyarwanda version
when that language is active and falls back to the original text otherwise.
"""

from django import template
from django.utils.translation import get_language

register = template.Library()


@register.filter
def tr(obj, field):
    """Return ``obj.translations['rw'][field]`` in Kinyarwanda, else ``obj.field``."""
    if obj is None:
        return ""
    if (get_language() or "").lower().startswith("rw"):
        translations = getattr(obj, "translations", None) or {}
        kinyarwanda = translations.get("rw") or {}
        if kinyarwanda.get(field):
            return kinyarwanda[field]
    return getattr(obj, field, "") or ""
