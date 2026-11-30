#!/usr/bin/env python3
"""Builds /github-tools/ : 5 trending GitHub tools (AR+EN steps, copy buttons). Source of every command = the repo README / marketplace.json (checked 2026-11-30)."""
import re, pathlib, html, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import build2 as B
E_ = html.escape
ROOT = pathlib.Path(__file__).parent.parent
AR = B.AR

def cbox(t):  # one-line command, LTR, copy button
    return f'<div class="pr code"><p dir="ltr">{E_(t)}</p><button class="cp" type="button" data-t="{E_(t)}">{B.CP}<span>نسخ</span></button></div>'
def go(url, txt):
    return f'<a class="go" href="{E_(url)}" target="_blank" rel="noopener">{E_(txt)}</a>'
def card(i, name, stars, ar_line, en_line, who, cmds, steps, prompts, src, hint=''):
    h = f'<p class="hint">{E_(hint)}</p>' if hint else ''
    p = ''.join(f'<div class="lab">{E_(l)}</div>{B.pbox(t)}' for l, t in prompts)
    return (f'<section id="s{i}"><h2>{AR(i)}. {E_(name)}</h2><div class="card">'
            f'<h3 class="hl" style="font-family:Tajawal;text-align:right">{E_(ar_line)}</h3>'
            f'<span class="en2">{E_(en_line)}</span>'
            f'<div class="who"><span>★ {E_(stars)}</span>{"".join(f"<span>{E_(w)}</span>" for w in who)}</div>'
            f'<div class="lab">التركيب · Install</div>{"".join(cbox(c) for c in cmds)}{h}'
            f'<div class="lab">الخطوات · Steps</div>{B.steps(steps)}{p}'
            f'{go(src[0], src[1])}</div></section>')

PRE = [('افتح Claude Code (من التطبيق تبويب Code، أو من الترمنال). تحتاج خطة Claude مدفوعة', 'Open Claude Code (the Code tab in the app, or the terminal). You need a paid Claude plan'),
       ('الأوامر اللي تبدأ بـ/ تكتبها داخل Claude Code وتضغط Enter، واحد واحد', 'Commands that start with / go inside Claude Code: type each one and press Enter, one at a time'),
       ('بعد التركيب اكتب أول أمر من الكارت وشوف النتيجة', 'After installing, paste the first prompt from the card and look at the result')]

cards = ''
cards += card(1, 'last30days', '٧٨ ألف', 'يدور لك ترند أي موضوع بآخر ٣٠ يوم',
  'Search any topic across Reddit, YouTube, Hacker News and more, ranked by real engagement',
  ['صناع المحتوى', 'أفكار ريلز', 'بدون مفتاح للبداية'],
  ['/plugin marketplace add mvanhorn/last30days-skill', '/plugin install last30days'],
  [('الصق الأمر الأول وبعده الثاني داخل Claude Code', 'Paste the first command, then the second, inside Claude Code'),
   ('اكتب /last30days وبعده موضوعك وEnter', 'Type /last30days followed by your topic and press Enter'),
   ('أول مرة يعرض عليك فتح مصادر زيادة (اختياري، بعضها يحتاج مفتاح). تقدر تتخطاه', 'The first run offers extra sources (optional, some need a key). You can skip it')],
  [('أول أمر · First prompt', '/last30days Meta AI Instagram\n\nبعدها اكتب: من النتائج اعطني ٥ أفكار ريلز بالعربي، كل فكرة بهوك قوي وزاوية ما قالها غيري.\nThen ask: from the results give me 5 Arabic reel ideas, each with a strong hook and an angle nobody used yet.')],
  ('https://github.com/mvanhorn/last30days-skill', 'الريبو الرسمي ←'),
  'حسب الريبو: مصادر Reddit، Hacker News، Polymarket، GitHub تشتغل بدون أي مفتاح.')
cards += card(2, 'HyperFrames Studio', '٩٣ ألف', 'مونتاج فيديو بالكتابة: تسقط فيديوك وتقول له شنو تبي',
  'The open-source AI video editor from HeyGen: drop your footage, edit by typing',
  ['فيديوهات قصيرة', 'كابشن وهوك', 'ماك / ويندوز / لينكس'],
  ['https://hyperframes.studio/studio/download'],
  [('افتح رابط التحميل ونزّل التطبيق لجهازك (فيه خطة مجانية)', 'Open the download link and install the app (it has a free plan)'),
   ('سجل دخول وافتح مشروع جديد، وأسقط فيديوك داخله', 'Sign in, start a new project and drop your video in'),
   ('اكتب له بالنص شنو تبي: كابشن، عنوان، قص أسرع... وعدل بالكتابة أو بالإشارة', 'Type what you want: captions, a title, a faster cut... and edit by typing or pointing')],
  [('أول أمر · First prompt', 'Add big captions to this video, put a short hook title in the first 2 seconds, and cut the pauses.\n\nأضف كابشن كبير للفيديو، حط عنوان هوك قصير بأول ثانيتين، واقص الوقفات.')],
  ('https://github.com/heygen-com/hyperframes', 'الريبو الرسمي ←'),
  'الخطة المجانية تكفي للبداية، والمدفوعة ($25 بالشهر حسب الريبو) تزيد موديلات الفيديو والصوت. جرب الكابشن العربي على فيديو قصير أول، ما فحصنا دعمه.')
