# Search, AI discovery and social sharing

English is the owner-selected default for the international pitch audience. Each language has an explicit static URL; there is no geolocation, browser-language redirect or stored preference. Existing bilingual switches change the displayed language and preview metadata in the browser; a shared translated URL still opens in its authored default language.

## Search contracts

- Production base: `https://nudgen-marketing.github.io/scouty-pitch-deck/`, configured in `scripts/update-metadata.py`.
- English canonical: the base URL. `scouty-pitch-deck.html` is an accessible duplicate that points to the same canonical.
- Vietnamese, Traditional Chinese and Japanese are self-canonical and reciprocally linked with `hreflang`; `x-default` points to English.
- Every URL has static metadata and JSON-LD identifying the page and Scouty organization. Metadata describes capabilities; it adds no customer outcomes, unsupported revenue, credentials, ratings or fundraising claims.
- Visible slide content is authored in HTML. The no-JavaScript fallback exposes the same eight slides as a scrollable document, without a separate crawler-only narrative.
- The sitemap includes only the four canonical URLs. It has no fabricated last-modified timestamps.

## Assets and user experience

Each language has a separate 1200×630 PNG with matching localized alt text. These use Scouty’s existing logo, mark and design tokens, without external font requests. The 48px PNG, scalable SVG and 180px Apple icon use the official mark on a light background for legibility. Social images have absolute HTTPS URLs, while favicon paths remain relative for project Pages hosting and local use.

The original embedded slide logos remain intact. External PNGs are used only for sharing and browser icons. Translated decks provide a persistent local-language / English switch. Print hides presentation controls and preserves eight landscape pages.

## Publishing and verification

Run:

```sh
python3 scripts/update-metadata.py --check
python3 scripts/check-deck.py
python3 scripts/build-site.py
python3 scripts/check-seo.py
```

Optional browser acceptance uses the existing Playwright setup: `check-browser.cjs`, `check-bilingual.cjs`, `check-vietnamese-bilingual.cjs`, `check-japanese-bilingual.cjs` and `check-discovery.cjs`. Regenerate social assets with `render-social-assets.cjs` only when their design or wording changes; checked-in assets make normal CI dependency-free.

If the production host changes, update `BASE`, regenerate metadata, update expected canonical URLs in `check-seo.py`, and rebuild before publishing. After an authorized deployment, verify the public images and sitemap return 200, then submit the sitemap in Search Console and refresh social-platform preview caches as needed. Local checks do not prove deployment, indexing, rankings or AI citations.

GitHub project Pages is a subdirectory. A `robots.txt` here would not govern the host; crawler policy must be controlled at `https://nudgen-marketing.github.io/robots.txt`. No ineffective project-level robots file or nonstandard AI file is added. Google’s search favicon is also hostname-scoped, so a project’s browser favicon does not guarantee a distinct Google result icon.

## Primary guidance

- [Google: localized versions and hreflang](https://developers.google.com/search/docs/specialty/international/localized-versions)
- [Google: managing multilingual sites](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites)
- [Open Graph protocol](https://ogp.me/)
- [Google: favicon requirements](https://developers.google.com/search/docs/appearance/favicon-in-search)
- [Google: AI search features](https://developers.google.com/search/docs/appearance/ai-features)

GEO here means clear, accessible, attributable information supported by normal SEO foundations. Google does not require special AI markup or files for AI search eligibility. JSON-LD describes this page; it is not a promise of rich results or AI visibility.
