# Scouty — Australian SME pitch deck

English, eight-slide startup pitch for an Australian audience. [Scouty](https://scouty.to/) is presented to Australian B2B service SMEs, with local pilots proposed. The opening focuses on interrupted owner-led prospecting and the cost of a dedicated sales hire. The owner-approved offer is $30 for 1,000 emails with follow-ups, then pay as you go for more.

The separate Vietnamese deck preserves the earlier ten-slide demo-day narrative and proposed experiments. It is not a translation of the newer Australian SME edition.

The new `scouty-pitch-deck-zh-Hant.html` translates the current eight-slide Australian edition into Traditional Chinese, with an English / 繁體中文 button on every slide. Each fresh visit defaults to Traditional Chinese; switching preserves the current slide. Printing uses the selected language.

## Contents

| File / folder | Purpose |
| --- | --- |
| `scouty-pitch-deck.html` | Standalone interactive deck with embedded brand assets |
| `scouty-pitch-deck-zh-Hant.html` | Traditional Chinese / English deck, Traditional Chinese by default |
| `docs/speaker-notes-zh-Hant.md` | Traditional Chinese speaking notes and translation safeguards |
| `scouty-pitch-deck-vi.html` | Vietnamese ten-slide demo-day presentation |
| `docs/speaker-notes-vi.md` | Vietnamese five-minute script |
| `assets/` | Official Scouty logo and mark |
| `DESIGN-SYSTEM-SCOUTY.md` | Brand and presentation conventions |
| `docs/speaker-notes.md` | Roughly three-minute script |
| `docs/narrative.md` | Startup thesis, reference mapping and content decisions |
| `docs/market-research.md` | Archived market research, excluded from the current deck |
| `docs/evidence.md` | Sources, claim boundaries and missing evidence |
| `scripts/` | Dependency-free validation and static-site packaging |
| `.github/workflows/` | Preview and GitHub Pages deployment |

Open the HTML directly, or run `python3 -m http.server 8000` and visit `http://localhost:8000/scouty-pitch-deck.html`.
Use arrow keys, Page Up/Down, Home/End, horizontal swipe or the on-screen buttons. Each slide fits the viewport; scrolling is disabled. Slide anchors support direct links.
Print with background graphics enabled and headers/footers disabled to produce eight landscape pages. The deck works offline using embedded images and system fonts.

## Validation and packaging

```sh
python3 scripts/check-deck.py
python3 scripts/build-site.py
```

The `site/` artifact contains only the deck at `index.html` and `scouty-pitch-deck.html`, the Vietnamese deck at `scouty-pitch-deck-vi.html`, the bilingual edition at `scouty-pitch-deck-zh-Hant.html`, shared assets and `.nojekyll`. Generated outputs are ignored.

## GitHub Actions / Pages

Changes to any deck trigger the workflow. Relevant pull requests to `main`, pushes to `main` and manual runs validate and upload the downloadable `scouty-pitch-deck` artifact. Only `main` pushes or manual runs from `main` deploy to Pages; pull requests never deploy.

Before the first deployment, set repository **Settings → Pages → Build and deployment → Source → GitHub Actions**. The workflow needs the `github-pages` environment to allow deployment from `main`; review any repository-specific environment rules. No custom domain or secret is required. The default project URL is `https://nudgen-marketing.github.io/scouty-pitch-deck/`; it is an expected address, not a claim of live deployment.

The workflow grants read-only contents permission by default and Pages/id-token write permissions only to the deploy job. Local delivery does not enable Pages, push commits or initiate deployment.

## Evidence

The deck includes two owner-reported B2B partners after one week of development; it does not claim customer outcomes. The Australian salary benchmark is sourced; pay-as-you-go is owner-confirmed, with exact rates unspecified. See `docs/evidence.md` before adding private metrics, team claims or fundraising details.

Optional browser acceptance checks: with Playwright available on `NODE_PATH` (or locally installed), run `node scripts/check-browser.cjs`. Set `CHROME_PATH` to an existing Chrome executable if Playwright's browser is unavailable. This checks the English deck at seven viewport sizes and the Vietnamese deck at four viewport sizes, controls, boundaries, disabled scrolling, minimum 18px text and simulated swipe events, then generates separate cover previews and PDFs in `output/`. The English PDF contains eight landscape pages; the Vietnamese PDF contains ten. No browser dependency is required by the structural CI checks.

Bilingual browser checks: `node scripts/check-bilingual.cjs` uses the same Playwright / `CHROME_PATH` setup. It checks both languages at seven viewport sizes, language switching and keyboard activation, original English copy, default language on reload, navigation, and eight-page landscape PDFs in each language.