cards += card(3, 'Marketing Skills', '٦٣ ألف', 'عشرات المهارات التسويقية جاهزة لكلود: محتوى، إعلانات، أسعار، إيميلات',
  'A library of marketing skills for Claude: content, copywriting, ads, pricing, email, SEO',
  ['أصحاب المشاريع', 'خطة محتوى', 'كتابة إعلان'],
  ['/plugin marketplace add coreyhaines31/marketingskills', '/plugin install marketing-skills'],
  [('الصق الأمرين واحد واحد داخل Claude Code', 'Paste the two commands one at a time inside Claude Code'),
   ('أول شي خله يسوي ملف يعرف مشروعك (مهارة product-marketing)، كل المهارات تقراه', 'First let it build a file about your business (the product-marketing skill); every other skill reads it'),
   ('بعدها اطلب أي مهمة: خطة محتوى، كتابة، تحسين نص...', 'Then ask for any task: a content plan, copywriting, editing a text...')],
  [('الأمر الأول · First prompt', 'استخدم مهارة product-marketing وسوّ لي ملف عن مشروعي. مشروعي: [شنو تبيع]. جمهوري: [مين يشتري]. سعري: [السعر].\nUse the product-marketing skill and build my marketing context file. My business: [what you sell]. Audience: [who buys]. Price: [price].'),
   ('الأمر الثاني · Second prompt', 'استخدم مهارة content-strategy واعطني خطة محتوى ٣٠ يوم لانستقرام لمشروعي.\nUse the content-strategy skill and give me a 30-day Instagram content plan for my business.')],
  ('https://github.com/coreyhaines31/marketingskills', 'الريبو الرسمي ←'),
  'المهارات مكتوبة أكثر لمنتجات السوفتوير والمواقع، فاكتب وصف مشروعك بوضوح بالأمر الأول. بدّل اللي بين [ ] بمعلوماتك.')
cards += card(4, 'Claude SEO', '٣٣ ألف', 'يفحص موقعك كامل ويعطيك خطة تحسين مرتبة بالأولوية',
  'A full SEO audit of your website with a prioritized action plan, free with your Claude plan',
  ['أصحاب المواقع', 'فحص بـ١٠ دقايق', 'مجاني مع خطتك'],
  ['/plugin marketplace add AgriciDaniel/claude-seo', '/plugin install claude-seo@agricidaniel-claude-seo', '/seo setup'],
  [('الصق الأوامر الثلاثة واحد واحد (الثالث يجهز بيئته لحاله)', 'Paste the three commands one at a time (the third prepares its own environment)'),
   ('اكتب /seo audit ورابط موقعك وEnter', 'Type /seo audit followed by your website link and press Enter'),
   ('إذا صار شي غلط اكتب /seo doctor يفحص الجاهزية', 'If something goes wrong type /seo doctor to check readiness')],
  [('أول أمر · First prompt', '/seo audit https://yoursite.com\n\nبعدها اكتب: رتب لي الإصلاحات من الأسهل للأصعب وخل أول ٣ شي أسويه اليوم.\nThen ask: order the fixes from easiest to hardest and give me the first 3 to do today.')],
  ('https://github.com/AgriciDaniel/claude-seo', 'الريبو الرسمي ←'),
  'بدّل الرابط برابط موقعك.')
cards += card(5, 'UI UX Pro Max', '١٥٦ ألف', 'يعطي Claude ذوق مصمم: مواقع وصفحات هبوط شكلها احترافي',
  'Design intelligence for Claude: professional landing pages, sites and apps from a plain description',
  ['صفحة هبوط', 'موقع مشروعك', 'يحتاج Python'],
  ['/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill', '/plugin install ui-ux-pro-max@ui-ux-pro-max-skill'],
  [('تأكد عندك Python 3 (الأمر python3 --version بالترمنال). إذا ما عندك نزّله من python.org', 'Make sure you have Python 3 (run python3 --version in the terminal). If not, install it from python.org'),
   ('الصق الأمرين واحد واحد داخل Claude Code', 'Paste the two commands one at a time inside Claude Code'),
   ('اكتب طلبك عادي، وهو يشتغل لحاله لما يكون الطلب تصميم', 'Just ask normally; it switches on by itself when the request is design work')],
  [('أول أمر · First prompt', 'Build a landing page for my [your business] in a clean navy and gold style, with a hero, 3 benefits, prices and a WhatsApp button.\n\nاسو لي صفحة هبوط لـ[مشروعك] بستايل كحلي وذهبي نظيف: هيرو، ٣ مميزات، أسعار وزر واتساب.')],
  ('https://github.com/nextlevelbuilder/ui-ux-pro-max-skill', 'الريبو الرسمي ←'),
  'بدّل اللي بين [ ] بمشروعك.')

