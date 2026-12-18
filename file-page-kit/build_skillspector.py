#!/usr/bin/env python3
"""Builds /skillspector/ : scan any AI skill before installing (reel «Claude مخترق حسابك»).
Every command from NVIDIA/SkillSpector README + docs.astral.sh/uv, checked 2026-12-18."""
import pathlib, html, sys, re
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import build2 as B
E_ = html.escape; AR = B.AR
ROOT = pathlib.Path(__file__).parent.parent
def cbox(t): return f'<div class="pr code"><p dir="ltr">{E_(t)}</p><button class="cp" type="button" data-t="{E_(t)}">{B.CP}<span>نسخ</span></button></div>'
def go(u, t): return f'<a class="go" href="{E_(u)}" target="_blank" rel="noopener">{E_(t)}</a>'
def lab(t): return f'<div class="lab">{t}</div>'
def sec(i, title, inner): return f'<section id="s{i}"><h2>{AR(i)}. {title}</h2><div class="card">{inner}</div></section>'

body = '<p class="lead" style="margin-top:22px">أداة NVIDIA مجانية ومفتوحة المصدر تفحص أي Skill أو Repo قبل لا تثبته. تشتغل مثل Antivirus: تعطيك سكور من ١٠٠ وتقول لك آمن ولا لا.</p>'
body += sec(1, 'ثبّت uv · Install uv',
  B.steps([('افتح الترمنال (ماك) أو PowerShell (ويندوز)', 'Open Terminal (Mac) or PowerShell (Windows)'),
           ('انسخ أمر جهازك والصقه واضغط Enter', 'Copy the command for your computer, paste it, press Enter')])
  + lab('ماك / لينكس · Mac / Linux') + cbox('curl -LsSf https://astral.sh/uv/install.sh | sh')
  + lab('ويندوز · Windows') + cbox('powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"')
  + '<p class="hint">بعد التركيب سكّر الترمنال وافتحه من جديد. · Close and reopen the terminal afterwards.</p>'
  + go('https://docs.astral.sh/uv/getting-started/installation/', 'الدليل الرسمي لـuv ←'))
body += sec(2, 'ثبّت SkillSpector · Install SkillSpector',
  B.steps([('الصق الأمر واضغط Enter', 'Paste the command and press Enter'),
           ('تأكد إنه اشتغل بالأمر الثاني (يطلع رقم الإصدار)', 'Check it works with the second command (it prints the version)')])
  + cbox('uv tool install --python 3.13 skillspector') + cbox('skillspector --version')
  + '<p class="warn">ويندوز: إذا جهازك تابع شركة وفيه حماية WDAC ممكن يمنع الأداة. شغّلها من WSL أو Docker. · On a company Windows PC with WDAC, run it in WSL or Docker.</p>'
  + go('https://github.com/NVIDIA/SkillSpector', 'الصفحة الرسمية على GitHub ←'))
body += sec(3, 'افحص أي Skill · Scan a skill',
  B.steps([('حط مسار الـSkill أو رابطه مكان المثال', 'Replace the example with your skill path or link'),
           ('الصق الأمر واضغط Enter وانتظر التقرير', 'Paste the command, press Enter, wait for the report')])
  + lab('مجلد · Folder') + cbox('skillspector scan ./my-skill/ --no-llm')
  + lab('رابط GitHub · GitHub link') + cbox('skillspector scan https://github.com/user/my-skill --no-llm')
  + lab('ملف مضغوط · Zip file') + cbox('skillspector scan ./my-skill.zip --no-llm')
  + '<p class="hint">--no-llm = فحص بدون أي مفتاح أو حساب. · --no-llm scans with no API key or account.</p>')
body += sec(4, 'اقرأ النتيجة · Read the result',
  B.steps([('٠ إلى ٢٠ آمن (SAFE)', '0 to 20: SAFE'),
           ('٢١ إلى ٥٠ انتبه (CAUTION)', '21 to 50: CAUTION'),
           ('٥١ إلى ١٠٠ لا تثبته (DO NOT INSTALL)', '51 to 100: DO NOT INSTALL')])
  + '<p class="hint">أي مشكلة من النوع CRITICAL تعني لا تثبته حتى لو السكور واطي. اقرأ التفاصيل مو بس الرقم. · Any CRITICAL finding means do not install, even with a low score. Read the findings, not just the number.</p>'
  + go('https://docs.nvidia.com/skills/scanning-agent-skills', 'دليل NVIDIA للفحص ←'))
body += ('<section id="s5"><h2>ملاحظة · Note</h2><div class="card"><p class="hint">الفحص الثابت يرسل أسماء المكتبات وإصداراتها لموقع OSV.dev للتأكد من الثغرات المعروفة. الأداة تقلل الخطر ولا تلغيه، اقرأ أي Skill بنفسك قبل تثبيته.<br>'
         'The static scan sends dependency names and versions to OSV.dev. The tool reduces risk but does not remove it. Read any skill yourself before installing.</p></div></section>')
sects = [('s1', '١. uv'), ('s2', '٢. التثبيت'), ('s3', '٣. الفحص'), ('s4', '٤. النتيجة'), ('s5', 'ملاحظة')]
pg = B.page('SkillSpector: افحص أي Skill قبل تثبيته', 'ملف حصري للمجتمع', 'جهازك <em>مخترق؟</em> افحص أي Skill',
            'أداة NVIDIA المجانية تفحص أي Skill قبل لا تثبته. الخطوات عربي وإنجليزي.', sects, body,
            'الأوامر من الصفحة الرسمية لـSkillSpector (NVIDIA) ودليل uv، آخر فحص ١٨ ديسمبر ٢٠٢٦. © حمد الخضري @hmdalkhudhari',
            slug='skillspector', cprompt=B.CPR('skillspector'))
pg = pg.replace('href="../../../library/"', 'href="../library/"')
pg = re.sub(r'<a href="[^"]*\.pdf" download>PDF</a>', '', pg)
out = ROOT / 'skillspector'; out.mkdir(exist_ok=True); (out / 'index.html').write_text(pg, encoding='utf8'); print('wrote', out / 'index.html')
