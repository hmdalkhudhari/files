#!/usr/bin/env python3
"""Add link-preview meta (og/twitter/description/favicon) to every people-file page. Idempotent. Run after any builder + `node og.js`."""
import re, json, html, pathlib
H = pathlib.Path(__file__).parent; ROOT = H.parent
BASE = 'https://hmdalkhudhari.github.io/files/'
items = json.load(open(H/'library.json', encoding='utf8')) + [{'slug': 'library', 'title': 'مكتبة الملفات المجانية', 'desc': 'كل الأوامر والأدوات الجاهزة بمكان واحد'}]
FAV = '<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 64 64%22%3E%3Crect width=%2264%22 height=%2264%22 rx=%2214%22 fill=%22%231E2A66%22/%3E%3Ctext x=%2232%22 y=%2244%22 font-size=%2234%22 font-family=%22Arial%22 font-weight=%22900%22 text-anchor=%22middle%22 fill=%22%23F2C230%22%3EH%3C/text%3E%3C/svg%3E">'
for it in items:
    f = ROOT/it['slug']/'index.html'
    if not f.exists(): continue
    t = f.read_text(encoding='utf8')
    t = re.sub(r'<!--og-->.*?<!--/og-->', '', t, flags=re.S)
    t = re.sub(r'<meta (?:property="og:[^"]*"|name="twitter:[^"]*"|name="description")[^>]*>\s*', '', t)
    E_ = lambda s: html.escape(s, quote=True)
    title = it['title']; desc = it.get('desc') or 'ملف مجاني من حمد الخضري'
    url = BASE + it['slug'] + '/'; img = url + 'og.jpg'
    block = ('<!--og-->' + f'<meta name="description" content="{E_(desc)}">'
             f'<meta property="og:type" content="website"><meta property="og:site_name" content="حمد الخضري · Business &amp; AI">'
             f'<meta property="og:title" content="{E_(title)}"><meta property="og:description" content="{E_(desc)}">'
             f'<meta property="og:url" content="{url}"><meta property="og:image" content="{img}"><meta property="og:image:secure_url" content="{img}">'
             f'<meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
             f'<meta property="og:image:alt" content="{E_(title)}"><meta property="og:locale" content="ar_AR">'
             f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E_(title)}"><meta name="twitter:description" content="{E_(desc)}"><meta name="twitter:image" content="{img}">'
             + ('' if 'rel="icon"' in t else FAV) + '<meta name="theme-color" content="#1E2A66">' + ('' if 'name="color-scheme"' in t else '<meta name="color-scheme" content="only light"><style>:root{color-scheme:only light}html,body{background:#fff}</style>') + '<!--/og-->')
    t = re.sub(r'(<meta charset="utf-8">)', lambda m: m.group(1) + block, t, count=1, flags=re.I)
    if '<!--og-->' not in t: print('NO CHARSET', it['slug']); continue
    f.write_text(t, encoding='utf8')
print('done', len(items))
