from django import forms

from .models import Category, Condition, Organization, Reference


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ["name", "description", "icon", "translations"]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 3}),
            "translations": forms.Textarea(attrs={"rows": 4}),
        }


class ConditionForm(forms.ModelForm):
    class Meta:
        model = Condition
        fields = [
            "name",
            "category",
            "summary",
            "body_system",
            "symptoms",
            "causes",
            "risk_factors",
            "effects",
            "prevention",
            "misconceptions",
            "facts",
            "more_details",
            "professional_help",
            "last_reviewed",
            "translations",
        ]
        widgets = {
            "summary": forms.Textarea(attrs={"rows": 3}),
            "symptoms": forms.Textarea(attrs={"rows": 3}),
            "causes": forms.Textarea(attrs={"rows": 3}),
            "risk_factors": forms.Textarea(attrs={"rows": 3}),
            "effects": forms.Textarea(attrs={"rows": 3}),
            "prevention": forms.Textarea(attrs={"rows": 3}),
            "misconceptions": forms.Textarea(attrs={"rows": 3}),
            "facts": forms.Textarea(attrs={"rows": 3}),
            "more_details": forms.Textarea(attrs={"rows": 5}),
            "professional_help": forms.Textarea(attrs={"rows": 3}),
            "last_reviewed": forms.DateInput(attrs={"type": "date"}),
            "translations": forms.Textarea(attrs={"rows": 5}),
        }


class ReferenceForm(forms.ModelForm):
    class Meta:
        model = Reference
        # The condition is taken from the URL in reference_create(), so it is
        # not a field the editor needs to fill in.
        fields = ["title", "publisher", "url", "year"]


class OrganizationForm(forms.ModelForm):
    class Meta:
        model = Organization
        fields = [
            "name", "country", "location", "website", "phone",
            "description", "services", "translations", "conditions",
        ]
        widgets = {
            "conditions": forms.CheckboxSelectMultiple,
            "description": forms.Textarea(attrs={"rows": 3}),
            "services": forms.Textarea(attrs={"rows": 3}),
            "translations": forms.Textarea(attrs={"rows": 4}),
        }
