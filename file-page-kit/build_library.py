#!/usr/bin/env python3
"""Library of all free people-files -> ../library/index.html  (data: library.json). To add a file: add a line in library.json, run this."""
import json, re, pathlib, html, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import build2 as B
H = pathlib.Path(__file__).parent; ROOT = H.parent
E_ = html.escape
FILES = json.load(open(H/'library.json', encoding='utf8'))
def tool(f):
    if f['slug'] == 'ai-agents-prompts': return 'وكلاء AI'
    if 'muse' in f['slug']: return 'Muse'
    if f['cat'] == 'ChatGPT' or 'ChatGPT' in f['title']: return 'ChatGPT'
    if f['cat'] == 'Claude' or 'Claude' in f['title'] or 'claude' in f['slug']: return 'Claude'
    if f['cat'] == 'منصات وإنستقرام': return 'إنستغرام'
    return 'أدوات المشاريع'
ORDER = ['الكل', 'وكلاء AI', 'Claude', 'ChatGPT', 'Muse', 'إنستغرام', 'أدوات المشاريع']
cats = [c for c in ORDER if c == 'الكل' or any(tool(f) == c for f in FILES)]
cnt = {c: (len(FILES) if c == 'الكل' else sum(1 for f in FILES if tool(f) == c)) for c in cats}
FOLLOW = '<a href="https://www.instagram.com/hmdalkhudhari/" target="_blank" rel="noopener" style="display:block;text-align:center;margin:14px 0 4px;padding:13px 16px;border-radius:14px;background:#F2C230;color:#1E2A66;font-weight:800;text-decoration:none">تابعني بإنستغرام ويوصلك كل ملف جديد ←</a>'
def logos(f):
    if f['slug'] == 'ai-agents-prompts': ks = ['muse', 'grok', 'chatgpt', 'claude']
    elif 'muse' in f['slug']: ks = ['muse']
    elif f['cat'] == 'ChatGPT' or 'ChatGPT' in f['title']: ks = ['chatgpt']
    elif f['cat'] == 'Claude' or 'Claude' in f['title'] or 'claude' in f['slug']: ks = ['claude']
    else: ks = []
    return ''.join(f'<img src="logos/{k}.svg" alt="" width="22" height="22" style="vertical-align:middle;margin-inline-end:4px;border-radius:5px">' for k in ks)
def card(f): return f'<li data-c="{E_(tool(f))}" data-s="{E_(f["title"]+" "+f["desc"])}"><a class="hc" href="../{f["slug"]}/"><div class="card"><span class="tg">{logos(f)}{E_(tool(f))}{" · جديد" if f.get("new") else ""}{(" · " + B.AR(int(f["date"][8:])) + "/" + B.AR(int(f["date"][5:7]))) if f.get("date") else ""}</span><b>{E_(f["title"])}</b><span class="d">{E_(f["desc"])}</span></div></a></li>'
NEW = [f for f in FILES if f.get('date')]
body = ('<p class="lead" style="margin-top:22px">كل الملفات اللي نرسلها للناس بمكان واحد. ابحث أو اختر أداة. أي ملف جديد ينضاف هنا.</p>' + FOLLOW +
 '<input class="hubq" id="hq" type="search" placeholder="ابحث · Search" autocomplete="off">'
 '<div class="chp" id="chp">' + ''.join(f'<button type="button" class="{"on" if c=="الكل" else ""}" data-c="{E_(c)}">{E_(c)} ({B.AR(cnt[c])})</button>' for c in cats) + '</div>'
 + ('<h2 style="margin:18px 0 8px">🔥 الجديد</h2><ul class="hlnew" style="list-style:none;padding:0;margin:0 0 14px">' + ''.join(card(f) for f in NEW) + '</ul><h2 style="margin:8px 0">كل الملفات</h2>' if NEW else '') + '<ul id="hl">' + ''.join(card(f) for f in FILES) + '</ul>'
 '<script>(function(){var c="الكل",q="",li=[].slice.call(document.querySelectorAll("#hl li"));function ap(){li.forEach(function(x){x.hidden=!((c=="الكل"||x.dataset.c==c)&&(!q||x.dataset.s.toLowerCase().indexOf(q)>-1))})}'
 'document.getElementById("hq").oninput=function(){q=this.value.trim().toLowerCase();ap()};document.querySelectorAll("#chp button").forEach(function(b){b.onclick=function(){c=b.dataset.c;document.querySelectorAll("#chp button").forEach(function(z){z.classList.toggle("on",z===b)});ap()}})})()</script>')
pg = B.page('مكتبة الملفات المجانية', 'ملفات مجانية', '<em>مكتبة الملفات المجانية</em>', 'كل أوامرنا وأدواتنا الجاهزة بمكان واحد.', [], body,
            'حمد الخضري @hmdalkhudhari', slug='library', cprompt='')
pg = pg.replace('</head>', B.HUBCSS + '</head>', 1)
pg = pg.replace('<div class="acts">', '<div class="acts" hidden>', 1).replace('<div class="jump">', '<div class="jump" hidden>', 1)
pg = re.sub(r'<a class="back"[^>]*>[^<]*</a><br>', '', pg)
pg = pg.replace('href="../../../library/"', 'href="./"')
out = ROOT/'library'; out.mkdir(exist_ok=True); (out/'index.html').write_text(pg, encoding='utf8'); print('wrote', out/'index.html', len(FILES), 'files')
