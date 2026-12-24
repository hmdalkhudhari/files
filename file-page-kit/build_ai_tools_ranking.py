#!/usr/bin/env python3
"""Builds /ai-tools-ranking/ : tools (per task) from the collab reel with Abbas «لا تستخدم كل أدوات AI».
Tool list/order taken from the reel itself (render source main.js). Links = official sites, checked 2026-12-24."""
from _common import *
T = [
 ('للبحث والمعلومات الحديثة', 'Search & fresh info', [
   ('Perplexity', 'https://www.perplexity.ai/', 'بحث بمصادر مرتبة', 'Search with cited sources'),
   ('Gemini', 'https://gemini.google.com/', 'من Google، يبحث ويشرح', 'Google\'s assistant for search and answers')]),
 ('للكتابة والمحتوى العربي', 'Writing & Arabic content', [
   ('ChatGPT', 'https://chatgpt.com/', 'كتابة وسكربتات وأفكار', 'Writing, scripts and ideas')]),
 ('للصور', 'Images', [
   ('Nano Banana', 'https://gemini.google/overview/image-generation/', 'توليد وتعديل الصور من Google', 'Google\'s image generation and editing'),
   ('ChatGPT Image', 'https://chatgpt.com/', 'صور من نفس شات ChatGPT', 'Images inside ChatGPT')]),
 ('للفيديو', 'Video', [
   ('Seedance', 'https://seed.bytedance.com/en/seedance', 'فيديو من وصف أو صورة (ByteDance)', 'Video from text or an image (ByteDance)'),
   ('Kling', 'https://kling.ai/', 'فيديو AI من وصف أو صورة', 'AI video from text or an image')]),
 ('للصوت', 'Voice', [
   ('ElevenLabs', 'https://elevenlabs.io/', 'تحويل نص لصوت واقعي', 'Realistic text to speech'),
   ('Fish Audio', 'https://fish.audio/', 'بديل للصوت وفيه خطة مجانية', 'A voice alternative with a free plan')]),
 ('للعروض والملخصات', 'Presentations & summaries', [
   ('Gamma', 'https://gamma.app/', 'عروض تقديمية من فكرة', 'Presentations from an idea'),
   ('NotebookLM', 'https://notebook.google.com/', 'يلخص ملفاتك ويجاوب منها (صار اسمه Gemini Notebook)', 'Summarises your files and answers from them (now called Gemini Notebook)')]),
 ('لأتمتة المشاريع', 'Automating projects', [
   ('n8n', 'https://n8n.io/', 'ربط الأدوات بسير عمل تلقائي', 'Connect tools into automatic workflows'),
   ('Make', 'https://www.make.com/', 'أتمتة بدون كود', 'No-code automation')]),
 ('لتنفيذ الشغل', 'Getting the work done', [
   ('Claude Code', 'https://claude.com/product/claude-code', 'ينفذ الشغل على جهازك', 'Does the work on your computer'),
   ('ChatGPT', 'https://chatgpt.com/', 'مساعد عام للمهام', 'General assistant for tasks'),
   ('Muse', 'https://muse.ai/', 'وكيل شخصي من ميتا', 'Meta\'s personal agent')]),
]
LOGO = {'Perplexity': 'perplexity.svg', 'Gemini': 'gemini.svg', 'ChatGPT': 'openai.svg', 'Nano Banana': 'nanobanana.svg', 'ChatGPT Image': 'openai.svg', 'Seedance': 'seedance.svg', 'Kling': 'kling.svg', 'ElevenLabs': 'elevenlabs.svg', 'Fish Audio': 'fish.svg', 'NotebookLM': 'notebook.svg', 'n8n': 'n8n.svg', 'Make': 'make.svg', 'Claude Code': 'claude.svg', 'Muse': 'muse.svg', 'Gamma': 'gamma.png'}
def img(n): return f'<img src="logos/{LOGO[n]}" alt="" width="34" height="34" loading="lazy">'
# Design (Hamad 2026-12-24: tool logos, more professional): task tiles on top, then one row per tool.
CSS = """<style>
h1{margin-top:8px}.acts{grid-template-columns:1fr}.jump{top:0}section{scroll-margin-top:76px}
img[src$='gamma.png']{border-radius:50%}
.tasks{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:14px 0 6px}
.tasks a{display:flex;flex-direction:column;justify-content:space-between;gap:12px;min-height:104px;padding:14px;border:1px solid var(--line);border-radius:16px;background:#fff;color:var(--navy);text-decoration:none;font-weight:800;font-size:15.5px;line-height:1.35;box-shadow:0 1px 2px rgba(30,42,102,.05)}
.tasks .ls{display:flex}.tasks .ls i{display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:#fff;border:1px solid var(--line);margin-inline-end:-7px}
.tasks .ls img{width:19px;height:19px;object-fit:contain}
.tk{display:flex;align-items:center;gap:12px;margin:34px 0 12px}
.tk .num{flex:none;display:grid;place-items:center;width:38px;height:38px;border-radius:12px;background:var(--y);font-weight:900;font-size:19px}
.tk h2{margin:0;font-size:21px;line-height:1.25}.tk h2 small{display:block;font:500 12.5px var(--fl);color:var(--soft);direction:ltr;text-align:right;margin-top:2px}
.tools{border:1px solid var(--line);border-radius:18px;background:#fff;overflow:hidden;box-shadow:0 6px 20px rgba(30,42,102,.06)}
.tools>div+div{border-top:1px solid var(--line)}
.tl{display:flex;align-items:center;gap:12px;padding:14px;color:var(--navy);text-decoration:none}
.tl .ic{flex:none;display:grid;place-items:center;width:58px;height:58px;border-radius:15px;background:#F4F5FA}
.tl .ic img{width:34px;height:34px;object-fit:contain}
.tl .tx{flex:1;min-width:0;display:block}
.tl b{display:block;font:700 16.5px/1.3 var(--fl);direction:ltr;text-align:right}
.tl .a{display:block;font-size:14.5px;font-weight:500;color:#3D4468;line-height:1.45;margin-top:2px}
.tl .e{display:block;font:500 12px/1.4 var(--fl);color:var(--soft);direction:ltr;text-align:right;margin-top:3px}
.tl .op{flex:none;background:var(--navy);color:#fff;font-weight:800;font-size:14px;border-radius:11px;padding:9px 13px}
.tl:active,.tl:hover{background:#FAFAFD}
.ppl{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.ppl a{display:block;text-align:center;border:1px solid var(--line);border-radius:18px;padding:18px 10px 14px;color:var(--navy);text-decoration:none;box-shadow:0 6px 20px rgba(30,42,102,.06)}
.ppl img{width:76px;height:76px;border-radius:50%;object-fit:cover;border:3px solid var(--y)}
.ppl b{display:block;font-size:17px;margin-top:6px}.ppl small{display:block;font:500 12px var(--fl);color:var(--soft);direction:ltr}
.ppl .op{display:block;margin-top:12px;background:var(--navy);color:#fff;border-radius:11px;padding:9px;font-weight:800;font-size:14.5px}
a:focus-visible{outline:3px solid var(--y);outline-offset:2px}
@media print{.tasks{display:none}.tools{break-inside:avoid}}
</style>"""
b = CSS + '<h2>شنو تبي تسوي؟</h2><p class="lead">اختار مهمتك وتوصل للأداة المناسبة. · Pick your task.</p><nav class="tasks">'
b += ''.join(f'<a href="#s{i}"><span>{E_(ar)}</span><span class="ls">' + ''.join(f'<i>{img(x[0])}</i>' for x in tools) + '</span></a>' for i, (ar, en, tools) in enumerate(T, 1)) + '</nav>'
def head(num, ar, en): return f'<div class="tk"><span class="num">{num}</span><h2>{E_(ar)} <small>{E_(en)}</small></h2></div>'
def row(n, u, a, e): return f'<div><a class="tl" href="{E_(u)}" target="_blank" rel="noopener"><span class="ic">{img(n)}</span><span class="tx"><b>{E_(n)}</b><span class="a">{E_(a)}</span><span class="e">{E_(e)}</span></span><span class="op">افتح ←</span></a></div>'
sects = []
for i, (ar, en, tools) in enumerate(T, 1):
    b += f'<section id="s{i}">{head(AR(i), ar, en)}<div class="tools">' + ''.join(row(*x) for x in tools) + '</div></section>'
    sects.append((f's{i}', f'{AR(i)}. {ar}'))
