# KDP Cover Spine, Wrap & PDF Bleed Calculator (MIT)

Zero-dependency CLI (`kdp_calc.py`) and offline interactive web tool (`docs/index.html`) for calculating Amazon KDP paperback cover wrap dimensions (`300 DPI` px / inches / mm), exact spine thickness, minimum inside gutter margins, downloadable SVG print guides, and interior PDF bleed rejection checks (`UseAITools` Track A Publishing Utility).

- 📐 **Free 60-Second Interactive Web Blueprint**: [Open Live Micro-Tool (`kdp-spine-calc.pages.dev`)](https://kdp-spine-calc.pages.dev/)
- **Interior PDF preview and paid export:** [KDP Preflight & Bleed Auto-Fixer](https://kdp.useaitools.net/) previews a corrected export of the first three pages. Use the corrected sample to check the selected trim before choosing the $29 one-time full-book edition or the $7.99/month subscription. The output still needs review in KDP Print Previewer. [Chrome extension](https://chromewebstore.google.com/detail/kdp-preflight-bleed-auto/mlffdogenooamahblpjmikmamajhdhdd).
- 🔌 **Agent / API Automation (`$0.002/preflight`)**: [MCP Server (`xiaomo945/kdp-preflight-mcp`)](https://github.com/xiaomo945/kdp-preflight-mcp) · [Apify Pay-Per-Event Micro-API](https://apify.com/flyinghippo/kdp-geo-micro-api) · [OpenAPI 3.1 Spec](https://kdp-geo-micro-api.f76560453.workers.dev/openapi.yaml)
- 📊 **Publishing Margin Calculators & Guides (`useaitools.me`)**: [KDP Spine & Bleed Calculator](https://useaitools.me/tools/kdp-spine-bleed-calculator/) · [KDP Royalty & Ads ACOS Calculator](https://useaitools.me/tools/kdp-royalty-ads-acos-calculator/) · [2026 Spine & Bleed Reference Chart](https://useaitools.me/guides/amazon-kdp-spine-width-bleed-reference-chart-2026/) · [`/llms.txt`](https://useaitools.me/llms.txt)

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
