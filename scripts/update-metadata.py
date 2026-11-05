"""Keep static, crawler-readable metadata consistent across all editions."""
from pathlib import Path
from html import escape
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://nudgen-marketing.github.io/scouty-pitch-deck/'
EDITIONS = {
    'ja': {'file': 'scouty-pitch-deck-ja.html', 'locale': 'ja_JP',
           'title': 'Scouty｜中小企業のためのAI営業アシスタント',
           'description': 'Scoutyは、中小企業の新規開拓を支えるAI営業アシスタント。見込み客のリサーチから営業メール、フォロー、返信管理まで。使った分だけ支払う料金モデルをご紹介します。',
           'alt': 'Scouty：中小企業のためのAI営業アシスタント。見込み客のリサーチ、フォロー、返信管理。'},
    'en': {'file': 'scouty-pitch-deck.html', 'locale': 'en_US',
           'title': 'Scouty | AI sales associate for SMEs',
           'description': 'Explore Scouty’s pitch: AI-powered prospecting, email follow-ups and reply tracking for small and medium-sized businesses, with pay-as-you-go outreach.',
           'alt': 'Scouty pitch deck: AI sales associate for SMEs. Prospecting, follow-ups and reply tracking.'},
    'vi': {'file': 'scouty-pitch-deck-vi.html', 'locale': 'vi_VN',
           'title': 'Scouty | Trợ lý kinh doanh AI cho doanh nghiệp nhỏ và vừa',
           'description': 'Khám phá Scouty: trợ lý AI tìm khách hàng, gửi email theo dõi và quản lý phản hồi cho doanh nghiệp nhỏ và vừa, trả phí theo mức sử dụng.',
           'alt': 'Scouty: Trợ lý kinh doanh AI cho doanh nghiệp nhỏ và vừa. Tìm khách, theo dõi và quản lý phản hồi.'},
    'zh-Hant': {'file': 'scouty-pitch-deck-zh-Hant.html', 'locale': 'zh_TW',
                'title': 'Scouty｜中小企業的 AI 業務助理',
                'description': '認識 Scouty：協助中小企業開發潛在客戶、寄送跟進郵件並集中追蹤回覆，依使用量付費。瀏覽完整創業簡報。',
                'alt': 'Scouty：中小企業的 AI 業務助理。開發客戶、持續跟進、追蹤回覆。'},
}


def page_url(lang):
    return BASE + ('' if lang == 'en' else EDITIONS[lang]['file'])


def head_for(lang):
    info = EDITIONS[lang]
    lines = [f'<!doctype html><html lang="{lang}" prefix="og: https://ogp.me/ns#"><head>',
             '<meta charset="utf-8">', '<meta name="viewport" content="width=device-width, initial-scale=1">',
             '<meta name="theme-color" content="#fafafa">', f'<title>{escape(info["title"])}</title>']

    def meta(key, value, english=None):
        attr = 'property' if key.startswith('og:') else 'name'
        translated = ''
        if english and lang != 'en':
            suffix = 'zh' if lang == 'zh-Hant' else lang
            translated = f' data-meta-en="{escape(english, quote=True)}" data-meta-{suffix}="{escape(value, quote=True)}"'
        lines.append(f'<meta {attr}="{key}" content="{escape(value, quote=True)}"{translated}>')

    meta('description', info['description'], EDITIONS['en']['description'])
    meta('robots', 'index, follow, max-image-preview:large')
    meta('og:type', 'website')
    meta('og:site_name', 'Scouty')
    meta('og:url', page_url(lang))
    meta('og:locale', info['locale'], EDITIONS['en']['locale'])
    for other, edition in EDITIONS.items():
        if other != lang:
            meta('og:locale:alternate', edition['locale'])
    image = BASE + f'assets/og-{lang}.png'
    for prefix in ('og', 'twitter'):
        meta(f'{prefix}:title', info['title'], EDITIONS['en']['title'])
        meta(f'{prefix}:description', info['description'], EDITIONS['en']['description'])
        meta(f'{prefix}:image', image, BASE + 'assets/og-en.png')
        meta(f'{prefix}:image:alt', info['alt'], EDITIONS['en']['alt'])
    meta('og:image:type', 'image/png')
    meta('og:image:width', '1200')
    meta('og:image:height', '630')
    meta('twitter:card', 'summary_large_image')
    lines.append(f'<link rel="canonical" href="{page_url(lang)}">')
    for other in EDITIONS:
        lines.append(f'<link rel="alternate" hreflang="{other}" href="{page_url(other)}">')
    lines += [f'<link rel="alternate" hreflang="x-default" href="{BASE}">',
              '<link rel="icon" type="image/png" sizes="48x48" href="assets/favicon-48.png">',
              '<link rel="icon" type="image/svg+xml" sizes="any" href="assets/favicon.svg">',
              '<link rel="apple-touch-icon" sizes="180x180" href="assets/apple-touch-icon.png">',
              f'<link rel="sitemap" type="application/xml" href="{BASE}sitemap.xml">']
    schema = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Organization', '@id': 'https://scouty.to/#organization', 'name': 'Scouty', 'url': 'https://scouty.to/'},
        {'@type': 'WebPage', '@id': page_url(lang) + '#webpage', 'url': page_url(lang),
         'name': info['title'], 'description': info['description'], 'inLanguage': lang,
         'about': {'@id': 'https://scouty.to/#organization'},
         'primaryImageOfPage': {'@type': 'ImageObject', 'url': image, 'width': 1200, 'height': 630}},
    ]}
    lines.append('<script type="application/ld+json">' + json.dumps(schema, ensure_ascii=False).replace('<', '\\u003c') + '</script>')
    return '\n'.join(lines) + '\n'


if __name__ == '__main__':
    for lang, info in EDITIONS.items():
        path = ROOT / info['file']
        text = path.read_text()
        updated = head_for(lang) + text[text.index('<style>'):]
        if '--check' in sys.argv:
            assert text == updated, f'Metadata drift: {path.name}; run python3 scripts/update-metadata.py'
        else:
            path.write_text(updated)
    print('Metadata checked' if '--check' in sys.argv else 'Updated metadata in all editions')
