#!/usr/bin/env python3
"""Builds /free-ai-certificates/ people-file page (5 free AI certificates, AR+EN steps, official links)."""
import sys, pathlib, io, contextlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
with contextlib.redirect_stdout(io.StringIO()):
    import build2 as B
import re, html
E_ = html.escape; ROOT = pathlib.Path(__file__).parent.parent
def sec(i, title, inner): return f'<section id="s{i}"><h2>{B.AR(i)}. {E_(title)}</h2><div class="card">{inner}</div></section>'
def pr(label, text): return f'<div class="lab">{E_(label)}</div>{B.pbox(text)}'
def go(url, txt): return f'<a class="go" href="{E_(url)}" target="_blank" rel="noopener">{E_(txt)}</a>'
def fin(pg, slug):
    pg = pg.replace('href="../../../library/"', 'href="../library/"')
    pg = re.sub(r'<a href="[^"]*\.pdf" download>PDF</a>', '', pg)
    out = ROOT / slug; out.mkdir(exist_ok=True); (out / 'index.html').write_text(pg, encoding='utf8'); print('wrote', out / 'index.html')
SLUG = 'free-ai-certificates'
C = [
 ('IBM SkillsBuild: AI Fundamentals', 'https://skillsbuild.org/learning-catalog?topic=ai',
  'مجاني · تقريباً ٩ ساعات · ٥ أجزاء · شارة رقمية على Credly',
  [('ادخل skillsbuild.org وسوّ حساب مجاني (لازم عمرك ١٨ وفوق)', 'Go to skillsbuild.org and create a free account (18+)'),
   ('من الكتالوج افتح كورس AI Fundamentals: Foundations for Understanding AI', 'In the learning catalog open AI Fundamentals: Foundations for Understanding AI'),
   ('خلص الأجزاء الخمسة ونجح باختبار كل جزء بـ٨٠٪ وفوق', 'Finish the 5 modules and pass each end-of-module quiz with 80% or more'),
   ('توصلك الشارة على Credly وتقدر تحطها بلينكدإن', 'You receive the badge on Credly and can add it to LinkedIn')],
  'افتح IBM SkillsBuild ←'),
 ('Anthropic Academy: AI Fluency', 'https://anthropic.skilljar.com/ai-fluency-framework-foundations',
  'مجاني · من Anthropic (صانعة Claude) · شهادة إتمام',
  [('افتح صفحة الكورس AI Fluency: Framework & Foundations', 'Open the AI Fluency: Framework & Foundations course page'),
   ('اضغط Register (مجاني) وسوّ حساب', 'Click Register (free) and create an account'),
   ('خلص الدروس وبعدها الاختبار النهائي', 'Finish the lessons, then the final assessment'),
   ('تطلع لك شهادة الإتمام', 'You get your certificate of completion')],
  'افتح Anthropic Academy ←'),
 ('Elements of AI: Introduction to AI', 'https://www.elementsofai.com/',
  'مجاني · من جامعة هلسنكي · أونلاين بالكامل',
  [('ادخل elementsofai.com واضغط على كورس Introduction to AI', 'Go to elementsofai.com and pick the Introduction to AI course'),
   ('سوّ حساب مجاني وابدأ الكورس', 'Create a free account and start the course'),
   ('خلص كل الأجزاء والتمارين', 'Complete all chapters and exercises'),
   ('بعد ما تخلص الكورس تطلع لك الشهادة من حسابك', 'After you complete the course, get your certificate from your account')],
  'افتح Elements of AI ←'),
 ('Google Skills: Introduction to Generative AI', 'https://www.skills.google/course_templates/536',
  'مجاني · ٤٥ دقيقة بس · شارة من Google',
  [('افتح صفحة الكورس على skills.google', 'Open the course page on skills.google'),
   ('سجل دخول بحساب Google أو سوّ حساب جديد', 'Sign in with your Google account or join'),
   ('خلص الفيديوات والاختبار القصير', 'Finish the videos and the short quiz'),
   ('تاخذ الشارة (Badge) على ملفك', 'Earn the badge on your profile')],
  'افتح كورس Google ←'),
 ('Google Skills: Responsible AI', 'https://www.skills.google/course_templates/985',
  'مجاني · ٤ ساعات · مستوى متوسط · شارة من Google',
  [('افتح كورس Responsible AI for Developers: Fairness & Bias', 'Open Responsible AI for Developers: Fairness & Bias'),
   ('سجل دخول بنفس حساب Google Skills', 'Sign in with the same Google Skills account'),
   ('خلص الدروس والأنشطة', 'Complete the lessons and activities'),
   ('تاخذ الشارة على ملفك', 'Earn the badge on your profile')],
  'افتح كورس Google ←'),
]
body = '<p class="lead" style="margin-top:22px">٥ شهادات AI مجانية من مصادرها الرسمية (IBM وAnthropic وجامعة هلسنكي وGoogle). كل وحدة فيها الرابط الرسمي وشلون تسجل خطوة خطوة.</p>'
sects = []
for i, (name, url, meta, st, btn) in enumerate(C, 1):
    inner = f'<span class="tg">{B.E_(meta)}</span>' + B.steps(st) + pr('الرابط الرسمي · Official link', url) + go(url, btn)
    body += sec(i, name, inner); sects.append((f's{i}', f'{B.AR(i)}. {name.split(":")[0]}'))
body += '<p class="hint">كل الروابط من المواقع الرسمية، والشهادات كلها مجانية. حطها بلينكدإن وبالـCV.</p>'
pg = B.page('٥ شهادات AI مجانية تحطها بالـCV', 'ملف مجاني', '٥ شهادات <em>AI مجانية</em>',
            'من IBM وAnthropic وجامعة هلسنكي وGoogle. الروابط الرسمية وطريقة التسجيل عربي وإنجليزي.', sects, body,
            'المعلومات من المواقع الرسمية لكل شهادة. © حمد الخضري @hmdalkhudhari', slug=SLUG, cprompt=B.CPR(SLUG))
fin(pg, SLUG)
