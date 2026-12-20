from django.conf import settings
from django.test import TestCase
from django.urls import reverse
from django.utils.translation import override

from .models import Category, Condition, Reference


class LanguageTranslationTests(TestCase):

    def setUp(self):
        # Create a category
        self.category = Category.objects.create(
            name="Diseases",
            translations={
                "rw": {
                    "name": "Indwara"
                }
            }
        )

        # Create a condition
        self.malaria = Condition.objects.create(
            category=self.category,
            name="Malaria",
            summary="A disease caused by parasites",
            symptoms="Fever and headache",
            translations={
                "rw": {
                    "name": "Malariya",
                    "summary": "Indwara iterwa na parasite",
                    "symptoms": "Umuriro n'umutwe"
                }
            }
        )

    def test_english_language(self):
        with override("en"):
            response = self.client.get(
                reverse("condition_list")
            )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Malaria")

    def test_kinyarwanda_language(self):
        self.client.cookies[settings.LANGUAGE_COOKIE_NAME] = "rw"
        response = self.client.get(reverse("condition_list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Malariya")

    def test_english_search(self):
        with override("en"):
            response = self.client.get(
                reverse("condition_list"),
                {"q": "Malaria"}
            )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Malaria")

    def test_kinyarwanda_search(self):
        with override("rw"):
            response = self.client.get(
                reverse("condition_list"),
                {"q": "Malariya"}
            )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Malariya")

    def test_reference_crud(self):
        # Create reference
        response = self.client.post(
            reverse(
                "reference_create",
                args=[self.malaria.pk]
            ),
            {
                "title": "WHO fact sheet: Malaria",
                "publisher": "World Health Organization",
                "url": "https://www.who.int/news-room/fact-sheets/detail/malaria",
                "year": 2026,
            }
        )

        self.assertEqual(response.status_code, 302)

        reference = Reference.objects.get(
            title="WHO fact sheet: Malaria"
        )

        self.assertEqual(
            reference.condition,
            self.malaria
        )

        # Check reference on condition detail page
        response = self.client.get(
            reverse(
                "condition_detail",
                args=[self.malaria.pk]
            )
        )

        self.assertContains(response, "WHO fact sheet: Malaria")
        self.assertContains(response, "View source")

        # Delete reference
        response = self.client.get(
            reverse(
                "reference_delete",
                args=[reference.pk]
            )
        )

        self.assertEqual(response.status_code, 200)

        response = self.client.post(
            reverse(
                "reference_delete",
                args=[reference.pk]
            )
        )

        self.assertEqual(response.status_code, 302)

        self.assertFalse(
            Reference.objects.filter(
                pk=reference.pk
            ).exists()
        )

    def test_language_switcher(self):
        # Check English
        response = self.client.get(reverse("home"))

        self.assertContains(response, "EN")
        self.assertContains(response, "RW")
        self.assertNotContains(response, "FR")

        # Switch to Kinyarwanda
        response = self.client.post(
            reverse("set_language"),
            {
                "language": "rw",
                "next": reverse("home")
            }
        )

        self.assertEqual(response.status_code, 302)

        response = self.client.get(reverse("home"))

        self.assertContains(response, "Ahabanza")
        self.assertContains(
            response,
            "Sobanukirwa ubuzima bwawe"
        )

        # Switch back to English
        response = self.client.post(
            reverse("set_language"),
            {
                "language": "en",
                "next": reverse("home")
            }
        )

        self.assertEqual(response.status_code, 302)

        response = self.client.get(reverse("home"))

        self.assertContains(
            response,
            "Understand your health, one condition at a time"
        )

    def test_list_pages(self):
        urls = [
            reverse("home"),
            reverse("condition_list"),
            reverse("category_list"),
            reverse("organization_list"),
            reverse(
                "condition_detail",
                args=[self.malaria.pk]
            ),
            reverse(
                "category_detail",
                args=[self.category.pk]
            ),
            reverse(
                "condition_update",
                args=[self.malaria.pk]
            ),
            reverse(
                "reference_create",
                args=[self.malaria.pk]
            ),
        ]

        for url in urls:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 200)

        # Admin redirects visitors who are not logged in
        response = self.client.get("/admin/")
        self.assertEqual(response.status_code, 302)
