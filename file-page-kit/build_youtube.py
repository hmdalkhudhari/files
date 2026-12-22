#!/usr/bin/env python3
"""Builds /claude-youtube/ : YouTube agent skill for Claude (reel «كلود قتل اليوتيوب»).
Source checked 2026-12-22: github.com/pedrambuilds/youtube-agent-skill README (Install, The trick, The twelve)."""
import pathlib, html, sys, re
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import build2 as B
E_ = html.escape; AR = B.AR
ROOT = pathlib.Path(__file__).parent.parent
def pbox(t, code=False): return f'<div class="pr{" code" if code else ""}"><p dir="auto">{"<br>".join(E_(l) for l in t.split(chr(10)))}</p><button class="cp" type="button" data-t="{E_(t)}">{B.CP}<span>نسخ</span></button></div>'
def go(u, t): return f'<a class="go" href="{E_(u)}" target="_blank" rel="noopener">{E_(t)}</a>'
def sec(i, title, inner): return f'<section id="s{i}"><h2>{AR(i)}. {title}</h2><div class="card">{inner}</div></section>'
GH = 'https://github.com/pedrambuilds/youtube-agent-skill'
APP = 'https://claude.com/download'
body = '<p class="lead" style="margin-top:22px">أداة مجانية تعطي Claude سكيلات خاصة باليوتيوب: يكتب السكربت، العناوين، الصور المصغرة، الشورتس، الوصف، ويرد على الكومنتات. ما ينزل شي بقناتك إلا بموافقتك. · A free set of Claude skills that runs your YouTube channel with you. Nothing goes on YouTube until you say yes.</p>'
body += sec(1, 'الأدوات · What you need',
  B.steps([('تطبيق Claude على الكمبيوتر', 'The Claude desktop app'),
           ('اشتراك Claude Pro أو أعلى (تبويب Code يحتاجه)', 'Claude Pro or higher (the Code tab needs it)')])
  + go(APP, 'حمّل تطبيق Claude ←'))
body += sec(2, 'نصّب السكيلات · Install',
  B.steps([('افتح تطبيق Claude واختار Code، واختار أي مجلد', 'Open the Claude desktop app, choose Code and pick any folder'),
           ('الصق الرابط والأمر اللي تحت', 'Paste in the link and the line below'),
           ('افتح محادثة Code يديدة عشان تطلع السكيلات', 'Start a new Code chat so the skills show up')])
  + pbox(GH + '\ninstall this skill', True)
  + '<p class="warn">لازم تبويب Code. إذا لصقت الرابط بمحادثة عادية ما يتنصب شي. · It has to be the Code tab: a normal chat installs nothing.</p>'
  + go(GH, 'صفحة الأداة على GitHub ←'))
body += sec(3, 'اطلب منه أول فيديو · Your first script',
  B.steps([('بمحادثة Code يديدة اكتب الأمر تحت ومعه فكرة الفيديو', 'In a new Code chat type the command below with your video idea'),
           ('أول مرة عطه سكربتين أو ثلاث من فيديواتك عشان يكتب بأسلوبك', 'The first time, give it two or three of your own scripts so it writes like you')])
  + pbox('/yt-script', True)
  + '<div class="lab">باقي الأوامر · The other commands</div>'
  + B.steps([('/yt-title: ١٠ عناوين من ٣٠ صيغة مجربة', 'Ten titles from thirty proven formulas'),
             ('/yt-thumb: ٣ صور مصغرة تجربها', 'Three thumbnails to test'),
             ('/yt-shorts: ٥ شورتس من كل فيديو طويل', 'Five Shorts from every long video'),
             ('/yt-seo: الوصف مع الفصول والتاقات', 'Your description with chapters and tags'),
             ('/yt-reply: يرد على الكومنتات، وينشر بموافقتك بس', 'Replies to your comments; posts only on your yes'),
             ('/yt-hook: ٣ بدايات لأول ١٥ ثانية', 'Three openings for the first fifteen seconds'),
             ('/yt-ideas: أفكار فيديوات من اللي ضارب بمجالك', 'Video ideas from what is beating its own channel in your niche'),
             ('/yt-stats: أسبوع قناتك بالأرقام', 'Your week in Studio'),
             ('/yt-plan: جدول نشر الأسبوع', 'Your upload week'),
             ('/yt-human: يشيل أسلوب الـAI من الكتابة', 'Takes the AI tells out of the writing')])
  + '<p class="hint">/yt-thumb و/yt-shorts يحتاجون ffmpeg، وClaude ينصبه لك إذا طلبت منه. · /yt-thumb and /yt-shorts need ffmpeg.</p>')
body += sec(4, 'الحركة الأقوى: وصّل Google Chrome · The trick',
  B.steps([('بـClaude روح Customize', 'In Claude, go to Customize'),
           ('بعدين Connectors', 'Then Connectors'),
           ('وصّل Google Chrome (إضافة Claude in Chrome) وأنت مسجل دخول يوتيوب', 'Connect Google Chrome (the Claude in Chrome extension), signed in to your YouTube'),
           ('الصق الأمر تحت', 'Paste the prompt below')])
  + pbox('Open my YouTube Studio, find the exact second people stop watching my videos, figure out why they left, and fix it in my next script.')
  + pbox('افتح لي YouTube Studio، ولقِ الثانية بالضبط اللي الناس توقف فيها تشوف فيديواتي، اكتشف ليش طلعوا، وصلحها بالسكربت الياي.')
  + '<p class="hint">Claude يقرا من YouTube Studio بس: ما يغير ولا يرفع ولا يحذف شي، وما يطلب الباسورد. · It only reads Studio: it never changes, uploads or deletes anything, and never asks for your password.</p>')
sects = [('s1','١. الأدوات'),('s2','٢. التنصيب'),('s3','٣. أول فيديو'),('s4','٤. Chrome')]
pg = B.page('Claude يشغّل قناتك باليوتيوب', 'ملف حصري للمجتمع', 'Claude يشغّل <em>قناتك باليوتيوب</em>',
            'سكربت، عناوين، صور مصغرة، شورتس وردود. الخطوات عربي وإنجليزي.', sects, body,
            'الخطوات من README الرسمي للأداة (github.com/pedrambuilds/youtube-agent-skill)، آخر فحص ٢٢ ديسمبر ٢٠٢٦. © حمد الخضري @hmdalkhudhari',
            slug='claude-youtube', cprompt=B.CPR('claude-youtube'))
pg = pg.replace('href="../../../library/"', 'href="../library/"')
pg = re.sub(r'<a href="[^"]*\.pdf" download>PDF</a>', '', pg)
out = ROOT/'claude-youtube'; out.mkdir(exist_ok=True); (out/'index.html').write_text(pg, encoding='utf8'); print('wrote', out/'index.html')
