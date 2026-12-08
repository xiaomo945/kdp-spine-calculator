import json
import tempfile
import unittest
from pathlib import Path

from kdp_calc import audit_pdf_page_box, compute_kdp_spec, main, min_inside_gutter_in, parse_trim, render_cover_svg


class TestKdpCalc(unittest.TestCase):
    def test_spine_and_300dpi_wrap_6x9_cream_200p(self):
        spec = compute_kdp_spec(6.0, 9.0, 200, paper="cream", interior_bleed=True)
        # 200 * 0.0025 = 0.5000 spine; width = 0.125 + 6 + 0.5 + 6 + 0.125 = 12.7500"
        self.assertAlmostEqual(spec.spine_in, 0.5, places=4)
        self.assertAlmostEqual(spec.cover_w_in, 12.75, places=4)
        self.assertAlmostEqual(spec.cover_h_in, 9.25, places=4)
        self.assertEqual(spec.cover_px_w_300, 3825)
        self.assertEqual(spec.cover_px_h_300, 2775)
        self.assertAlmostEqual(spec.interior_w_in, 6.125, places=4)
        self.assertAlmostEqual(spec.interior_h_in, 9.25, places=4)
        self.assertEqual(spec.min_gutter_in, 0.500)
        self.assertTrue(spec.spine_text_allowed)

    def test_spine_white_paper_no_bleed_thin_book(self):
        spec = compute_kdp_spec(5.5, 8.5, 60, paper="white", interior_bleed=False)
        self.assertAlmostEqual(spec.spine_in, 60 * 0.002252, places=6)
        self.assertEqual(spec.min_gutter_in, 0.375)
        self.assertEqual(spec.min_outside_margin_in, 0.250)
        self.assertFalse(spec.spine_text_allowed)
        self.assertAlmostEqual(spec.interior_w_in, 5.5, places=4)
        self.assertAlmostEqual(spec.interior_h_in, 8.5, places=4)

    def test_gutter_brackets_boundaries(self):
        self.assertEqual(min_inside_gutter_in(24), 0.375)
        self.assertEqual(min_inside_gutter_in(150), 0.375)
        self.assertEqual(min_inside_gutter_in(151), 0.500)
        self.assertEqual(min_inside_gutter_in(300), 0.500)
        self.assertEqual(min_inside_gutter_in(301), 0.625)
        self.assertEqual(min_inside_gutter_in(500), 0.625)
        self.assertEqual(min_inside_gutter_in(501), 0.750)
        self.assertEqual(min_inside_gutter_in(700), 0.750)
        self.assertEqual(min_inside_gutter_in(701), 0.875)
        self.assertEqual(min_inside_gutter_in(828), 0.875)
        with self.assertRaises(ValueError):
            min_inside_gutter_in(23)
        with self.assertRaises(ValueError):
            min_inside_gutter_in(829)

    def test_pdf_bleed_audit_detects_missing_bleed(self):
        spec = compute_kdp_spec(6.0, 9.0, 180, paper="white", interior_bleed=True)
        fail = audit_pdf_page_box(6.0, 9.0, spec)
        self.assertFalse(fail["pass"])
        self.assertIn("+0.125", fail["reasons"][0])
        ok = audit_pdf_page_box(6.125, 9.25, spec)
        self.assertTrue(ok["pass"])

    def test_cli_json_and_svg_export(self):
        with tempfile.TemporaryDirectory() as td:
            svg_p = Path(td) / "wrap.svg"
            rc = main(["--trim", "8.5x11", "--pages", "120", "--paper", "white", "--bleed", "--svg", str(svg_p), "--json"])
            self.assertEqual(rc, 0)
            svg = svg_p.read_text(encoding="utf-8")
            self.assertIn("ISBN BARCODE ZONE", svg)
            self.assertIn("FULL WRAP:", svg)

    def test_parse_trim_custom_and_invalid(self):
        self.assertEqual(parse_trim("6x9"), (6.0, 9.0))
        self.assertEqual(parse_trim("7.25x9.5"), (7.25, 9.5))
        with self.assertRaises(ValueError):
            parse_trim("bad-trim")


if __name__ == "__main__":
    unittest.main()