FIX = [('الأمر ما انعرف؟ تأكد إنك داخل Claude Code مو بالترمنال العادي، وإن النسخة محدثة', 'Command not found? Make sure you are inside Claude Code, not a normal terminal, and that it is up to date'),
       ('بعد تركيب أي أداة، اقفل Claude Code وافتحه من جديد قبل أول أمر', 'After installing any tool, close and reopen Claude Code before the first prompt'),
       ('إذا ما اشتغل تركيب بلوقن، افتح الريبو الرسمي (الزر تحت كل كارت) وشوف قسم Install', 'If a plugin will not install, open the official repo (the button under each card) and check its Install section')]
SRC = [('last30days', 'https://github.com/mvanhorn/last30days-skill'), ('HyperFrames', 'https://github.com/heygen-com/hyperframes'),
       ('Marketing Skills', 'https://github.com/coreyhaines31/marketingskills'), ('Claude SEO', 'https://github.com/AgriciDaniel/claude-seo'),
       ('UI UX Pro Max', 'https://github.com/nextlevelbuilder/ui-ux-pro-max-skill'), ('تركيب Claude Code (Anthropic)', 'https://code.claude.com/docs/en/quickstart'), ('أوامر /plugin من Anthropic', 'https://code.claude.com/docs/en/discover-plugins')]

def sec(i, title, inner): return f'<section id="s{i}"><h2>{title}</h2><div class="card">{inner}</div></section>'
INST = [('افتح الترمنال: ماك (Terminal)، ويندوز (PowerShell). ما استخدمته قبل؟ دليل الترمنال الرسمي تحت', 'Open a terminal: Mac (Terminal), Windows (PowerShell). New to it? The official terminal guide is linked below'),
        ('الصق أمر نظامك وEnter. ما يطلع تقدم، انتظر لين يخلص', 'Paste the command for your system and press Enter. It shows no progress, wait until it finishes'),
        ('اقفل الترمنال وافتح واحد جديد، واكتب claude --version. إذا طلع رقم فالتركيب نجح', 'Close the terminal, open a new one and type claude --version. A version number means it worked'),
        ('اكتب claude وEnter، وسجل دخول بحساب Claude (Pro أو Max أو Team) أول مرة', 'Type claude and press Enter, then sign in with your Claude account (Pro, Max or Team) the first time')]
inst = (B.steps(INST)
        + '<div class="lab">ماك / لينكس / WSL · Mac, Linux, WSL</div>' + cbox('curl -fsSL https://claude.ai/install.sh | bash')
        + '<div class="lab">ويندوز PowerShell · Windows PowerShell</div>' + cbox('irm https://claude.ai/install.ps1 | iex')
        + '<div class="lab">ويندوز CMD · Windows CMD</div>' + cbox('curl -fsSL https://claude.ai/install.cmd -o install.cmd && install.cmd && del install.cmd')
        + '<p class="hint">إذا قال claude غير معروف، المسار (PATH) ما انضاف بعد: افتح ترمنال جديد، وإذا استمر شوف Fix your PATH بالدليل الرسمي. PowerShell يعرف irm، وCMD ما يعرفه، فلا تخلط.</p>'
        + go('https://code.claude.com/docs/en/quickstart', 'دليل التركيب الرسمي من Anthropic ←'))
body = ('<p class="lead" style="margin-top:22px">٥ أدوات من GitHub نجومها بعشرات الآلاف وتحدثت هالأسبوع. كل وحدة تركبها بسطر أو سطرين وتجرب أول أمر.</p>'
        + sec(0, 'ركّب Claude Code أول · Install Claude Code first', inst) + sec(8, 'بعد التركيب · After installing', B.steps(PRE)) + cards
        + f'<section id="s6"><h2>إذا ما اشتغل · If it does not work</h2><div class="card">{B.steps(FIX)}</div></section>'
        + '<section id="s7"><h2>المصادر · Sources</h2><div class="card">' + ''.join(go(u, n + ' ←') for n, u in SRC) + '</div></section>')
sects = [('s0', 'تركيب Claude Code'), ('s8', 'بعد التركيب'), ('s1', '١. last30days'), ('s2', '٢. HyperFrames'), ('s3', '٣. Marketing Skills'), ('s4', '٤. Claude SEO'), ('s5', '٥. UI UX Pro Max'), ('s6', 'إذا ما اشتغل'), ('s7', 'المصادر')]
pg = B.page('٥ أدوات GitHub عليها طق', 'ملف حصري للمجتمع', '<em>٥ أدوات</em> من GitHub عليها طق',
            'ركّبها بسطر وحد وجرب أول أمر. كل أداة فحصناها من الريبو نفسه. الخطوات عربي وإنجليزي.', sects, body,
            'الأوامر من الريبوهات الرسمية، آخر فحص ٣٠ نوفمبر ٢٠٢٦. © حمد الخضري @hmdalkhudhari', slug='github-tools', cprompt=B.CPR('github-tools'))
pg = pg.replace('href="../../../library/"', 'href="../library/"')
pg = re.sub(r'<a href="[^"]*\.pdf" download>PDF</a>', '', pg)
out = ROOT / 'github-tools'; out.mkdir(exist_ok=True); (out / 'index.html').write_text(pg, encoding='utf8'); print('wrote', out / 'index.html')
