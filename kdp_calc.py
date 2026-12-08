#!/usr/bin/env python3
"""
Amazon KDP Paperback Spine, Cover Wrap, Gutter & PDF Bleed Calculator (Zero-Dependency CLI).

Verified official Amazon KDP specs:
- White paper thickness: 0.002252 in/page
- Cream paper thickness: 0.002500 in/page
- Standard/Premium Color paper thickness: 0.002347 in/page
- Paperback cover wrap bleed: 0.125 in on top, bottom, outside edges
- Interior bleed addition: +0.125 in width (outer edge only), +0.250 in height (top & bottom)
- Minimum inside gutter margin by page range (24-828 pages)
"""
from __future__ import annotations

import argparse
import json
import math
from dataclasses import dataclass
from pathlib import Path
from typing import Any

PAPER_THICKNESS_IN: dict[str, float] = {
    "white": 0.002252,
    "cream": 0.002500,
    "standard-color": 0.002347,
    "premium-color": 0.002347,
}

KDP_TRIMS_IN: dict[str, tuple[float, float]] = {
    "5x8": (5.0, 8.0),
    "5.06x7.81": (5.06, 7.81),
    "5.25x8": (5.25, 8.0),
    "5.5x8.5": (5.5, 8.5),
    "6x9": (6.0, 9.0),
    "6.14x9.21": (6.14, 9.21),
    "6.69x9.61": (6.69, 9.61),
    "7x10": (7.0, 10.0),
    "7.44x9.69": (7.44, 9.69),
    "7.5x9.25": (7.5, 9.25),
    "8x10": (8.0, 10.0),
    "8.25x6": (8.25, 6.0),
    "8.25x8.25": (8.25, 8.25),
    "8.5x8.5": (8.5, 8.5),
    "8.5x11": (8.5, 11.0),
    "8.27x11.69": (8.27, 11.69),
}

COVER_BLEED_IN = 0.125
INTERIOR_BLEED_W_IN = 0.125
INTERIOR_BLEED_H_IN = 0.250
BARCODE_W_IN = 2.0
BARCODE_H_IN = 1.2
BARCODE_EDGE_MARGIN_IN = 0.25


@dataclass(frozen=True)
class KDPSpec:
    trim_w_in: float
    trim_h_in: float
    pages: int
    paper: str
    interior_bleed: bool
    spine_in: float
    cover_w_in: float
    cover_h_in: float
    cover_px_w_300: int
    cover_px_h_300: int
    interior_w_in: float
    interior_h_in: float
    interior_w_pt: float
    interior_h_pt: float
    min_gutter_in: float
    min_outside_margin_in: float
    spine_text_allowed: bool

    def to_dict(self) -> dict[str, Any]:
        return {
            "trim_in": {"width": self.trim_w_in, "height": self.trim_h_in},
            "pages": self.pages,
            "paper": self.paper,
            "interior_bleed": self.interior_bleed,
            "spine_in": round(self.spine_in, 4),
            "spine_mm": round(self.spine_in * 25.4, 2),
            "spine_text_allowed": self.spine_text_allowed,
            "cover_wrap_in": {
                "width": round(self.cover_w_in, 4),
                "height": round(self.cover_h_in, 4),
            },
            "cover_wrap_px_300dpi": {
                "width": self.cover_px_w_300,
                "height": self.cover_px_h_300,
            },
            "interior_page_in": {
                "width": round(self.interior_w_in, 4),
                "height": round(self.interior_h_in, 4),
            },
            "interior_page_pt": {
                "width": round(self.interior_w_pt, 2),
                "height": round(self.interior_h_pt, 2),
            },
            "margins_min_in": {
                "inside_gutter": self.min_gutter_in,
                "outside_top_bottom": self.min_outside_margin_in,
            },
        }


def parse_trim(trim_spec: str) -> tuple[float, float]:
    key = trim_spec.strip().lower().replace('"', "")
    if key in KDP_TRIMS_IN:
        return KDP_TRIMS_IN[key]
    if "x" not in key:
        raise ValueError(f"Invalid trim size '{trim_spec}'. Use known preset or WxH like 6x9.")
    parts = key.split("x", 1)
    w, h = float(parts[0]), float(parts[1])
    if w <= 0 or h <= 0:
        raise ValueError("Trim dimensions must be positive.")
    return w, h


def min_inside_gutter_in(pages: int) -> float:
    if pages < 24 or pages > 828:
        raise ValueError(f"KDP paperback page count must be 24..828 (got {pages}).")
    if pages <= 150:
        return 0.375
    if pages <= 300:
        return 0.500
    if pages <= 500:
        return 0.625
    if pages <= 700:
        return 0.750
    return 0.875


