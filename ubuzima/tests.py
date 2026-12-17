import json
from datetime import date

from django.test import TestCase
from django.urls import reverse

from .models import Category, Condition, Organization, Reference


class UbuzimaHubTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(
            name="Respiratory",
            description="Conditions affecting breathing.",
            icon="🫁",
            translations={
                "rw": {
                    "name": "Ubuhumekero",
                    "description": "Indwara zubuhumekero.",
                }
            },
        )
        self.malaria = Condition.objects.create(
            category=self.category,
            name="Malaria",
            summary="A parasitic infection spread by mosquitoes.",
            body_system="Blood and liver",
            symptoms="Fever and chills.",
            causes="Plasmodium parasite.",
            risk_factors="Sleeping without a treated net.",
            effects="Severe anaemia if left untreated.",
            prevention="Use an insecticide-treated net.",
            misconceptions="Myth: it is caused by cold weather.",
            facts="Fact: it is caused by a parasite.",
            more_details="The parasite develops in the liver before entering the blood.",
            professional_help="Seek a blood test if fever develops.",
            last_reviewed=date(2026, 6, 30),
            translations={
                "rw": {
                    "name": "Malariya",
                    "summary": "Indwara iterwa na parasite ikwirakwizwa n'umubu.",
                    "symptoms": "Umuriro n'ubukonje.",
                    "risk_factors": "Kuryama mu buriri bufite umuti.",
                }
            },
        )

    def switch_language(self, language, next_url):
        return self.client.post(
            reverse("set_language"), {"language": language, "next": next_url}
        )

    def test_category_crud(self):
        translations = json.dumps(
            {"rw": {"name": "Ubuzima bw'igifu", "description": "Indwara z'igifu."}}
        )
        resp = self.client.post(
            reverse("category_create"),
            {
                "name": "Digestive",
                "description": "Gut health",
                "icon": "🥗",
                "translations": translations,
            },
        )
        self.assertEqual(resp.status_code, 302)
        category = Category.objects.get(name="Digestive")
        self.assertEqual(category.icon, "🥗")
        self.assertEqual(category.translations["rw"]["name"], "Ubuzima bw'igifu")

        resp = self.client.get(reverse("category_detail", args=[category.pk]))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Gut health")

        resp = self.client.post(
            reverse("category_update", args=[category.pk]),
            {
                "name": "Digestive system",
                "description": "Updated",
                "icon": "🩺",
                "translations": translations,
            },
        )
        self.assertEqual(resp.status_code, 302)
        category.refresh_from_db()
        self.assertEqual(category.name, "Digestive system")
        self.assertEqual(category.icon, "🩺")

        resp = self.client.post(reverse("category_delete", args=[category.pk]))
        self.assertEqual(resp.status_code, 302)
        self.assertFalse(Category.objects.filter(pk=category.pk).exists())

    def test_condition_crud_and_search(self):
        translations = json.dumps(
            {
                "rw": {
                    "name": "Ibinyabuzima by'Ibihe",
                    "summary": "Indwara yandura y'ubuhumekero.",
                    "symptoms": "Umuriro n'inkorora.",
                }
            }
        )
        resp = self.client.post(
            reverse("condition_create"),
            {
                "category": self.category.pk,
                "name": "Influenza",
                "summary": "A contagious viral infection.",
                "body_system": "Lungs",
                "symptoms": "Fever and cough.",
                "causes": "Influenza viruses.",
                "risk_factors": "Crowded indoor spaces.",
                "effects": "Pneumonia in some people.",
                "prevention": "Vaccination and hand washing.",
                "misconceptions": "It is not the same as a cold.",
                "facts": "It usually starts suddenly.",
                "more_details": "Viruses change each season.",
                "professional_help": "Seek care if breathing is difficult.",
                "last_reviewed": "2026-06-30",
                "translations": translations,
            },
        )
        self.assertEqual(resp.status_code, 302)
        condition = Condition.objects.get(name="Influenza")
        self.assertEqual(condition.category, self.category)
        self.assertEqual(
            condition.translations["rw"]["name"], "Ibinyabuzima by'Ibihe"
        )

        resp = self.client.get(reverse("condition_detail", args=[condition.pk]))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Common symptoms")
        self.assertContains(resp, "Risk factors")
        self.assertContains(resp, "Deeper understanding")
        self.assertContains(resp, "When to seek professional help")
        self.assertContains(resp, "Sources & further reading")
        self.assertContains(resp, "Educational only")
        self.assertContains(resp, "/static/ubuzima/style.css")

        # Kinyarwanda switches both the UI strings and the JSON content
        self.switch_language("rw", reverse("condition_detail", args=[condition.pk]))
        resp = self.client.get(reverse("condition_detail", args=[condition.pk]))
        # Apostrophes are escaped in HTML, so assert the distinctive part.
        self.assertContains(resp, "Ibinyabuzima")
        self.assertContains(resp, "Ibimenyetso bisanzwe")
        self.switch_language("en", reverse("condition_list"))

        resp = self.client.post(
            reverse("condition_update", args=[condition.pk]),
            {
                "category": self.category.pk,
                "name": "Flu",
                "summary": "Updated summary.",
                "symptoms": "Fever.",
                "causes": "Virus.",
                "translations": translations,
            },
        )
        self.assertEqual(resp.status_code, 302)
        condition.refresh_from_db()
        self.assertEqual(condition.name, "Flu")
        self.assertEqual(condition.summary, "Updated summary.")

        # Search matches the English name/summary and the Kinyarwanda JSON
        other = Category.objects.create(name="Skin")
        Condition.objects.create(
            category=other,
            name="Eczema",
            summary="A skin condition.",
            symptoms="Dry skin",
            causes="Various factors",
        )
        resp = self.client.get(reverse("condition_list"), {"q": "eczema"})
        self.assertContains(resp, "Eczema")
        self.assertNotContains(resp, "Malaria")

        self.switch_language("rw", reverse("condition_list"))
        resp = self.client.get(reverse("condition_list"), {"q": "Malariya"})
        self.assertContains(resp, "Malariya")
        self.assertContains(resp, "Shakisha")  # Kinyarwanda UI label
        self.switch_language("en", reverse("condition_list"))

        resp = self.client.get(
            reverse("condition_list"), {"category": str(other.pk)}
        )
        self.assertContains(resp, "Eczema")
        self.assertNotContains(resp, "Malaria")

        resp = self.client.get(reverse("condition_delete", args=[condition.pk]))
        self.assertEqual(resp.status_code, 200)
        resp = self.client.post(reverse("condition_delete", args=[condition.pk]))
        self.assertEqual(resp.status_code, 302)
        self.assertFalse(Condition.objects.filter(pk=condition.pk).exists())

    def test_organization_crud_with_many_to_many(self):
        translations = json.dumps(
            {"rw": {"name": "Minisiteri y'Ubuzima", "services": "Serivisi z'ubuzima."}}
        )
        resp = self.client.post(
            reverse("organization_create"),
            {
                "name": "Ministry of Health",
                "country": "Rwanda",
                "location": "Kigali",
                "website": "https://example.org",
                "phone": "+250 000 000 000",
                "description": "Public health information.",
                "services": "National health guidance.",
                "translations": translations,
                "conditions": [self.malaria.pk],
            },
        )
        self.assertEqual(resp.status_code, 302)
        organization = Organization.objects.get(name="Ministry of Health")
        # form.save_m2m() in the view links the ticked conditions
        self.assertEqual(list(organization.conditions.all()), [self.malaria])

        resp = self.client.get(reverse("organization_detail", args=[organization.pk]))
        self.assertContains(resp, "Malaria")
        self.assertContains(resp, "National health guidance.")

        resp = self.client.get(reverse("condition_detail", args=[self.malaria.pk]))
        self.assertContains(resp, "Ministry of Health")  # reverse side

        self.switch_language("rw", reverse("organization_detail", args=[organization.pk]))
        resp = self.client.get(reverse("organization_detail", args=[organization.pk]))
        self.assertContains(resp, "Minisiteri y")
        self.switch_language("en", reverse("organization_list"))

        resp = self.client.post(
            reverse("organization_update", args=[organization.pk]),
            {
                "name": "National Health Service",
                "country": "Rwanda",
                "description": "Updated.",
                "translations": translations,
                "conditions": [],
            },
        )
        self.assertEqual(resp.status_code, 302)
        organization.refresh_from_db()
        self.assertEqual(organization.name, "National Health Service")
        self.assertEqual(list(organization.conditions.all()), [])

        resp = self.client.post(reverse("organization_delete", args=[organization.pk]))
        self.assertEqual(resp.status_code, 302)
        self.assertFalse(Organization.objects.filter(pk=organization.pk).exists())
        self.assertTrue(Condition.objects.filter(pk=self.malaria.pk).exists())

    def test_reference_crud(self):
        resp = self.client.post(
            reverse("reference_create", args=[self.malaria.pk]),
            {
                "title": "WHO fact sheet: Malaria",
                "publisher": "World Health Organization",
                "url": "https://www.who.int/news-room/fact-sheets/detail/malaria",
                "year": 2026,
            },
        )
        self.assertEqual(resp.status_code, 302)
        reference = Reference.objects.get(title="WHO fact sheet: Malaria")
        self.assertEqual(reference.condition, self.malaria)

        resp = self.client.get(reverse("condition_detail", args=[self.malaria.pk]))
        self.assertContains(resp, "WHO fact sheet: Malaria")
        self.assertContains(resp, "View source")

        resp = self.client.get(reverse("reference_delete", args=[reference.pk]))
        self.assertEqual(resp.status_code, 200)
        resp = self.client.post(reverse("reference_delete", args=[reference.pk]))
        self.assertEqual(resp.status_code, 302)
        self.assertFalse(Reference.objects.filter(pk=reference.pk).exists())

    def test_language_switcher(self):
        resp = self.client.get(reverse("home"))
        self.assertContains(resp, "Understand your health, one condition at a time")
        self.assertContains(resp, "Health conditions")

        resp = self.switch_language("rw", reverse("home"))
        self.assertEqual(resp.status_code, 302)
        resp = self.client.get(reverse("home"))
        self.assertContains(resp, "Sobanukirwa ubuzima bwawe")
        self.assertContains(resp, "Ahabanza")
        self.assertContains(resp, "Malariya")  # translated JSON content

        self.switch_language("en", reverse("home"))
        resp = self.client.get(reverse("home"))
        self.assertContains(resp, "Understand your health, one condition at a time")

    def test_list_pages(self):
        urls = [
            reverse("home"),
            reverse("condition_list"),
            reverse("category_list"),
            reverse("organization_list"),
            reverse("condition_detail", args=[self.malaria.pk]),
            reverse("category_detail", args=[self.category.pk]),
            reverse("condition_update", args=[self.malaria.pk]),
            reverse("reference_create", args=[self.malaria.pk]),
        ]
        for url in urls:
            with self.subTest(url=url):
                self.assertEqual(self.client.get(url).status_code, 200)

        self.assertEqual(self.client.get("/admin/").status_code, 302)