n = len(T) + 1
def who(u, name, h, pic): return f'<a href="{u}" target="_blank" rel="noopener"><img src="{pic}" alt="" width="76" height="76"><b>{name}</b><small>@{h}</small><span class="op">تابع ←</span></a>'
b += f'<section id="s{n}"><h2>تابعونا للمزيد</h2><p class="lead">نشرح أدوات AI بالعربي. · Follow us for more.</p><div class="ppl">' + who('https://www.instagram.com/hmdalkhudhari', 'حمد الخضري', 'hmdalkhudhari', 'hamad.jpg') + who('https://www.instagram.com/abbaskhaldd', 'عباس خالد', 'abbaskhaldd', 'abbas.jpg') + '</div></section>'
sects.append((f's{n}', 'الحسابين'))
b += f'<section id="s{n+1}"><h2>ملاحظة · Note</h2><div class="card"><p class="hint">الخطط والحدود المجانية تتغير من أداة لأداة ومن وقت لوقت، شيّك صفحة الأسعار الرسمية قبل لا تعتمد عليها. · Plans and free limits change over time; check each official pricing page first.</p></div></section>'
sects.append((f's{n+1}', 'ملاحظة'))
write('ai-tools-ranking', 'أدوات AI لكل مهمة', 'ملف حصري للمجتمع', 'لا تستخدم كل <em>أدوات AI</em>', 'الأداة المناسبة لكل مهمة، من الفيديو مع عباس خالد. عربي وإنجليزي.', sects, b,
      'الأدوات وترتيبها من الفيديو، والروابط من المواقع الرسمية، آخر فحص ٢٤ ديسمبر ٢٠٢٦. © حمد الخضري @hmdalkhudhari')
