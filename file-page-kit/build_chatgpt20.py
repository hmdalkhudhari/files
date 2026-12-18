#!/usr/bin/env python3
"""Builds /chatgpt-20-tricks/ : 20 trend things ChatGPT can do (reel: Astra lip reading Trump & Epstein, 2026-12-18).
Voice camera/screen share steps from help.openai.com/articles/8400625 (checked 2026-12-18)."""
import pathlib, html, sys, re
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import build2 as B
ROOT = pathlib.Path(__file__).parent.parent
def sec(i, title, inner): return f'<section id="s{i}"><h2>{title}</h2><div class="card">{inner}</div></section>'
UP = ('افتح ChatGPT واضغط + وارفع', 'Open ChatGPT, tap + and upload')
CAM = [('افتح تطبيق ChatGPT واضغط زر الصوت', 'Open the ChatGPT app and tap the Voice button'),
       ('اضغط زر الكاميرا (Camera) عشان يشوف', 'Tap the Camera button so it can see'),
       ('وجّه الكاميرا وقول له الأمر', 'Point the camera and say the request')]
def up(what_a, what_e): return [(f'{UP[0]} {what_a}', f'{UP[1]} {what_e}'), ('انسخ الأمر من تحت والصقه', 'Copy the prompt below and paste it'), ('اضغط إرسال وشوف النتيجة', 'Send and check the result')]
T = [
 ('يقرا الشفايف من فيديو بدون صوت', 'Lip reading', up('لقطة من الفيديو (أو الفيديو نفسه)', 'a clip or frames of the video'),
  'هذا فيديو بدون صوت. اقرا حركة الشفايف للشخص اللي بالنص وطلع لي الكلام سطر سطر، وحط جنب كل سطر نسبة تأكدك.'),
 ('يعرف شنو انكتب من صوت الكيبورد', 'Guess typing from keyboard sound', up('تسجيل صوت وأنت تكتب على الكيبورد', 'a recording of you typing'),
  'هذا تسجيل صوت كيبورد. حلل صوت الضغطات وتوقع شنو الكلمة أو الجملة اللي انكتبت، وقول لي شلون وصلت لها.'),
 ('تقص ورقة وتحطها قدامه يقراها ويرد عليك', 'Read paper through the camera', CAM,
  'اقرا اللي مكتوب بالورقة اللي قدام الكاميرا ورد علي بصوت.'),
 ('يحل أي مسألة من صورة', 'Solve a problem from a photo', up('صورة المسألة', 'a photo of the problem'),
  'حل هالمسألة خطوة خطوة واشرح لي كل خطوة بكلام بسيط، وبالنهاية عطني مسألة شبهها أتدرب عليها.'),
 ('يترجم لك المنيو أو اللوحة مباشرة', 'Live translate a menu or sign', CAM,
  'ترجم لي اللي قدام الكاميرا للعربي، وقول لي شنو أحسن طلب فيه.'),
 ('يحول رسمة بالقلم لموقع شغال', 'Sketch to working website', up('صورة الرسمة اللي رسمتها على ورقة', 'a photo of your paper sketch'),
  'حوّل هالرسمة لصفحة موقع شغالة بملف HTML واحد، نفس الترتيب اللي بالرسمة، وخل شكلها حديث ومرتب وتشتغل على التلفون.'),
 ('يحولك لمجسم بعلبة مثل الألعاب', 'Turn yourself into a boxed action figure', up('صورة لك واضحة', 'a clear photo of yourself'),
  'سو لي صورة مجسم لعبة لي داخل علبة بلاستيك شفافة مثل ألعاب المحلات، نفس ملامح وجهي ولبسي، ومعاي ٣ إكسسوارات من شغلي، واكتب اسمي فوق العلبة.'),
 ('يصمم إعلان لمنتجك من صورة', 'Product ad from a photo', up('صورة منتجك', 'a photo of your product'),
  'صمم إعلان انستقرام لهالمنتج بمقاس 1080×1350، خلفية فخمة تناسب المنتج، وعنوان قصير يبيع، وخل المنتج نفسه بدون أي تغيير.'),
 ('يطلع لك طبخة من صورة الثلاجة', 'Recipe from your fridge', up('صورة الثلاجة من داخل', 'a photo inside your fridge'),
  'شوف شنو موجود بالثلاجة واقترح علي ٣ طبخات أقدر أسويها الحين بس من هالأغراض، مع المقادير والخطوات.'),
 ('يقرا العقد أو الفاتورة ويطلع لك المهم', 'Summarize a contract or bill', up('صورة أو PDF العقد', 'a photo or PDF of the contract'),
  'اقرا هالعقد وطلع لي أهم ٥ نقاط، وأي بند فيه خطر علي أو التزام مخفي، واشرحه بكلام بسيط.'),
 ('يعرف وين انأخذت الصورة', 'Guess where a photo was taken', up('صورة مكان', 'a photo of a place'),
  'وين تتوقع انأخذت هالصورة؟ قول لي الدولة والمدينة، والأدلة اللي بالصورة اللي خلتك توصل لها.'),
 ('يرسم لك ديكور غرفتك قبل لا تشتري', 'Redesign your room', up('صورة غرفتك', 'a photo of your room'),
  'اقترح علي ديكور جديد لهالغرفة بنفس المساحة والشبابيك، وارسمه لي بصورة، وعطني قائمة القطع اللي أحتاجها.'),
 ('يحول جدول مكتوب بخط اليد لإكسل', 'Handwritten table to Excel', up('صورة الجدول المكتوب بإيدك', 'a photo of the handwritten table'),
  'حوّل هالجدول لملف Excel أقدر أنزله، نفس الأعمدة والأرقام، وجمّع المجموع بآخر سطر.'),
 ('يقارن لك منتجين من صورهم', 'Compare two products', up('صورة المنتجين', 'photos of both products'),
  'قارن بين هالمنتجين بجدول: السعر التقريبي، المميزات، العيوب، ولمنو يناسب كل واحد. وبالنهاية قول لي أي واحد تختار لو كنت مكاني.'),
 ('يشرح لك أي جهاز أو قطعة تصورها', 'Explain anything on camera', CAM,
  'شنو هالقطعة اللي قدام الكاميرا وشلون تشتغل؟ وإذا فيها مشكلة قول لي شلون أصلحها.'),
 ('يسوي لك مقابلة عمل تجريبية بالصوت', 'Mock job interview by voice',
  [('افتح تطبيق ChatGPT واضغط زر الصوت', 'Open the ChatGPT app and tap Voice'), ('قول له الأمر اللي تحت', 'Say the prompt below'), ('جاوب وخذ تقييمه بالنهاية', 'Answer and get feedback at the end')],
  'سو لي مقابلة عمل لوظيفة [اسم الوظيفة]. اسألني سؤال سؤال وانتظر جوابي، وبالنهاية قيّمني من ١٠ وقول لي شنو أحسن.'),
 ('يحول فويساتك لخطة مرتبة', 'Voice notes to a plan',
  [('افتح ChatGPT واضغط زر المايك (الإملاء)', 'Open ChatGPT and tap the mic (dictation)'), ('تكلم عن أفكارك بدون ترتيب', 'Talk through your ideas freely'), ('الصق الأمر تحت كلامك وأرسل', 'Add the prompt below and send')],
  'رتب كلامي اللي فوق لخطة واضحة: الهدف، الخطوات بالترتيب، والمواعيد. وأي شي ناقص اسألني عنه.'),
 ('يحلل حسابك بانستقرام من سكرين', 'Analyze your Instagram from a screenshot', up('سكرين شوت لصفحة حسابك', 'a screenshot of your profile'),
  'حلل حسابي من هالسكرين: البايو، الصور، والمحتوى. عطني ٣ أشياء أغيرها الحين و١٠ أفكار ريلز تناسب حسابي.'),
 ('يسوي لك خطة رحلة كاملة', 'Plan a full trip',
  [('افتح ChatGPT', 'Open ChatGPT'), ('انسخ الأمر وعدل المدينة والأيام والميزانية', 'Copy the prompt and edit city, days and budget'), ('أرسل واطلب منه يعدل لين تعجبك', 'Send and ask for changes until you like it')],
  'سو لي خطة رحلة لـ[المدينة] لمدة [عدد الأيام] أيام بميزانية [المبلغ]، يوم يوم: الأماكن، المطاعم، والمواصلات، وحط الأماكن القريبة من بعض بنفس اليوم.'),
 ('يشوف شاشتك ويعلمك أي برنامج', 'Screen share to learn any app',
  [('افتح تطبيق ChatGPT واضغط زر الصوت', 'Open the ChatGPT app and tap Voice'), ('اضغط ••• واختر Share Screen', 'Tap ••• and choose Share Screen'), ('افتح البرنامج وقول له الأمر', 'Open the app and say the request')],
  'شوف شاشتي وعلمني خطوة خطوة شلون أسوي [اللي تبيه] بهالبرنامج، وانتظرني بعد كل خطوة.'),
]
body = ('<p class="lead" style="margin-top:22px">٢٠ شغلة خيالية يسويها ChatGPT Astra (GPT-6.3 Astra، الموديل الجديد من OpenAI اللي يفهم الصوت والفيديو مباشرة)، مثل قراءة الشفايف وصوت الكيبورد والورقة قدام الكاميرا. قبل لا تبدأ اختار Astra من قائمة الموديلات فوق بـChatGPT. كل شغلة: الخطوات عربي وإنجليزي، وأمر جاهز بزر نسخ.</p>')
sects = []
for i, (ar, en, st, pr) in enumerate(T, 1):
    body += sec(i, f'{B.AR(i)}. {ar}', B.steps(st) + B.pbox(pr))
    sects.append((f's{i}', f'{B.AR(i)}. {ar}'))
