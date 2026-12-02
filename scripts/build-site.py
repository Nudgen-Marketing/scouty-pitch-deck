"""Package only public presentation files; works locally and in Actions."""
from pathlib import Path
import shutil
import runpy
from xml.etree.ElementTree import Element, SubElement, ElementTree

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / 'site'
if SITE.exists():
    shutil.rmtree(SITE)
SITE.mkdir()
shutil.copyfile(ROOT / 'scouty-pitch-deck.html', SITE / 'index.html')
for name in ('scouty-pitch-deck.html', 'scouty-pitch-deck-vi.html', 'scouty-pitch-deck-zh-Hant.html', 'scouty-pitch-deck-ja.html'):
    shutil.copyfile(ROOT / name, SITE / name)
(SITE / 'wise-2026').mkdir()
shutil.copyfile(ROOT / 'wise-2026/index.html', SITE / 'wise-2026/index.html')
shutil.copytree(ROOT / 'assets', SITE / 'assets')
(SITE / '.nojekyll').touch()
metadata = runpy.run_path(str(ROOT / 'scripts/update-metadata.py'))
urlset = Element('urlset', xmlns='http://www.sitemaps.org/schemas/sitemap/0.9')
for lang in metadata['EDITIONS']:
    entry = SubElement(urlset, 'url')
    SubElement(entry, 'loc').text = metadata['page_url'](lang)
ElementTree(urlset).write(SITE / 'sitemap.xml', encoding='utf-8', xml_declaration=True)
print('Packaged English index.html, all four deck editions, wise-2026/, assets/, sitemap.xml and .nojekyll')
