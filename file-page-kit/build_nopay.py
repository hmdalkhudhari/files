#!/usr/bin/env python3
"""Builds /ai-tools-alternatives/ : 5 AI tools and the alternative shown in the reel «لا تدفع على أدوات AI».
Pairs from Hamad (confirmed 2026-12-17). Links = official sites, checked 2026-12-17."""
import pathlib, html, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import build2 as B
E_ = html.escape
ROOT = pathlib.Path(__file__).parent.parent
def go(url, txt): return f'<a class="go" href="{E_(url)}" target="_blank" rel="noopener">{E_(txt)}</a>'
def sec(i, title, inner): return f'<section id="s{i}"><h2>{title}</h2><div class="card">{inner}</div></section>'

T = [
 ('الفيديو', 'Video', 'Higgsfield', 'Kling AI', 'https://klingai.com/', 'افتح Kling AI ←',
  'سجّل بحسابك من الموقع', 'Sign up on the site', 'افتح صفحة الإنشاء (Create Now)', 'Open the create page (Create Now)',
  'اكتب وصف الفيديو اللي تبيه وجرب', 'Type a description of the video you want and try it'),
 ('الصور', 'Images', 'ChatGPT', 'Google Flow', 'https://flow.google/', 'افتح Google Flow ←',
  'ادخل بحساب Google (Sign in)', 'Sign in with your Google account', 'ابدأ مشروع جديد واختر الصور', 'Start a new project and choose images',
  'اكتب وصف الصورة وجرب', 'Describe the image you want and try it'),
 ('الصوت', 'Voice', 'ElevenLabs', 'Fish Audio', 'https://fish.audio/', 'افتح Fish Audio ←',
  'سوّ حساب (Sign Up Free)', 'Create an account (Sign Up Free)', 'اختر Text to Speech والصق نصك', 'Choose Text to Speech and paste your text',
  'اختر الصوت وجرب', 'Pick a voice and generate'),
 ('المونتاج', 'Editing', 'Premiere Pro', 'Edits من انستقرام', 'https://edits.instagram.com/', 'افتح Edits ←',
  'نزّل التطبيق من App Store أو Google Play', 'Download the app from the App Store or Google Play', 'افتحه وسجّل بحساب انستقرام', 'Open it and log in with your Instagram account',
  'ابدأ مشروع جديد وأضف الكليبات', 'Start a new project and add your clips'),
 ('البحث', 'Research', 'ChatGPT Plus', 'Perplexity', 'https://www.perplexity.ai/', 'افتح Perplexity ←',
  'افتح الموقع (تقدر تبحث مباشرة)', 'Open the site (you can search right away)', 'اكتب سؤالك بخانة البحث', 'Type your question in the search box',
  'راجع المصادر اللي يعرضها', 'Check the sources it shows'),
]
body = '<p class="lead" style="margin-top:22px">القائمة كاملة اللي بالريل: ٥ أدوات مدفوعة وبديل لكل وحدة، مع رابط الموقع الرسمي وخطوات البداية.</p>'
sects = []
for i, t in enumerate(T, 1):
    ar, en, paid, alt, url, gotxt, a1, e1, a2, e2, a3, e3 = t
    inner = (f'<div class="bi"><span class="a">بدل {paid} استخدم {alt}</span><span class="e" dir="ltr">Instead of {paid}, use {alt}</span></div>'
             + B.steps([(a1, e1), (a2, e2), (a3, e3)]) + go(url, gotxt))
    body += sec(i, f'{B.AR(i)}. {ar} · {en}', inner)
    sects.append((f's{i}', f'{B.AR(i)}. {ar}'))
body += ('<section id="s6"><h2>ملاحظة · Note</h2><div class="card"><p class="hint">الخطط والحدود المجانية تتغير من أداة لأداة ومن وقت لوقت، شيّك صفحة الأسعار الرسمية لكل أداة قبل لا تعتمد عليها بشغلك.<br>'
         'Plans and free limits change by tool and over time. Check each tool\'s official pricing page before you rely on it.</p></div></section>')
sects.append(('s6', 'ملاحظة'))
pg = B.page('لا تدفع على أدوات AI', 'ملف حصري للمجتمع', 'لا تدفع على <em>أدوات AI</em>',
            '٥ أدوات مدفوعة وبديل لكل وحدة. الخطوات عربي وإنجليزي.', sects, body,
            'الروابط من المواقع الرسمية للأدوات، آخر فحص ١٧ ديسمبر ٢٠٢٦. © حمد الخضري @hmdalkhudhari',
            slug='ai-tools-alternatives', cprompt=B.CPR('ai-tools-alternatives'))
pg = pg.replace('href="../../../library/"', 'href="../library/"')
import re
pg = re.sub(r'<a href="[^"]*\.pdf" download>PDF</a>', '', pg)
out = ROOT / 'ai-tools-alternatives'; out.mkdir(exist_ok=True); (out / 'index.html').write_text(pg, encoding='utf8'); print('wrote', out / 'index.html')
