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
b = '<p class="lead" style="margin-top:22px">كل الأدوات اللي ذكرناها بالفيديو، لكل مهمة، مع الرابط الرسمي. · Every tool from the video, by task, with the official link.</p>'
sects = []
for i, (ar, en, tools) in enumerate(T, 1):
    inner = ''.join(f'<div class="stp" style="grid-template-columns:minmax(0,1fr) 1px minmax(0,1fr)"><span class="a"><b>{E_(n)}</b>: {E_(a)}</span><i></i><span class="e" dir="ltr">{E_(e)}</span></div>' + go(u, f'افتح {n} ←') for n, u, a, e in tools)
    b += sec(i, f'{ar} · {en}', inner); sects.append((f's{i}', f'{AR(i)}. {ar}'))
n = len(T) + 1
b += f'<section id="s{n}"><h2>الحسابين · The accounts</h2><div class="card">' + go('https://www.instagram.com/hmdalkhudhari', 'حمد الخضري @hmdalkhudhari ←') + go('https://www.instagram.com/abbaskhaldd', 'عباس خالد @abbaskhaldd ←') + '</div></section>'
sects.append((f's{n}', 'الحسابين'))
b += f'<section id="s{n+1}"><h2>ملاحظة · Note</h2><div class="card"><p class="hint">الخطط والحدود المجانية تتغير من أداة لأداة ومن وقت لوقت، شيّك صفحة الأسعار الرسمية قبل لا تعتمد عليها. · Plans and free limits change over time; check each official pricing page first.</p></div></section>'
sects.append((f's{n+1}', 'ملاحظة'))
write('ai-tools-ranking', 'أدوات AI لكل مهمة', 'ملف حصري للمجتمع', 'لا تستخدم كل <em>أدوات AI</em>', 'الأداة المناسبة لكل مهمة، من الفيديو مع عباس خالد. عربي وإنجليزي.', sects, b,
      'الأدوات وترتيبها من الفيديو، والروابط من المواقع الرسمية، آخر فحص ٢٤ ديسمبر ٢٠٢٦. © حمد الخضري @hmdalkhudhari')
# Hamad 2026-12-24: no 25% discount box on this page; the two account buttons take its place.
S = 'margin-top:0;background:var(--navy);color:#fff;padding:9px 6px;display:flex;align-items:center;justify-content:center;gap:10px'
P = 'width:44px;height:44px;border-radius:50%;object-fit:cover;border:2px solid var(--y);flex:none'
def acct(u, t, img): return go(u, t).replace('class="go"', f'class="go" style="{S}"').replace(f'>{t}<', f'><img src="{img}" alt="" width="44" height="44" style="{P}"><span>{t}</span><')
DUO = '<div class="duo" style="display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:14px">' + acct('https://www.instagram.com/hmdalkhudhari', 'حساب حمد', 'hamad.jpg') + acct('https://www.instagram.com/abbaskhaldd', 'حساب عباس', 'abbas.jpg') + '</div>'
f = ROOT/'ai-tools-ranking'/'index.html'
h, k = re.subn(r'<a class="gl".*?</a>', lambda m: DUO, f.read_text(encoding='utf8'), flags=re.S)
assert k == 1
# Hamad 2026-12-24: the file is public, so no «ملف حصري للمجتمع» label.
h, k = re.subn(r'<span class="kick">.*?</span>\n?', '', h)
assert k == 1
f.write_text(h, encoding='utf8')