def compute_kdp_spec(
    trim_w_in: float,
    trim_h_in: float,
    pages: int,
    paper: str = "white",
    interior_bleed: bool = False,
) -> KDPSpec:
    if trim_w_in <= 0 or trim_h_in <= 0:
        raise ValueError("Trim width and height must be positive.")
    p_key = paper.strip().lower()
    if p_key not in PAPER_THICKNESS_IN:
        raise ValueError(f"Unknown paper type '{paper}'. Expected one of: {', '.join(PAPER_THICKNESS_IN)}")
    if p_key in ("standard-color", "premium-color") and pages < 72 and p_key == "standard-color":
        # Note: KDP accepts 24..828 for B&W/premium-color; standard color min is 72. Keep general warning in UI.
        pass
    gutter = min_inside_gutter_in(pages)
    spine = pages * PAPER_THICKNESS_IN[p_key]
    cover_w = COVER_BLEED_IN + trim_w_in + spine + trim_w_in + COVER_BLEED_IN
    cover_h = COVER_BLEED_IN + trim_h_in + COVER_BLEED_IN
    int_w = trim_w_in + (INTERIOR_BLEED_W_IN if interior_bleed else 0.0)
    int_h = trim_h_in + (INTERIOR_BLEED_H_IN if interior_bleed else 0.0)
    return KDPSpec(
        trim_w_in=trim_w_in,
        trim_h_in=trim_h_in,
        pages=pages,
        paper=p_key,
        interior_bleed=interior_bleed,
        spine_in=spine,
        cover_w_in=cover_w,
        cover_h_in=cover_h,
        cover_px_w_300=int(round(cover_w * 300.0)),
        cover_px_h_300=int(round(cover_h * 300.0)),
        interior_w_in=int_w,
        interior_h_in=int_h,
        interior_w_pt=int_w * 72.0,
        interior_h_pt=int_h * 72.0,
        min_gutter_in=gutter,
        min_outside_margin_in=0.375 if interior_bleed else 0.250,
        spine_text_allowed=(pages >= 79),
    )


def audit_pdf_page_box(
    actual_w_in: float,
    actual_h_in: float,
    spec: KDPSpec,
    tol_in: float = 0.02,
) -> dict[str, Any]:
    dw = actual_w_in - spec.interior_w_in
    dh = actual_h_in - spec.interior_h_in
    passed = abs(dw) <= tol_in and abs(dh) <= tol_in
    reasons: list[str] = []
    if not passed:
        if spec.interior_bleed and abs(actual_w_in - spec.trim_w_in) <= tol_in and abs(actual_h_in - spec.trim_h_in) <= tol_in:
            reasons.append(
                f"Trim size without KDP interior bleed (+0.125\" width, +0.250\" height required: expected "
                f"{spec.interior_w_in:.3f}\" x {spec.interior_h_in:.3f}\")."
            )
        else:
            reasons.append(
                f"Page size mismatch: got {actual_w_in:.3f}\" x {actual_h_in:.3f}\", expected "
                f"{spec.interior_w_in:.3f}\" x {spec.interior_h_in:.3f}\" (delta {dw:+.3f}\", {dh:+.3f}\")."
            )
    return {
        "pass": passed,
        "expected_in": [round(spec.interior_w_in, 4), round(spec.interior_h_in, 4)],
        "actual_in": [round(actual_w_in, 4), round(actual_h_in, 4)],
        "delta_in": [round(dw, 4), round(dh, 4)],
        "reasons": reasons,
    }


