"""Validate public SEO contracts without third-party dependencies."""
from html.parser import HTMLParser
from pathlib import Path
import json
import struct
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://nudgen-marketing.github.io/scouty-pitch-deck/'
EDITIONS = {'en': 'scouty-pitch-deck.html', 'vi': 'scouty-pitch-deck-vi.html',
            'zh-Hant': 'scouty-pitch-deck-zh-Hant.html', 'ja': 'scouty-pitch-deck-ja.html'}
URLS = {lang: BASE + ('' if lang == 'en' else name) for lang, name in EDITIONS.items()}


class Head(HTMLParser):
    def __init__(self):
        super().__init__()
        self.meta, self.links, self.schema = {}, [], ''
        self.in_schema = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'meta':
            key = a.get('name', a.get('property'))
            self.meta.setdefault(key, []).append(a.get('content'))
        if tag == 'link':
            self.links.append(a)
        if tag == 'script':
            self.in_schema = a.get('type') == 'application/ld+json'

    def handle_endtag(self, tag):
        if tag == 'script':
            self.in_schema = False

    def handle_data(self, data):
        if self.in_schema:
            self.schema += data


for lang, name in EDITIONS.items():
    text = (ROOT / name).read_text()
    head = Head()
    head.feed(text)
    for key in ('description', 'og:title', 'og:description', 'og:url', 'og:image',
                'og:image:width', 'og:image:height', 'og:image:alt', 'og:locale',
                'twitter:card', 'twitter:title', 'twitter:description', 'twitter:image', 'twitter:image:alt'):
        assert len(head.meta.get(key, [])) == 1, (name, key)
        assert head.meta[key][0], (name, key)
    assert head.meta['og:url'] == [URLS[lang]]
    assert head.meta['twitter:card'] == ['summary_large_image']
    assert head.meta['og:image:width'] == ['1200']
    assert head.meta['og:image:height'] == ['630']
    assert [l['href'] for l in head.links if l['rel'] == 'canonical'] == [URLS[lang]]
    assert {l['hreflang']: l['href'] for l in head.links if l['rel'] == 'alternate'} == {**URLS, 'x-default': BASE}
    image = head.meta['og:image'][0]
    assert image.startswith(BASE)
    data = (ROOT / image.removeprefix(BASE)).read_bytes()
    assert data[:8] == b'\x89PNG\r\n\x1a\n'
    assert struct.unpack('>II', data[16:24]) == (1200, 630)
    assert head.meta['twitter:image'] == [image]
    for link in head.links:
        if link['rel'] in ('icon', 'apple-touch-icon'):
            assert (ROOT / link['href']).is_file()
    graph = json.loads(head.schema)['@graph']
    page = next(item for item in graph if item['@type'] == 'WebPage')
    assert page['url'] == URLS[lang] and page['inLanguage'] == lang
    assert page['description'] == head.meta['description'][0]
    assert '<noscript>' in text, 'The deck must remain readable without JavaScript'
    print(f'PASS: {lang} canonical, hreflang, social image, icons and structured data')

site = ROOT / 'site'
assert (site / 'index.html').read_bytes() == (ROOT / EDITIONS['en']).read_bytes()
sitemap = ET.parse(site / 'sitemap.xml')
ns = {'s': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
assert {node.text for node in sitemap.findall('s:url/s:loc', ns)} == set(URLS.values())
for name in EDITIONS.values():
    assert (site / name).read_bytes() == (ROOT / name).read_bytes(), f'Missing or stale packaged edition: {name}'
for asset in ('favicon.svg', 'favicon-48.png', 'apple-touch-icon.png', 'og-en.png', 'og-vi.png', 'og-zh-Hant.png', 'og-ja.png'):
    assert (site / 'assets' / asset).read_bytes() == (ROOT / 'assets' / asset).read_bytes()
print('PASS: English default, canonical sitemap and packaged preview assets')