# Hamad 2026-12-24: no 25% discount box on this page; the two account buttons take its place.
S = 'margin-top:0;background:var(--navy);color:#fff;padding:9px 6px;display:flex;align-items:center;justify-content:center;gap:8px;white-space:nowrap;font-size:15px'
P = 'width:44px;height:44px;border-radius:50%;object-fit:cover;border:2px solid var(--y);flex:none'
def acct(u, t, img): return go(u, t).replace('class="go"', f'class="go" style="{S}"').replace(f'>{t}<', f'><img src="{img}" alt="" width="44" height="44" style="{P}"><span>{t}</span><')
DUO = '<div class="duo" style="display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:14px">' + acct('https://www.instagram.com/hmdalkhudhari', 'حساب حمد', 'hamad.jpg') + acct('https://www.instagram.com/abbaskhaldd', 'حساب عباس', 'abbas.jpg') + '</div>'
f = ROOT/'ai-tools-ranking'/'index.html'
h, k = re.subn(r'<a class="gl".*?</a>', lambda m: DUO, f.read_text(encoding='utf8'), flags=re.S)
assert k == 1
# Hamad 2026-12-24: the file is public, so no «ملف حصري للمجتمع» label.
h, k = re.subn(r'<span class="kick">.*?</span>\n?', '', h)
assert k == 1
# Hamad 2026-12-24: this is a collab file, so none of his own branding on top (bar, logo, tag, library link) and no copy-for-Claude button.
for pat in (r'<nav class="bar">.*?</nav>\n?', r'<div class="logo".*?</div><div class="tag">.*?</div>\n?', r'<a class="back".*?</a>(?:<br>)?\n?', r'<button class="cl cp".*?</button>'):
    h, k = re.subn(pat, '', h, flags=re.S)
    assert k == 1, pat
f.write_text(h, encoding='utf8')
