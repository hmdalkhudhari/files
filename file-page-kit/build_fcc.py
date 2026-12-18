#!/usr/bin/env python3
"""Builds /free-claude-code/ (reel ref Dg7siN4zlKn). Steps from the official README github.com/Alishahryar1/free-claude-code, checked 2026-12-18."""
import pathlib, html, sys, re
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import build2 as B
E_ = html.escape; AR = B.AR
ROOT = pathlib.Path(__file__).parent.parent
def cbox(t): return f'<div class="pr"><p dir="ltr" style="text-align:left">{E_(t)}</p><button class="cp" type="button" data-t="{E_(t)}">{B.CP}<span>نسخ</span></button></div>'
def go(u, t): return f'<a class="go" href="{E_(u)}" target="_blank" rel="noopener">{E_(t)}</a>'
def sec(i, title, inner): return f'<section id="s{i}"><h2>{AR(i)}. {title}</h2><div class="card">{inner}</div></section>'
REPO = 'https://github.com/Alishahryar1/free-claude-code'
SH = 'curl -fsSL "https://raw.githubusercontent.com/Alishahryar1/free-claude-code/main/scripts/install.sh" | sh'
PS = '& ([scriptblock]::Create((irm "https://raw.githubusercontent.com/Alishahryar1/free-claude-code/main/scripts/install.ps1")))'
body = '<p class="lead" style="margin-top:22px">مشروع open source يخليك تشغّل Claude Code بدون اشتراك Claude: يوصله بموديلات مجانية من شركات ثانية. مو من Anthropic، والموديل المجاني مو Claude نفسه.</p>'
body += sec(1, 'قبل لا تبدأ · Before you start',
  B.steps([('Claude Code منصّب على جهازك', 'Claude Code installed on your computer'),
           ('تيرمنال: Terminal على ماك ولينكس، PowerShell على ويندوز', 'Terminal on macOS/Linux, PowerShell on Windows')])
  + '<p class="hint">المشروع مستقل وغير تابع لـAnthropic، والحدود المجانية تحددها كل شركة وممكن تتغير. · Independent project, not affiliated with Anthropic. Free limits are set by each provider and may change.</p>'
  + go(REPO, 'صفحة المشروع على GitHub ←'))
body += sec(2, 'نزّله · Install',
  B.steps([('ماك أو لينكس: الصق هذا بالتيرمنال', 'macOS / Linux: paste this in Terminal'), ('ويندوز: الصق هذا بـPowerShell', 'Windows: paste this in PowerShell'),
           ('إذا سألك اختر Claude Code', 'When prompted, choose Claude Code')])
  + cbox(SH) + cbox(PS)
  + '<p class="hint">اقرا السكربت قبل لا تشغله. · Read the script before running it.</p>')
body += sec(3, 'شغّله · Start it',
  B.steps([('ويندوز وماك: افتح Free Claude Code من سطح المكتب أو قائمة ابدأ أو التطبيقات', 'Windows / macOS: open Free Claude Code from the desktop, Start menu or Applications'),
           ('لينكس: شغّل الأمر fcc-server وخل التيرمنال مفتوح', 'Linux: run fcc-server and keep the terminal open'),
           ('تفتح لك لوحة Admin بالمتصفح', 'The Admin page opens in your browser')])
  + cbox('fcc-server'))
body += sec(4, 'اربط الشركة · Connect a provider',
  B.steps([('سوّ مفتاح API مجاني من build.nvidia.com/settings/api-keys', 'Create a free API key at build.nvidia.com/settings/api-keys'),
           ('بلوحة Admin افتح Providers ثم NVIDIA NIM واضغط Add key', 'In Admin open Providers > NVIDIA NIM and click Add key'),
           ('الصق المفتاح واضغط Save', 'Paste the key and click Save')])
  + go('https://build.nvidia.com/settings/api-keys', 'مفتاح NVIDIA ←')
  + '<p class="hint">تقدر تضيف OpenRouter (openrouter.ai/keys) أو Groq (console.groq.com/keys) بنفس الطريقة. · You can add OpenRouter or Groq the same way.</p>')
body += sec(5, 'اختار الموديل · Pick the model',
  B.steps([('خل MODEL على الافتراضي nvidia_nim/nvidia/nemotron-3-ultra-550b-a55b أو اختر غيره من القائمة', 'Keep the default MODEL or choose another from the dropdown'),
           ('اضغط Apply', 'Click Apply')]))
body += sec(6, 'شغّل Claude Code · Run it',
  B.steps([('افتح تيرمنال جديد واكتب الأمر', 'Open a new terminal and run the command'),
           ('داخل Claude Code تقدر تغيّر الموديل بالأمر /model', 'Inside Claude Code you can switch models with /model')])
  + cbox('fcc-claude')
  + '<p class="hint">إذا صار خلل شغّل fcc-doctor. · If something breaks run fcc-doctor.</p>')
sects = [('s1','١. قبل لا تبدأ'),('s2','٢. نزّله'),('s3','٣. شغّله'),('s4','٤. اربط الشركة'),('s5','٥. الموديل'),('s6','٦. شغّل')]
pg = B.page('Free Claude Code: شغّل Claude Code بدون اشتراك', 'ملف حصري للمجتمع', 'Claude Code <em>بدون اشتراك</em>',
            'ثلاث خطوات: نزّله، اربط الشركة، اختار الموديل. عربي وإنجليزي.', sects, body,
            'الخطوات من README المشروع الرسمي (github.com/Alishahryar1/free-claude-code)، آخر فحص ١٨ ديسمبر ٢٠٢٦. مشروع مستقل وغير تابع لـAnthropic. © حمد الخضري @hmdalkhudhari',
            slug='free-claude-code', cprompt=B.CPR('free-claude-code'))
pg = pg.replace('href="../../../library/"', 'href="../library/"')
pg = re.sub(r'<a href="[^"]*\.pdf" download>PDF</a>', '', pg)
out = ROOT/'free-claude-code'; out.mkdir(exist_ok=True); (out/'index.html').write_text(pg, encoding='utf8'); print('wrote', out/'index.html')
