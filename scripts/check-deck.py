"""Dependency-free structural acceptance checks for the static deck."""
from html.parser import HTMLParser
from pathlib import Path
import base64
import re

ROOT = Path(__file__).resolve().parents[1]
class Deck(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.slides, self.references, self.meta, self.images = [], [], [], {}, []
        self.lang = None
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'html':
            self.lang = a.get('lang')
        if 'id' in a:
            self.ids.append(a['id'])
        if tag == 'section' and 'slide' in a.get('class', '').split():
            self.slides.append(a)
        if tag == 'meta':
            self.meta[a.get('name', a.get('property', ''))] = a.get('content')
        if tag == 'img':
            self.images.append(a)
        if 'aria-labelledby' in a:
            self.references.extend('#'+x for x in a['aria-labelledby'].split())
        for key in ('href', 'src'):
            if key in a:
                self.references.append(a[key])

for name, lang, count, labels in (
    ('scouty-pitch-deck.html', 'en', 8, ()),
    ('scouty-pitch-deck-zh-Hant.html', 'zh-Hant', 8, ()),
    ('scouty-pitch-deck-vi.html', 'vi', 8, ()),
    ('scouty-pitch-deck-ja.html', 'ja', 8, ()),
):
    text = (ROOT / name).read_text(encoding='utf-8')
    for removed in ('DEMO DAY / OCTOBER 2026', 'Product source: scouty.to · 8 Oct 2026', 'No sales team needed. You approve the first email.', 'Next step: agree one use case per partner and measure repeat value.', 'Help Australian SMEs', 'Time back', 'Seeking Australian SME pilots and introductions.', 'Built for small teams. Relevant to Australian SMEs.', 'One week of development.'):
        assert removed not in text, f'Unexpected removed copy: {removed}'
    d = Deck()
    d.feed(text)
    assert d.lang == lang, f'Wrong document language: {name}'
    assert len(d.slides) == count, f'Expected {count} slides'
    assert len(d.ids) == len(set(d.ids)), 'Duplicate IDs'
    assert [s['id'] for s in d.slides] == [f'slide-{i}' for i in range(1, count + 1)]
    for key in ('viewport', 'description', 'theme-color', 'og:title', 'og:type', 'og:description', 'twitter:card'):
        assert d.meta.get(key), f'Missing metadata: {key}'
    for ref in d.references:
        if ref.startswith('#'):
            assert ref[1:] in d.ids, f'Broken fragment: {ref}'
        elif ref.startswith('data:'):
            assert base64.b64decode(ref.split(',', 1)[1], validate=True), 'Invalid embedded asset'
        elif not re.match(r'^(https?:|mailto:)', ref):
            assert (ROOT / ref).is_file(), f'Missing local asset: {ref}'
    assert d.images and all(img.get('alt') for img in d.images)
    assert all(img['src'].startswith('data:') for img in d.images), 'Deck must embed images'
    for required_copy in ('Find new customers 24/7', 'Help SMEs', 'https://atd.ueh.edu.vn/', 'https://www.technicairglobal.com/', 'https://www.worldcoach.me/', 'https://www.arescapitaladvisory.com.au/'):
        assert required_copy in text, f'Missing shared content in {name}: {required_copy}'
    pricing = re.search(r'<section[^>]+id="slide-7".*?</section>', text, re.S).group()
    for offer in ('$30', '1,000 emails', 'From US$300 per month per startup', 'A Scouty engineer joins your team'):
        assert offer in pricing, f'Missing pricing detail in {name}: {offer}'
    assert 'mermail' not in text.lower(), 'Unexpected reference-deck content'
    for required in ('prefers-reduced-motion', '@media print', 'touchstart', 'touchend', 'ArrowRight', 'Home:', 'End:', 'aria-live'):
        assert required in text, f'Missing behavior or evidence label: {required}'
    for label in labels:
        assert label in text.lower(), f'Missing evidence label in {name}: {label}'
    print(f'PASS: {name}: {count} slides, references, metadata, embedded assets and evidence labels')
workflow = (ROOT / '.github/workflows/deploy-scouty-pitch-deck.yml').read_text()
assert workflow.count("github.ref == 'refs/heads/main' && github.event_name != 'pull_request'") == 2
assert 'contents: read' in workflow and 'pages: write' in workflow and 'id-token: write' in workflow
assert 'scripts/check-deck.py' in workflow and 'scripts/build-site.py' in workflow
assert 'actions/upload-artifact@' in workflow and 'actions/deploy-pages@' in workflow
assert workflow.count("'scouty-pitch-deck*.html'") == 2, 'All deck editions must trigger CI'
print('PASS: multilingual workflow triggers and deployment guards')

for suffix, attribute in (('zh-Hant', 'zh'), ('vi', 'vi'), ('ja', 'ja')):
    bilingual = (ROOT / f'scouty-pitch-deck-{suffix}.html').read_text()
    assert 'id="language-toggle"' in bilingual
    assert 'data-en=' in bilingual and f'data-{attribute}=' in bilingual
    assert 'localStorage' not in bilingual, 'Each fresh visit must default to its local language'
    print(f'PASS: {suffix} default and bilingual controls')
