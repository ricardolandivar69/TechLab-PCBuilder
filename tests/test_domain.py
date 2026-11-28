import unittest
from builder.catalog import DEFAULT_SELECTION
from builder.domain import calculate_build, estimate_power
from product_config import get_features


class DomainTests(unittest.TestCase):
    def test_componentes_agregados_por_angel(self):
        from builder.catalog import get_product
        gpu = get_product("gpu", "rtx_4070_super")
        ssd = get_product("storage", "nvme_4tb")
        self.assertEqual(gpu["watts"], 220)
        self.assertEqual(gpu["price"], 620)
        self.assertEqual(ssd["price"], 250)

    def test_componentes_de_angel_en_ambas_variantes(self):
        selection = {**DEFAULT_SELECTION, "gpu": "rtx_4070_super", "storage": "nvme_4tb"}
        for premium in (False, True):
            with self.subTest(premium=premium):
                result = calculate_build(selection, premium=premium)
                self.assertTrue(result["compatible"])
                self.assertEqual(result["total"], 1274)
                self.assertEqual(result["expected_watts"], 365)

    def test_basic_valid_build_and_total(self):
        result = calculate_build(DEFAULT_SELECTION)
        self.assertTrue(result["compatible"])
        self.assertEqual(result["total"], 999)

    def test_premium_valid_build(self):
        result = calculate_build(DEFAULT_SELECTION, premium=True)
        self.assertTrue(result["compatible"])
        self.assertEqual(result["issues"], [])

    def test_cpu_socket_incompatibility(self):
        choices = {**DEFAULT_SELECTION, "cpu": "ryzen_7600"}
        result = calculate_build(choices, premium=True)
        self.assertTrue(any("Socket" in issue for issue in result["issues"]))

    def test_ddr_incompatibility(self):
        choices = {**DEFAULT_SELECTION, "ram": "ddr5_16"}
        result = calculate_build(choices, premium=True)
        self.assertTrue(any("Memoria" in issue for issue in result["issues"]))

    def test_case_size_incompatibility(self):
        choices = {**DEFAULT_SELECTION, "motherboard": "b550_atx"}
        result = calculate_build(choices, premium=True)
        self.assertTrue(any("Gabinete" in issue for issue in result["issues"]))

    def test_insufficient_psu(self):
        choices = {**DEFAULT_SELECTION, "cpu": "i5_12400f", "motherboard": "b660m", "gpu": "rtx_4070", "psu": "psu_450"}
        result = calculate_build(choices, premium=True)
        self.assertTrue(any("Fuente insuficiente" in issue for issue in result["issues"]))

    def test_psu_estimation(self):
        cpu = {"watts": 65}
        gpu = {"watts": 115}
        expected, suggested = estimate_power(cpu, gpu)
        self.assertEqual(expected, 260)
        self.assertEqual(suggested, 338)

    def test_invalid_id_rejected(self):
        with self.assertRaises(ValueError):
            calculate_build({**DEFAULT_SELECTION, "cpu": "invalid"}, premium=True)

    def test_basic_omits_compatibility_rules(self):
        choices = {**DEFAULT_SELECTION, "cpu": "ryzen_7600", "ram": "ddr5_16"}
        self.assertTrue(calculate_build(choices, premium=False)["compatible"])
        self.assertFalse(calculate_build(choices, premium=True)["compatible"])

    def test_new_graphics_variants_in_catalog(self):
        from builder.catalog import get_product
        for gpu_id in ("rtx_3060_asus_dual", "rtx_3060ti_asus_rog", "rtx_4060_aorus"):
            with self.subTest(gpu_id=gpu_id):
                gpu = get_product("gpu", gpu_id)
                self.assertGreater(gpu["watts"], 0)
                self.assertGreater(gpu["price"], 0)

    def test_quote_total_recalculates_for_custom_gpu(self):
        selection = {**DEFAULT_SELECTION, "gpu": "rtx_3060_asus_dual"}
        build = calculate_build(selection, premium=True)
        self.assertTrue(build["compatible"])
        self.assertEqual(build["total"], 730)

    def test_variants_have_different_flags(self):
        self.assertFalse(get_features("BASIC")["pdf_export"])
        self.assertTrue(get_features("PREMIUM")["pdf_export"])

    def test_cpu_without_igpu_warning(self):
        choices = {**DEFAULT_SELECTION, "gpu": "no_gpu"}
        result = calculate_build(choices, premium=True)
        self.assertTrue(any("graficos integrados" in issue for issue in result["issues"]))


if __name__ == "__main__":
    unittest.main()
