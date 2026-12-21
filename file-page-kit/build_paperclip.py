#!/usr/bin/env python3
"""Builds /paperclip/ : Paperclip = open-source company of AI agents (reel «Claude يسويلك شركة كاملة»).
Sources checked 2026-12-21: github.com/paperclipai/paperclip README (Quickstart), docs.paperclip.ing."""
import pathlib, html, sys, re
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import build2 as B
E_ = html.escape; AR = B.AR
ROOT = pathlib.Path(__file__).parent.parent
def pbox(t, code=False): return f'<div class="pr{" code" if code else ""}"><p dir="auto">{"<br>".join(E_(l) for l in t.split(chr(10)))}</p><button class="cp" type="button" data-t="{E_(t)}">{B.CP}<span>نسخ</span></button></div>'
def go(u, t): return f'<a class="go" href="{E_(u)}" target="_blank" rel="noopener">{E_(t)}</a>'
def sec(i, title, inner): return f'<section id="s{i}"><h2>{AR(i)}. {title}</h2><div class="card">{inner}</div></section>'
GH = 'https://github.com/paperclipai/paperclip'
DOCS = 'https://docs.paperclip.ing/guides/getting-started/five-minute-path/'
INST = 'https://docs.paperclip.ing/reference/cli/installation/'
NODE = 'https://nodejs.org/en/download'
body = '<p class="lead" style="margin-top:22px">Paperclip برنامج مفتوح المصدر (مجاني) يسوي لك شركة من موظفين AI: تحط الهدف، وتوظف مبرمج ومصمم ومسوق، ويشتغلون وأنت تتابع من لوحة وحدة. · Open-source software that runs a company of AI agents from one dashboard.</p>'
body += sec(1, 'الأدوات · What you need',
  B.steps([('برنامج Node.js إصدار 24.11 أو أحدث', 'Node.js 24.11 or newer'),
           ('مفتاح أو اشتراك لأي موديل تشغّله (مثل Claude أو Codex)', 'An account or API key for the agent you will run (e.g. Claude or Codex)')])
  + go(NODE, 'حمّل Node.js ←'))
body += sec(2, 'نصّب Paperclip · Install',
  B.steps([('افتح الترمنال (Terminal) على جهازك', 'Open a terminal on your computer'),
           ('الصق الأمر تحت واضغط Enter', 'Paste the command below and press Enter')])
  + pbox('npx paperclipai@latest onboard --yes', True)
  + '<p class="hint">يشتغل محلياً على جهازك، وما يحتاج حساب Paperclip. · Runs locally; no Paperclip account is needed.</p>')
body += sec(3, 'أو خلّ Claude ينصبه عنك · Or let Claude install it',
  B.steps([('افتح Claude Code', 'Open Claude Code'),
           ('الصق الأمر تحت', 'Paste the prompt below')])
  + pbox('نصّب لي Paperclip حسب دليل التنصيب الرسمي هذا وشغّله على جهازي: https://docs.paperclip.ing/reference/cli/installation/\nInstall Paperclip for me following the official installation guide above and start it on my machine.')
  + go(INST, 'دليل التنصيب الرسمي ←'))
body += sec(4, 'سوّ شركتك · Create your company',
  B.steps([('افتح لوحة Paperclip اللي تفتح بعد التنصيب', 'Open the Paperclip dashboard that opens after install'),
           ('اكتب هدف الشركة بجملة وحدة', 'Write the company goal in one sentence'),
           ('وظّف الفريق: مدير تنفيذي، مبرمج، مصمم، مسوق، وكل واحد تربطه بموديل (Claude أو غيره)', 'Hire the team: CEO, engineer, designer, marketer, and connect each to a model such as Claude'),
           ('راجع الخطة، حدد ميزانية لكل موظف، واضغط تشغيل', 'Review the plan, set a budget per agent, and hit run')])
  + pbox('هدف الشركة: أبني تطبيق ملاحظات يوصل ١٠٠٠ مشترك.\nCompany goal: Build a notes app and reach 1,000 subscribers.')
  + go(DOCS, 'الدليل الرسمي (٥ دقايق) ←'))
body += sec(5, 'تابع الشغل · Monitor the work',
  B.steps([('من اللوحة تشوف مهام كل موظف وتكلفته', 'From the dashboard see each agent\'s tasks and cost'),
           ('الموظفين يصحون بالمهام اللي تنعطيهم، وتقدر تدخل وتعدّل بأي وقت', 'Agents wake for assigned work, and you can step in and change course any time')])
  + '<p class="hint">ما يحتاج تراقب كل شي: الميزانية توقف الشغل إذا وصلت الحد. · Budgets pause work when the limit is reached.</p>'
  + go(GH, 'صفحة المشروع على GitHub ←'))
sects = [('s1','١. الأدوات'),('s2','٢. التنصيب'),('s3','٣. Claude'),('s4','٤. شركتك'),('s5','٥. تابع')]
pg = B.page('Claude يسويلك شركة كاملة', 'ملف حصري للمجتمع', 'شركة كاملة <em>كلها AI</em>',
            'Paperclip: مبرمج ومصمم ومسوق يشتغلون لك. الخطوات عربي وإنجليزي.', sects, body,
            'الخطوات من README الرسمي لـPaperclip (github.com/paperclipai/paperclip) ودليله docs.paperclip.ing، آخر فحص ٢١ ديسمبر ٢٠٢٦. © حمد الخضري @hmdalkhudhari',
            slug='paperclip', cprompt=B.CPR('paperclip'))
pg = pg.replace('href="../../../library/"', 'href="../library/"')
pg = re.sub(r'<a href="[^"]*\.pdf" download>PDF</a>', '', pg)
out = ROOT/'paperclip'; out.mkdir(exist_ok=True); (out/'index.html').write_text(pg, encoding='utf8'); print('wrote', out/'index.html')
