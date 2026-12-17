from django.db import models
from django.utils.translation import gettext_lazy as _


class Category(models.Model):
    name = models.CharField(_("name"), max_length=100, unique=True)
    description = models.TextField(_("description"), blank=True)
    icon = models.CharField(
        _("icon (emoji)"),
        max_length=10,
        blank=True,
        help_text=_("A small emoji shown on category cards, e.g. 🫁."),
    )
    translations = models.JSONField(
        _("Content translations"),
        default=dict,
        blank=True,
        help_text=_(
            'e.g. {"rw": {"name": "..."}, '
            '"fr": {"name": "..."}}'
        ),
    )

    class Meta:
        ordering = ["name"]
        verbose_name_plural = _("categories")

    def __str__(self):
        return self.name


class Condition(models.Model):
    name = models.CharField(_("name"), max_length=200, unique=True)
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="conditions",
        verbose_name=_("category"),
    )
    summary = models.TextField(
        _("quick overview"), help_text=_("Short overview for quick understanding.")
    )
    body_system = models.CharField(
        _("body system"),
        max_length=100,
        blank=True,
        help_text=_("Body system or area affected (e.g. Respiratory system)."),
    )
    symptoms = models.TextField(_("symptoms"), help_text=_("Common signs and symptoms."))
    causes = models.TextField(
        _("causes"), help_text=_("Known causes and contributing factors.")
    )
    risk_factors = models.TextField(
        _("risk factors"), blank=True, help_text=_("Factors that raise the chance of illness.")
    )
    effects = models.TextField(
        _("effects and complications"),
        blank=True,
        help_text=_("How the condition can affect the body over time."),
    )
    prevention = models.TextField(
        _("prevention"), blank=True, help_text=_("Evidence-based prevention or risk reduction.")
    )
    misconceptions = models.TextField(
        _("common misconceptions"), blank=True,
        help_text=_("Common misunderstandings about this condition."),
    )
    facts = models.TextField(
        _("facts"), blank=True, help_text=_("Evidence-based clarifications and key facts.")
    )
    more_details = models.TextField(
        _("deeper understanding"),
        blank=True,
        help_text=_("Expanded educational material and research notes."),
    )
    professional_help = models.TextField(
        _("when to seek professional help"),
        blank=True,
        help_text=_("Guidance on when an assessment by a professional is appropriate."),
    )
    translations = models.JSONField(
        _("Kinyarwanda translation"),
        default=dict,
        blank=True,
        help_text=_('e.g. {"rw": {"name": "...", "summary": "..."}}'),
    )
    last_reviewed = models.DateField(_("last reviewed"), null=True, blank=True)
    created_at = models.DateTimeField(_("created at"), auto_now_add=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Reference(models.Model):
    """An authoritative source linked to a condition."""

    condition = models.ForeignKey(
        Condition,
        on_delete=models.CASCADE,
        related_name="reference_list",
        verbose_name=_("condition"),
    )
    title = models.CharField(_("title"), max_length=200)
    publisher = models.CharField(_("publisher"), max_length=120, blank=True)
    url = models.URLField(_("link"), blank=True)
    year = models.PositiveIntegerField(_("year"), null=True, blank=True)

    class Meta:
        ordering = ["publisher", "title"]

    def __str__(self):
        return self.title


class Organization(models.Model):
    name = models.CharField(_("name"), max_length=200)
    country = models.CharField(_("country"), max_length=100, default="Rwanda")
    location = models.CharField(_("location"), max_length=200, blank=True)
    website = models.URLField(_("website"), blank=True)
    phone = models.CharField(_("phone"), max_length=40, blank=True)
    description = models.TextField(_("description"), blank=True)
    services = models.TextField(
        _("services offered"), blank=True, help_text=_("What this organization can help with.")
    )
    translations = models.JSONField(
        _("Kinyarwanda translation"),
        default=dict,
        blank=True,
        help_text=_('e.g. {"rw": {"name": "...", "description": "..."}}'),
    )
    conditions = models.ManyToManyField(
        Condition,
        related_name="organizations",
        blank=True,
        verbose_name=_("conditions"),
        help_text=_("Health conditions this organization can help with."),
    )

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name
