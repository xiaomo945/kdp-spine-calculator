# KDP Cover Spine, Wrap & PDF Bleed Calculator (MIT)

Zero-dependency CLI (`kdp_calc.py`) and offline interactive web tool (`docs/index.html`) for calculating Amazon KDP paperback cover wrap dimensions (`300 DPI` px / inches / mm), exact spine thickness, minimum inside gutter margins, downloadable SVG print guides, and interior PDF bleed rejection checks.

- **Interactive Web Blueprint (Client-Side)**: [Open Live Micro-Tool](https://kdp-spine-calc.pages.dev/)
- **Automated Full-Book PDF Auto-Fixer (Chrome Extension + Web GUI)**: Need to fix existing rejected PDF manuscripts (`MediaBox / TrimBox / BleedBox` + mirrored odd/even gutter shift)? Install **[KDP Preflight & Bleed Auto-Fixer on Chrome Web Store](https://chromewebstore.google.com/detail/kdp-preflight-bleed-auto/mlffdogenooamahblpjmikmamajhdhdd)** or use **[kdp.useaitools.net](https://kdp.useaitools.net/)** (browser-local, free 3-page preview; optional Pro `$7.99/mo` or `$29` lifetime).
- **300-DPI PNG / Etsy Margin Extension**: **[PodProfit & Resize Guard on Chrome Web Store](https://chromewebstore.google.com/detail/eenoeaknlidiefhnhkejkbecoekdgooe)** ([tryouraitools.com](https://tryouraitools.com/))
- **Creator Playbooks & Launch Kits (`$9–$19` on Gumroad · [All Kits](https://tryouraitools.com/kit/))**: [Etsy + KDP Seller Launch Kit ($19)](https://9062378722276.gumroad.com/l/etsy-kdp-seller-launch-kit) · [Solo Founder Agent Ops Vault ($19)](https://9062378722276.gumroad.com/l/solo-founder-agent-ops-vault) · [Solo Founder Rules Pack ($9)](https://9062378722276.gumroad.com/l/solo-founder-rules-pack) · [Kids Habit & Coloring Vault ($9)](https://9062378722276.gumroad.com/l/kids-habit-coloring-vault)
- **Live Compliance, Seller & Creator Tools (`useaitools.me`)**: [#28 Etsy 13-Tag SEO Optimizer](https://useaitools.me/tools/etsy-seo-title-tag-optimizer/) · [#30 Printable Party Mystery A4 Maker](https://useaitools.me/tools/printable-party-mystery-trivia-maker/) · [#31 Photo to Perler Bead & Cross-Stitch Maker](https://useaitools.me/tools/photo-to-perler-cross-stitch-pattern/) ([Guide](https://useaitools.me/guides/photo-to-perler-cross-stitch-pattern-guide/)) · [#32 Zero-Fluff Recipe Cleaner & Scaler](https://useaitools.me/tools/recipe-scaler-grocery-list-cleaner/) ([Guide](https://useaitools.me/guides/recipe-scaler-grocery-aisle-prep-guide/)) · [#25 Chargeback Evidence Generator](https://useaitools.me/tools/chargeback-dispute-evidence-generator/) ([Pro `$19`](https://www.creem.io/product/prod_1F6zM5oEDHunAvbg6JcEsc)) · [#27 YouTube/TikTok Hook & RPM Studio](https://useaitools.me/tools/youtube-tiktok-hook-title-calculator/) · [#29 Cozy OBS Pomodoro HTML Maker](https://useaitools.me/tools/cozy-obs-pomodoro-widget-generator/) · [#26 AI SaaS Margin Calculator](https://useaitools.me/tools/ai-saas-pricing-margin-calculator/) · [#24 US Sales Tax Nexus](https://useaitools.me/tools/us-sales-tax-nexus-calculator/) · [#23 EU PPWR Packaging & EPR](https://useaitools.me/tools/eu-ppwr-packaging-epr-calculator/) ([Pro `$19`](https://www.creem.io/product/prod_2LkSx9q8QS7YBafa070BkU)) · [#21 EAA WCAG 2.2 Checker](https://useaitools.me/tools/eaa-wcag-accessibility-checker/) ([Patch `$49`](https://www.creem.io/product/prod_5MGIC4tr37F8UicjaXZNRg) · [B2B](https://custom.useaitools.net/pricing/#b2b-compliance)) · [#22 EU XRechnung 3.0 XML](https://useaitools.me/tools/eu-xrechnung-einvoice-checker/) ([Batch `$19`](https://www.creem.io/product/prod_2xOPgTvHQBB6O3Y2VA1qz)) · [#18 EU GPSR Labels](https://useaitools.me/tools/eu-gpsr-label-generator/) · [#19 Article 50 Provenance](https://useaiimage.com/article-50-ai-provenance/) · [PromptPort](https://useaitools.me/promptport/) · [GEO Micro-API](https://github.com/xiaomo945/kdp-geo-micro-api) · [WP `/llms.txt` Plugin](https://github.com/xiaomo945/useaitools-llms-txt-geo)
- **Free Offline Web H5 Mini-Games ([Hippo Arcade](https://hippo-arcade-en.pages.dev/) · itch.io `8/8`)**: **[Aqua Scrap Bastion (Free Act 1 Demo)](https://xiaomo945.itch.io/aqua-scrap-bastion)** ([Arcade](https://tryouraitools.com/arcade/aqua-scrap-bastion/)) · [Pack Defense](https://xiaomo945.itch.io/pack-defense) · [Dice Gambit](https://xiaomo945.itch.io/dice-gambit) · [Block Crown](https://xiaomo945.itch.io/block-crown) · [Neon Screw Master](https://xiaomo945.itch.io/neon-screw-master) · [Hippo Drink Sort](https://xiaomo945.itch.io/hippo-drink-sort) · [Pinball Evolution](https://xiaomo945.itch.io/pinball-evolution) · [Shard Breaker](https://xiaomo945.itch.io/shard-breaker)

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
