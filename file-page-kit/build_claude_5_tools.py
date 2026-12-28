#!/usr/bin/env python3
"""Builds /claude-5-tools/ (reel «لحظة، لا تستخدم Claude قبل ما تثبت هذه الخمس أدوات»).
Install commands copied from each repo's README on GitHub (opened 2026-12-28)."""
from _common import *
GH = 'https://github.com/'
def tool(i, name, lead, steps, cmds, need, repo):
    boxes = ''.join(B.pbox(c) for c in cmds)
    return sec(i, name, f'<p class="lead">{lead}</p>' + B.steps(steps) + boxes
               + f'<p class="hint">{need}</p>' + go(GH + repo, 'الصفحة الرسمية على GitHub ←'))
b = sec(1, 'قبل ما تبدأ · Before you start', B.steps([
    ('الأدوات الخمس تشتغل داخل Claude Code، ويحتاج اشتراك Claude مدفوع أو رصيد API', 'All five run inside Claude Code, which needs a paid Claude plan or API credit'),
    ('الأوامر اللي تبدأ بـ npx تنكتب في الـTerminal، وتحتاج Node.js مثبت', 'Commands starting with npx go in the terminal and need Node.js'),
    ('الأوامر اللي تبدأ بـ / تنكتب داخل Claude Code، أمر واحد كل مرة', 'Commands starting with / go inside Claude Code, one at a time'),
  ]) + go('https://nodejs.org/', 'تنزيل Node.js ←'))
b += tool(2, 'Claude Video Vision', 'عيون وأذون لـClaude: يشوف الفيديو ويسمعه ويقول لك شنو الغلط فيه. · Lets Claude watch and hear a video.',
  [('ثبته بأول أمرين داخل Claude Code', 'Install it with the first two commands inside Claude Code'),
   ('شغل أمر الإعداد واختر طريقة الصوت', 'Run the setup command and choose how audio is processed'),
   ('جربه على أي فيديو عندك', 'Try it on any video you have')],
  ['/plugin marketplace add https://github.com/jordanrendric/claude-video-vision', '/plugin install claude-video-vision', '/claude-video-vision:setup-video-vision', '/watch-video path/to/video.mp4'],
  'الأداة مجانية، وتحتاج Node.js 24 أو أحدث وffmpeg. للصوت: مفتاح Gemini (له حد مجاني)، أو Whisper على جهازك مجاناً، أو OpenAI بفلوس. · Free; needs Node.js 24+ and ffmpeg. Audio: a Gemini API key (free tier), local Whisper (free) or OpenAI (paid).',
  'jordanrendric/claude-video-vision')
b += tool(3, 'GSAP Skills', 'السكيلات الرسمية من GSAP: حركات احترافية لموقعك. · Official GSAP skills for professional website animation.',
  [('الصق الأمر في الـTerminal واختر Claude Code', 'Paste the command in the terminal and pick Claude Code'),
   ('اطلب الحركة اللي تبيها', 'Ask for the animation you want')],
  ['npx skills add https://github.com/greensock/gsap-skills', 'استخدم GSAP وخل أقسام الصفحة تطلع بحركة ناعمة مع السكرول.\nUse GSAP to reveal the page sections smoothly on scroll.'],
  'مجانية بالكامل مع كل إضافات GSAP، وما تحتاج مفتاح. · Completely free, including every GSAP plugin. No key needed.',
  'greensock/gsap-skills')
b += tool(4, 'Motion Skills', 'سكيلات تخلي Claude يسوي لك فيديوات موشن. · Skills that let Claude make motion videos.',
  [('الصق الأمر في الـTerminal', 'Paste the command in the terminal'),
   ('اطلب الفيديو بكلامك', 'Ask for the video in your own words')],
  ['npx skills add iart-ai/motion-skills', 'سوّ لي فيديو موشن ٢٠ ثانية عن مشروعي، وتأكد من كم فريم قبل ما تخلص.\nMake a 20-second motion video about my project, and check a few frames before you finish.'],
  'السكيلات مجانية وبدون مفتاح. هذا الأمر يثبت ١٠ سكيلات أساسية، والباقي (أكثر من ٥٦) بحزم ثانية بنفس الصفحة. خدمة iArt أونلاين منفصلة، والربط معها (MCP) يحتاج اشتراك مدفوع. · Free, no key. This installs the 10 core skills; the rest of the 56+ come in separate packs. The iArt MCP connection needs a paid plan.',
  'iart-ai/motion-skills')
b += tool(5, 'Claude-Mem', 'ذاكرة لـClaude: يتذكر شغلك من جلسة لجلسة بدون ما تعيد الشرح. · Memory that carries over between sessions.',
  [('الصق الأمر في الـTerminal واختر Claude Code', 'Paste the command in the terminal and pick Claude Code'),
   ('سكر Claude Code وافتحه من جديد', 'Restart Claude Code'),
   ('اشتغل عادي، والجلسة الثانية تبدأ وهو متذكر', 'Work as usual; your second session opens with memory')],
  ['npx claude-mem install'],
  'مجاني والذاكرة تنحفظ على جهازك. المزامنة السحابية اختيارية: ٣٠ يوم مجاناً ثم ١٢ دولار بالشهر. إحصائيات الاستخدام شغالة تلقائياً، وتطفيها بالأمر npx claude-mem telemetry disable · Free and stored on your computer. Cloud Sync is optional ($12/month after a 30-day trial). Usage analytics are on by default; the command above turns them off.',
  'thedotmack/claude-mem')
b += tool(6, 'Impeccable', 'يخلي تصميم موقعك ما يبين إنه AI. · Stops your designs from looking AI-made.',
  [('افتح مجلد مشروعك في الـTerminal والصق أول أمر', 'Open your project folder in the terminal and paste the first command'),
   ('سكر Claude Code وافتحه، وشغل أمر init مرة وحدة لكل مشروع', 'Reload Claude Code and run init once per project'),
   ('اطلب نقد الصفحة وصلح اللي يطلع لك', 'Ask for a critique and fix what it finds')],
  ['npx impeccable install', '/impeccable init', '/impeccable critique the landing page'],
  'مجاني وما يحتاج حساب ولا مفتاح. · Free, no account or key needed.',
  'pbakaus/impeccable')
sects = [('s1','قبل ما تبدأ'),('s2','Video Vision'),('s3','GSAP'),('s4','Motion'),('s5','Claude-Mem'),('s6','Impeccable')]
write('claude-5-tools', '٥ أدوات مجانية لـClaude', 'ملف مجاني', 'لا تستخدم Claude <em>قبل ما تثبت هذي</em>', '٥ أدوات مجانية بأوامر تثبيتها الرسمية. انسخ والصق، عربي وإنجليزي.', sects, b,
      'الأوامر من صفحات الأدوات الرسمية على GitHub، آخر فحص ٢٨ ديسمبر ٢٠٢٦. © حمد الخضري @hmdalkhudhari')
