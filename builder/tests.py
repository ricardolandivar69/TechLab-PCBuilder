from django.conf import settings
from django.test import SimpleTestCase, override_settings
from django.urls import reverse
from .catalog import DEFAULT_SELECTION

BASIC_FEATURES = {"name": "Basica", "compatibility_check": False, "power_estimate": False, "pdf_export": False}
PREMIUM_FEATURES = {"name": "Premium", "compatibility_check": True, "power_estimate": True, "pdf_export": True}


class BuilderViewsTests(SimpleTestCase):
    def test_home_loads(self):
        response = self.client.get(reverse("builder:home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "TechLab PCBuilder")

    def test_techlab_gallery_and_instagram_link(self):
        response = self.client.get(reverse("builder:home"))
        self.assertContains(response, "https://www.instagram.com/techlab.ec/")
        self.assertContains(response, "build-refrigeracion.png")
        self.assertContains(response, "Nuestros videos.")
        self.assertContains(response, "https://www.instagram.com/p/DFvv3eFxn2J/")
        self.assertContains(response, "realbuild-play")

    def test_health_returns_variant(self):
        response = self.client.get(reverse("health"))
        self.assertEqual(response.json()["variant"], settings.PRODUCT_VARIANT)

    def test_calculation_visible(self):
        response = self.client.post(reverse("builder:home"), DEFAULT_SELECTION)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "TOTAL ESTIMADO")
        self.assertContains(response, "Ryzen 5 5600")

    def test_invalid_component_rejected(self):
        data = {**DEFAULT_SELECTION, "cpu": "inventado"}
        response = self.client.post(reverse("builder:home"), data)
        self.assertEqual(response.status_code, 200)
        self.assertIn("cpu", response.context["form"].errors)

    @override_settings(PRODUCT_VARIANT="BASIC", PRODUCT_FEATURES=BASIC_FEATURES)
    def test_basic_disables_pdf(self):
        response = self.client.post(reverse("builder:quote_pdf"), DEFAULT_SELECTION)
        self.assertEqual(response.status_code, 403)

    @override_settings(PRODUCT_VARIANT="PREMIUM", PRODUCT_FEATURES=PREMIUM_FEATURES)
    def test_premium_downloads_pdf(self):
        response = self.client.post(reverse("builder:quote_pdf"), DEFAULT_SELECTION)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "application/pdf")
        self.assertTrue(response.content.startswith(b"%PDF"))

    @override_settings(PRODUCT_VARIANT="PREMIUM", PRODUCT_FEATURES=PREMIUM_FEATURES)
    def test_pdf_rejects_incompatible_build(self):
        data = {**DEFAULT_SELECTION, "motherboard": "b650m"}
        response = self.client.post(reverse("builder:quote_pdf"), data)
        self.assertEqual(response.status_code, 422)
        self.assertContains(response, "Socket incompatible", status_code=422)

    @override_settings(PRODUCT_VARIANT="PREMIUM", PRODUCT_FEATURES=PREMIUM_FEATURES)
    def test_premium_shows_compatibility(self):
        response = self.client.post(reverse("builder:home"), DEFAULT_SELECTION)
        self.assertContains(response, "Compatibilidad verificada")
