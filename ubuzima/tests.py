cat > ubuzima/tests.py << 'EOF'
from django.test import TestCase
from django.urls import reverse
from django.utils.translation import override

from .models import Category, Condition, Organization, Reference


class LanguageTranslationTests(TestCase):

    def setUp(self):
        # Create a category
        self.category = Category.objects.create(
            name="Diseases",
            translations={
                "rw": {
                    "name": "Indwara"
                },
                "fr": {
                    "name": "Maladies"
                }
            }
        )

        # Create a condition
        self.condition = Condition.objects.create(
            category=self.category,
            name="Malaria",
            summary="A disease caused by parasites",
            symptoms="Fever and headache",
            translations={
                "rw": {
                    "name": "Malariya",
                    "summary": "Indwara iterwa na parasite",
                    "symptoms": "Umuriro n'umutwe"
                },
                "fr": {
                    "name": "Paludisme",
                    "summary": "Une maladie causée par des parasites",
                    "symptoms": "Fièvre et maux de tête"
                }
            }
        )
        # The tests below refer to the condition as self.malaria
        self.malaria = self.condition

    def switch_language(self, code, next_url):
        """Switch language the same way the website's language selector does."""
        return self.client.post(
            reverse("set_language"),
            {"language": code, "next": next_url},
        )

    def test_english_language(self):
        with override("en"):
            response = self.client.get(
                reverse("condition_list")
            )

        self.assertEqual(response.status_code, 200)

    def test_kinyarwanda_language(self):
        with override("rw"):
            response = self.client.get(
                reverse("condition_list")
            )

        self.assertEqual(response.status_code, 200)

    def test_french_language(self):
        with override("fr"):
            response = self.client.get(
                reverse("condition_list")
            )

        self.assertEqual(response.status_code, 200)

    def test_french_search(self):
        self.switch_language("fr", reverse("condition_list"))
        response = self.client.get(
            reverse("condition_list"),
            {"q": "Paludisme"}
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Paludisme")

    def test_kinyarwanda_search(self):
        self.switch_language("rw", reverse("condition_list"))
        response = self.client.get(
            reverse("condition_list"),
            {"q": "Malariya"}
        )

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

        # NOTE: the lines below were left over from an organization test
        # whose first half is missing. Kept here, commented out, until
        # that test is rebuilt.
        # organization.refresh_from_db()
        # self.assertEqual(organization.name, "National Health Service")
        # self.assertEqual(list(organization.conditions.all()), [])
        #
        # resp = self.client.post(reverse("organization_delete", args=[organization.pk]))
        # self.assertEqual(resp.status_code, 302)
        # self.assertFalse(Organization.objects.filter(pk=organization.pk).exists())
        # self.assertTrue(Condition.objects.filter(pk=self.malaria.pk).exists())

    def test_reference_crud(self):
        resp = self.client.post(
   .         reverse("reference_create", args=[self.malaria.pk]),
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
EOF