def render_cover_svg(spec: KDPSpec) -> str:
    dpi = 96.0
    w_px = spec.cover_w_in * dpi
    h_px = spec.cover_h_in * dpi
    bleed_px = COVER_BLEED_IN * dpi
    trim_w_px = spec.trim_w_in * dpi
    trim_h_px = spec.trim_h_in * dpi
    spine_px = spec.spine_in * dpi
    spine_x = bleed_px + trim_w_px
    front_x = spine_x + spine_px
    barcode_x = spine_x - (BARCODE_EDGE_MARGIN_IN + BARCODE_W_IN) * dpi
    barcode_y = bleed_px + trim_h_px - (BARCODE_EDGE_MARGIN_IN + BARCODE_H_IN) * dpi

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{spec.cover_w_in:.3f}in" height="{spec.cover_h_in:.3f}in" viewBox="0 0 {w_px:.1f} {h_px:.1f}">
  <rect x="0" y="0" width="{w_px:.1f}" height="{h_px:.1f}" fill="#fff1f2" stroke="#e11d48" stroke-width="2" />
  <rect x="{bleed_px:.1f}" y="{bleed_px:.1f}" width="{(w_px - 2*bleed_px):.1f}" height="{trim_h_px:.1f}" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-dasharray="6,4" />
  <rect x="{spine_x:.1f}" y="{bleed_px:.1f}" width="{spine_px:.1f}" height="{trim_h_px:.1f}" fill="#e2e8f0" fill-opacity="0.45" stroke="#2563eb" stroke-width="1.5" stroke-dasharray="4,4" />
  <rect x="{barcode_x:.1f}" y="{barcode_y:.1f}" width="{BARCODE_W_IN*dpi:.1f}" height="{BARCODE_H_IN*dpi:.1f}" fill="#fef08a" stroke="#ca8a04" stroke-width="1.5" />
  <text x="{(barcode_x + BARCODE_W_IN*dpi/2):.1f}" y="{(barcode_y + BARCODE_H_IN*dpi/2 + 4):.1f}" font-family="sans-serif" font-size="11" font-weight="700" text-anchor="middle" fill="#854d0e">ISBN BARCODE ZONE (2.0" x 1.2")</text>
  <text x="{(bleed_px + trim_w_px/2):.1f}" y="42" font-family="sans-serif" font-size="16" font-weight="700" text-anchor="middle" fill="#0f172a">BACK COVER ({spec.trim_w_in:g}" x {spec.trim_h_in:g}")</text>
  <text x="{(front_x + trim_w_px/2):.1f}" y="42" font-family="sans-serif" font-size="16" font-weight="700" text-anchor="middle" fill="#0f172a">FRONT COVER ({spec.trim_w_in:g}" x {spec.trim_h_in:g}")</text>
  <text x="{(spine_x + spine_px/2):.1f}" y="{h_px/2:.1f}" font-family="sans-serif" font-size="11" text-anchor="middle" fill="#1d4ed8" transform="rotate(-90 {(spine_x + spine_px/2):.1f} {h_px/2:.1f})">SPINE {spec.spine_in:.3f}" ({spec.pages}p {spec.paper})</text>
  <text x="{w_px/2:.1f}" y="{h_px - 18:.1f}" font-family="monospace" font-size="11" text-anchor="middle" fill="#be123c">FULL WRAP: {spec.cover_w_in:.3f}" x {spec.cover_h_in:.3f}" ({spec.cover_px_w_300} x {spec.cover_px_h_300} px @ 300 DPI) | BLEED: 0.125" | Auto-Fix Interior PDFs: https://kdp.useaitools.net/</text>
</svg>
"""


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Amazon KDP Paperback Spine, Cover Wrap & Bleed Calculator (MIT)")
    parser.add_argument("--trim", default="6x9", help="Trim size preset (e.g. 6x9, 5.5x8.5, 8.5x11) or WxH in inches")
    parser.add_argument("--pages", type=int, required=True, help="Total interior pages (24-828)")
    parser.add_argument("--paper", choices=list(PAPER_THICKNESS_IN.keys()), default="white", help="Paper stock")
    parser.add_argument("--bleed", action="store_true", help="Enable interior full-bleed (+0.125\" W, +0.250\" H)")
    parser.add_argument("--check-pdf-size", default="", help="Optional actual PDF page size WxH in inches to audit against expected spec")
    parser.add_argument("--svg", default="", help="Optional output path to write a printable SVG cover wrap template")
    parser.add_argument("--json", action="store_true", help="Output machine-readable JSON")
    args = parser.parse_args(argv)

    tw, th = parse_trim(args.trim)
    spec = compute_kdp_spec(tw, th, args.pages, args.paper, args.bleed)
    out = spec.to_dict()
    if args.check_pdf_size:
        aw, ah = parse_trim(args.check_pdf_size)
        out["pdf_audit"] = audit_pdf_page_box(aw, ah, spec)
    if args.svg:
        Path(args.svg).write_text(render_cover_svg(spec), encoding="utf-8", newline="\n")
        out["svg_written"] = args.svg

    if args.json:
        print(json.dumps(out, indent=2))
    else:
        print(f"KDP Spec ({tw:g}\" x {th:g}\", {args.pages} pages, {args.paper}, interior_bleed={args.bleed})")
        print(f"  Spine Width       : {spec.spine_in:.4f}\" ({spec.spine_in * 25.4:.2f} mm) | Spine text allowed: {'YES' if spec.spine_text_allowed else 'NO (<79p)'}")
        print(f"  Full Cover Wrap   : {spec.cover_w_in:.4f}\" x {spec.cover_h_in:.4f}\"")
        print(f"  Cover @ 300 DPI   : {spec.cover_px_w_300} x {spec.cover_px_h_300} px")
        print(f"  Interior PDF Box  : {spec.interior_w_in:.3f}\" x {spec.interior_h_in:.3f}\" ({spec.interior_w_pt:.1f} x {spec.interior_h_pt:.1f} pt)")
        print(f"  Min Inside Gutter : {spec.min_gutter_in:.3f}\" | Min Outside Margin: {spec.min_outside_margin_in:.3f}\"")
        if "pdf_audit" in out:
            pa = out["pdf_audit"]
            status = "PASS" if pa["pass"] else "FAIL"
            print(f"  PDF Size Audit    : {status} {'; '.join(pa['reasons']) if pa['reasons'] else ''}")
            if not pa["pass"]:
                print("  Auto-Fix GUI      : https://kdp.useaitools.net/ (browser-local PDF bleed & gutter fixer)")
        if args.svg:
            print(f"  Cover Template SVG: {args.svg}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
