# Scouty — SME pitch deck

Eight-slide startup pitch for SMEs across markets. [Scouty](https://scouty.to/) supports prospecting for SMEs, with pilots proposed. The opening focuses on interrupted owner-led prospecting and the cost of a dedicated sales hire. The owner-approved offer is $30 for 1,000 emails with follow-ups, then pay as you go for more. Startups can also work with a Scouty engineer from US$300 per month to run marketing and sales, connect tools and automate recurring tasks.

All four editions share the same eight-slide narrative. The Vietnamese edition defaults to Vietnamese and includes an English toggle. The Traditional Chinese edition defaults to Traditional Chinese and includes the same English content.

The new `scouty-pitch-deck-zh-Hant.html` translates the current eight-slide edition into Traditional Chinese, with an English / 繁體中文 button on every slide. Each fresh visit defaults to Traditional Chinese; switching preserves the current slide. Printing uses the selected language.

The Japanese edition, `scouty-pitch-deck-ja.html`, defaults to natural business Japanese and includes an English toggle. It preserves the current slide when switching, uses Japanese system fonts, and prints eight landscape pages in the selected language.

## Contents

| File / folder | Purpose |
| --- | --- |
| `scouty-pitch-deck.html` | Standalone interactive deck with embedded brand assets |
| `scouty-pitch-deck-zh-Hant.html` | Traditional Chinese / English deck, Traditional Chinese by default |
| `scouty-pitch-deck-ja.html` | Japanese / English deck, Japanese by default |
| `docs/speaker-notes-ja.md` | Japanese speaking notes and translation safeguards |
| `docs/speaker-notes-zh-Hant.md` | Traditional Chinese speaking notes and translation safeguards |
| `scouty-pitch-deck-vi.html` | Vietnamese / English eight-slide presentation |
| `docs/speaker-notes-vi.md` | Vietnamese eight-slide speaking notes |
| `assets/` | Official Scouty logo and mark |
| `DESIGN-SYSTEM-SCOUTY.md` | Brand and presentation conventions |
| `docs/speaker-notes.md` | Roughly three-minute script |
| `docs/narrative.md` | Startup thesis, reference mapping and content decisions |
| `docs/market-research.md` | Archived market research, excluded from the current deck |
| `docs/evidence.md` | Sources, claim boundaries and missing evidence |
| `scripts/` | Dependency-free validation and static-site packaging |
| `.github/workflows/` | Preview and GitHub Pages deployment |

Open the HTML directly, or run `python3 -m http.server 8000` and visit `http://localhost:8000/scouty-pitch-deck.html`.
Scroll down for the next slide and up for the previous slide. Each wheel gesture moves one slide; reversing direction works immediately. Arrow keys, Page Up/Down, Home/End, horizontal swipe and on-screen buttons also work. Each slide fits the viewport. Slide anchors support direct links.
Print with background graphics enabled and headers/footers disabled to produce eight landscape pages. The deck works offline using embedded images and system fonts.

## Validation and packaging

```sh
python3 scripts/check-deck.py
python3 scripts/build-site.py
python3 scripts/update-metadata.py --check
python3 scripts/check-seo.py
```

The `site/` artifact contains only the deck at `index.html` and `scouty-pitch-deck.html`, the Vietnamese deck at `scouty-pitch-deck-vi.html`, the bilingual edition at `scouty-pitch-deck-zh-Hant.html`, the Japanese edition at `scouty-pitch-deck-ja.html`, shared assets, `sitemap.xml` and `.nojekyll`. Generated outputs are ignored.

## GitHub Actions / Pages

Changes to any deck trigger the workflow. Relevant pull requests to `main`, pushes to `main` and manual runs validate and upload the downloadable `scouty-pitch-deck` artifact. Only `main` pushes or manual runs from `main` deploy to Pages; pull requests never deploy.

Before the first deployment, set repository **Settings → Pages → Build and deployment → Source → GitHub Actions**. The workflow needs the `github-pages` environment to allow deployment from `main`; review any repository-specific environment rules. No custom domain or secret is required. The default project URL is `https://nudgen-marketing.github.io/scouty-pitch-deck/`; it is an expected address, not a claim of live deployment.

The workflow grants read-only contents permission by default and Pages/id-token write permissions only to the deploy job. Local delivery does not enable Pages, push commits or initiate deployment.

## Evidence

The deck shows four owner-reported current B2B partners; it does not claim customer outcomes. The Australian salary benchmark is sourced; pay-as-you-go is owner-confirmed, with exact rates unspecified. See `docs/evidence.md` before adding private metrics, team claims or fundraising details.

Optional browser acceptance checks: with Playwright available on `NODE_PATH` (or locally installed), run `node scripts/check-browser.cjs`. Set `CHROME_PATH` to an existing Chrome executable if Playwright's browser is unavailable. This checks the English deck at seven viewport sizes and the Vietnamese deck at seven viewport sizes, controls, boundaries, disabled scrolling, minimum 18px text and simulated swipe events, then generates separate cover previews and PDFs in `output/`. Both PDFs contain eight landscape pages. No browser dependency is required by the structural CI checks.

Bilingual browser checks: `node scripts/check-bilingual.cjs` uses the same Playwright / `CHROME_PATH` setup. It checks both languages at seven viewport sizes, language switching and keyboard activation, original English copy, default language on reload, navigation, and eight-page landscape PDFs in each language.

Japanese bilingual checks: `node scripts/check-japanese-bilingual.cjs` checks Japanese and English at seven viewport sizes, language switching, English copy parity, navigation and eight-page landscape PDFs. The workflow includes Japanese in structural validation, packaging, reciprocal language metadata and the sitemap.

Vietnamese bilingual checks: `node scripts/check-vietnamese-bilingual.cjs` verifies Vietnamese and English across the same seven viewport sizes, including English content parity with the standalone deck, navigation, and eight-page PDFs.

Mouse-wheel checks: `node scripts/check-wheel.cjs` uses the same Playwright / `CHROME_PATH` setup and checks all four editions for forward/backward scrolling, direction reversal, linked content, momentum, boundaries, zoom, delta units and nested scrolling.

## Search, sharing and language

The main Pages URL opens in **English**, for an international audience. Open the dedicated Vietnamese, Traditional Chinese or Japanese HTML file for a translated edition. Dedicated translated URLs always open in their own language, with their existing English toggle. No browser-language redirect is used.

Each edition includes static titles/descriptions, canonical and reciprocal `hreflang` links, Open Graph and large-image Twitter cards, a localized 1200×630 PNG, structured page/organization data, and SVG/PNG/Apple favicons. All eight slides are readable without JavaScript. The main English URL is canonical; its filename copy is excluded from the sitemap.

Metadata is maintained in `scripts/update-metadata.py`. Run it after editing the source values; CI checks for drift. Use `node scripts/render-social-assets.cjs` with the existing Playwright / `CHROME_PATH` setup to regenerate branded preview assets. Normal validation and packaging do not require Playwright or a package installation. `node scripts/check-discovery.cjs` verifies language discovery, slide preservation, localized previews and the no-JavaScript fallback after packaging.

See [search and sharing notes](docs/search-sharing.md) for sources, canonical-host configuration and publishing limits.