n = len(T) + 1
body += (f'<section id="s{n}"><h2>ملاحظة · Note</h2><div class="card"><p class="hint">الكاميرا ومشاركة الشاشة بالصوت موجودة بتطبيق ChatGPT للتلفون (آيفون وأندرويد) وحسب اشتراكك، والحدود تتغير. النتائج تقدير من الـAI، راجعها قبل لا تعتمد عليها.<br>'
         'Camera and screen sharing in Voice are in the ChatGPT mobile apps (iOS and Android) for eligible plans, and limits change. Results are AI estimates, so check them before you rely on them.</p>'
         '<a class="go" href="https://openai.com/index/introducing-gpt-6-3-astra/" target="_blank" rel="noopener">إعلان GPT-6.3 Astra الرسمي ←</a> <a class="go" href="https://help.openai.com/articles/8400625" target="_blank" rel="noopener">صفحة ChatGPT Voice الرسمية ←</a></div></section>')
sects.append((f's{n}', 'ملاحظة'))
pg = B.page('٢٠ شغلة خيالية يسويها ChatGPT Astra', 'ملف حصري للمجتمع', '٢٠ شغلة <em>خيالية</em> يسويها ChatGPT Astra',
            'قراءة الشفايف، صوت الكيبورد، الورقة قدام الكاميرا و١٧ غيرها. أوامر جاهزة بزر نسخ.', sects, body,
            'الخطوات من صفحات OpenAI الرسمية، آخر فحص ١٨ ديسمبر ٢٠٢٦. © حمد الخضري @hmdalkhudhari',
            slug='chatgpt-20-tricks', cprompt=B.CPR('chatgpt-20-tricks'))
pg = pg.replace('href="../../../library/"', 'href="../library/"')
pg = re.sub(r'<a href="[^"]*\.pdf" download>PDF</a>', '', pg)
out = ROOT / 'chatgpt-20-tricks'; out.mkdir(exist_ok=True); (out / 'index.html').write_text(pg, encoding='utf8'); print('wrote', out / 'index.html')
