#!/usr/bin/env python3
"""Builds /claude-widget/ : Claude Home Screen widget on iPhone (reel DhFan0FuksU ref).
Every step from support.claude.com/en/articles/18999074 + claude.com/changelog/home-screen-widgets-from-claude, checked 2026-12-18."""
import pathlib, html, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import build2 as B
E_ = html.escape; AR = B.AR
ROOT = pathlib.Path(__file__).parent.parent
def pbox(t): return f'<div class="pr"><p dir="auto">{E_(t)}</p><button class="cp" type="button" data-t="{E_(t)}">{B.CP}<span>نسخ</span></button></div>'
def go(u, t): return f'<a class="go" href="{E_(u)}" target="_blank" rel="noopener">{E_(t)}</a>'
def sec(i, title, inner): return f'<section id="s{i}"><h2>{AR(i)}. {title}</h2><div class="card">{inner}</div></section>'
OFF = 'https://support.claude.com/en/articles/18999074'
body = '<p class="lead" style="margin-top:22px">Claude يبني لك Widget للشاشة الرئيسية من محادثة وحدة: تقوله شنو تبي ويسويه. ميزة بيتا للآيفون.</p>'
body += sec(1, 'قبل لا تبدأ · Before you start',
  B.steps([('اشتراك Pro أو Max أو Ultra', 'A Pro, Max or Ultra plan'),
           ('آيفون أو آيباد iOS 26.4 أو أحدث', 'iPhone or iPad on iOS 26.4 or later'),
           ('حدّث تطبيق Claude لآخر إصدار', 'Update the Claude app to the latest version')])
  + '<p class="hint">أفضل نتيجة مع أحدث موديل Opus أو Sonnet. ما تقدر تسوي Widget بمحادثة التصفح الخفي (Incognito). · Best results with the newest Opus or Sonnet. Not available in incognito chats.</p>'
  + go(OFF, 'الصفحة الرسمية ←'))
body += sec(2, 'اطلب الـWidget · Ask for it',
  B.steps([('افتح محادثة جديدة بتطبيق Claude', 'Open a new chat in the Claude app'),
           ('اكتب شنو تبي (انسخ المثال وغيّره)', 'Describe what you want (copy the example and change it)'),
           ('أو ابدأ من قالب: الإعدادات ← Widgets', 'Or start from a template: Settings > Widgets')])
  + pbox('Make me a widget that shows my next meetings every morning at 7 AM')
  + pbox('Make me a widget that counts the days left until my trip')
  + '<p class="hint">الأمثلة بالإنجليزي لأن صفحة Claude الرسمية تستخدم الإنجليزي، بس تقدر تكتب بالعربي. · Examples are in English like the official page; you can also write in Arabic.</p>')
body += sec(3, 'اسمح بالوصول · Allow access',
  B.steps([('إذا الـWidget يستخدم تطبيق متصل أو موقع، اضغط Allow داخل تطبيق Claude', 'If it uses a connected app or a website, tap Allow in the Claude app'),
           ('بعدها يشتغل حتى والتطبيق مسكّر', 'After that it works even when the app is closed')])
  + '<p class="hint">كل Widget يستخدم تطبيق متصل واحد فقط. · Each widget can use one connected app only.</p>')
body += sec(4, 'ضيفه على الشاشة · Add it to your Home Screen',
  B.steps([('افتح تطبيق Claude مرة وحدة', 'Open the Claude app once'),
           ('اضغط مطوّل على الشاشة الرئيسية ثم Edit', 'Touch and hold the Home Screen, then tap Edit'),
           ('اضغط Add Widget، اختر Claude، وحرّك لقسم Widgets بالحجم اللي تبيه', 'Tap Add Widget, choose Claude, swipe to Widgets in the size you want'),
           ('اضغط Add Widget ثم Choose واختر الـWidget حقك', 'Tap Add Widget, tap Choose, and select your widget'),
           ('اضغط برا النافذة عشان تسكرها', 'Tap outside the sheet to close it')])
  + go(OFF, 'الخطوات الرسمية ←'))
body += sec(5, 'التحديث والحدود · Updates and limits',
  B.steps([('iOS يقرر وقت التحديث: غالباً كل ١٥ إلى ٦٠ دقيقة', 'iOS decides when to refresh: usually every 15 to 60 minutes'),
           ('افتح تطبيق Claude مرة بالأسبوع على الأقل، وإلا يوقف التحديث ويطلع Update in Claude', 'Open the Claude app at least weekly, or it stops updating and shows Update in Claude'),
           ('كل Widget يسأل Claude حتى ٣٠ مرة باليوم بالجهاز', 'Each widget can ask Claude up to 30 times a day per device')])
  + '<p class="hint">استخدام الـWidget يُحسب من حد اشتراكك. · Widget activity counts toward your plan usage limits.</p>')
body += sec(6, 'عدّل أو احذف · Edit or remove',
  B.steps([('للتعديل: اطلب من Claude بنفس المحادثة', 'To edit: ask Claude in the same chat'),
           ('لتغيير الحجم: اضغط مطوّل على الـWidget واختر حجم', 'To resize: touch and hold the widget, tap a size'),
           ('للإزالة: اضغط مطوّل ثم Remove Widget ثم Remove', 'To remove: touch and hold, tap Remove Widget, then Remove')]))
sects = [('s1','١. قبل لا تبدأ'),('s2','٢. اطلبه'),('s3','٣. الإذن'),('s4','٤. الإضافة'),('s5','٥. التحديث'),('s6','٦. التعديل')]
pg = B.page('Widget من Claude لشاشة الآيفون', 'ملف حصري للمجتمع', 'Claude يسوي لك <em>Widget</em> للآيفون',
            'من محادثة وحدة. الخطوات عربي وإنجليزي.', sects, body,
            'الخطوات من صفحة Claude الرسمية (support.claude.com) وإعلان Claude، آخر فحص ١٨ ديسمبر ٢٠٢٦. الميزة بيتا. © حمد الخضري @hmdalkhudhari',
            slug='claude-widget', cprompt=B.CPR('claude-widget'))
import re
pg = pg.replace('href="../../../library/"', 'href="../library/"')
pg = re.sub(r'<a href="[^"]*\.pdf" download>PDF</a>', '', pg)
out = ROOT/'claude-widget'; out.mkdir(exist_ok=True); (out/'index.html').write_text(pg, encoding='utf8'); print('wrote', out/'index.html')
