# KDP Cover Spine, Wrap & PDF Bleed Calculator (MIT)

Zero-dependency CLI (`kdp_calc.py`) and offline interactive web tool (`docs/index.html`) for calculating Amazon KDP paperback cover wrap dimensions (`300 DPI` px / inches / mm), exact spine thickness, minimum inside gutter margins, downloadable SVG print guides, and interior PDF bleed rejection checks.

- **Interactive Web Blueprint (Client-Side)**: [Open Live Micro-Tool](https://kdp-spine-calc.pages.dev/)
- **Automated Full-Book PDF Auto-Fixer GUI**: Need to fix existing rejected PDF manuscripts (`MediaBox / TrimBox / BleedBox` + mirrored odd/even gutter shift)? Try **[KDP Preflight & Bleed Auto-Fixer](https://kdp.useaitools.net/)** (browser-local, free 3-page preview; optional Pro `$7.99/mo` or `$29` lifetime).
- **300-DPI PNG / Etsy Margin Extension**: **[PodProfit & Resize Guard on Chrome Web Store](https://chromewebstore.google.com/detail/eenoeaknlidiefhnhkejkbecoekdgooe)** (Free Chrome MV3 extension).
- **More Free Client-Side & Compliance Utilities**: [UseAITools KDP & Bleed Calculator](https://useaitools.me/tools/kdp-spine-bleed-calculator/) · [EU GPSR Label Generator](https://useaitools.me/tools/eu-gpsr-label-generator/) · [EU AI Act Article 50 Provenance Inspector](https://useaiimage.com/article-50-ai-provenance/) · [PromptPort Chat-to-Markdown](https://useaitools.me/promptport/) · [GEO & Article 50 Micro-API](https://github.com/xiaomo945/kdp-geo-micro-api) · [WordPress `/llms.txt` Plugin](https://github.com/xiaomo945/useaitools-llms-txt-geo)

---

## Verified Amazon KDP Reference Constants Used

| Paper Stock | Thickness per Page | Minimum Pages |
|---|---|---|
| B&W White | `0.002252"` (`0.0572 mm`) | `24` |
| B&W Cream | `0.002500"` (`0.0635 mm`) | `24` |
| Standard Color | `0.002347"` (`0.0596 mm`) | `72` (KDP print rule) |
| Premium Color | `0.002347"` (`0.0596 mm`) | `24` |

- Cover bleed added on top, bottom, and outer edges: `+0.125"`.
- Full wrap width: `0.125 + trim_w + (pages * stock_thickness) + trim_w + 0.125`.
- Interior full-bleed addition: `+0.125"` width, `+0.250"` height.
- Minimum inside gutter margin: `0.375"` (`24–150p`), `0.500"` (`151–300p`), `0.625"` (`301–500p`), `0.750"` (`501–700p`), `0.875"` (`701–828p`).

---

## CLI Quick Start (Zero Dependencies, Python 3.10+)

```bash
# Calculate exact specs for a 200-page 6x9 cream full-bleed book
python kdp_calc.py --trim 6x9 --pages 200 --paper cream --bleed

# Generate a printable SVG cover wrap template with spine folds & barcode safe zone
python kdp_calc.py --trim 6x9 --pages 200 --paper cream --bleed --svg cover-template.svg

# Audit an existing PDF's dimensions against KDP full-bleed specs (outputs JSON)
python kdp_calc.py --trim 6x9 --pages 200 --paper cream --bleed --check-pdf-size 6x9 --json
```

### Run Unit Tests

```bash
python -m unittest discover -s tests -v
```

## License

MIT — see [LICENSE](LICENSE).
