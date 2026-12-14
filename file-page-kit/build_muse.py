#!/usr/bin/env python3
"""Builds /muse-instagram/ people-file page (AR+EN steps, copy buttons). Facts verified from Meta official sources 2026-12-12."""
import re, pathlib, html, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import build2 as B
E_ = html.escape
ROOT = pathlib.Path(__file__).parent.parent
AR = B.AR
def sec(i, title, inner): return f'<section id="s{i}"><h2>{AR(i)}. {E_(title)}</h2><div class="card">{inner}</div></section>'
def pr(label, text, hint=''):
    h = f'<p class="hint">{E_(hint)}</p>' if hint else ''
    return f'<div class="lab">{E_(label)}</div>{B.pbox(text)}{h}'
def go(url, txt): return f'<a class="go" href="{E_(url)}" target="_blank" rel="noopener">{E_(txt)}</a>'
def short(t):
    return B.pbox(t).replace('class="pr"','class="pr open"').split('<button class="mo"')[0]
def bi(a, e): return f'<div class="stp" style="grid-template-columns:minmax(0,1fr) 1px minmax(0,1fr)"><span class="a">{E_(a)}</span><i></i><span class="e" dir="ltr">{E_(e)}</span></div>'

KNOW = [('ميوز (Muse) وكيل ذكاء اصطناعي شخصي من ميتا: تكلمه بتطبيقه أو بالموقع muse.ai أو بالواتساب، وهو يسوي الشغل مو بس يجاوب.',
         'Muse is Meta\'s personal AI agent: you talk to it in its app, on muse.ai or in WhatsApp, and it does the work instead of only answering.'),
        ('نزل بالكويت وباقي دول الخليج ١٠ ديسمبر ٢٠٢٦، للعمر ١٨ وفوق، ويدعم العربي مع أكثر من ٤٠ لغة.',
         'It launched in Kuwait and the other Gulf countries on 10 Dec 2026, for ages 18+, with Arabic among 40+ languages.'),
        ('مجاني للبداية، وفيه خطط مدفوعة لمن يبي استخدام أكثر. أسعار الخليج ما أعلنتها ميتا للحين.',
         'Free to get started, with paid plans for more usage. Meta has not announced Gulf prices yet.'),
        ('قبل أي شي حساس (إرسال، نشر، صرف) يطلب موافقتك. وتقدر تفصل أي حساب بأي وقت.',
         'It asks your approval before anything sensitive (sending, publishing, spending), and you can disconnect any account at any time.')]
S = [('نزّل التطبيق من متجر التطبيقات (iOS) أو Google Play، أو افتح الموقع muse.ai. تأكد إن الناشر ميتا.', 'Get the app from the App Store (iOS) or Google Play, or open muse.ai. Check the publisher is Meta.'),
     ('سجل دخول برقم جوالك أو إيميلك.', 'Sign in with your mobile number or email.'),
     ('اختر شنو تربط. إنستغرام يتربط تلقائياً إذا حسابك بنفس مركز الحسابات (Accounts Center) اللي سجلت فيه.', 'Choose what to connect. Instagram connects automatically when it is in the same Accounts Center you signed in with.'),
     ('خلك ببداية بسيطة: اربط إنستغرام بس. التقويم والإيميل بعدين لما ترتاح له.', 'Keep it simple: connect Instagram only. Add calendar and email later, once you are comfortable.'),
     ('الصق برومبت البداية اللي تحت.', 'Paste the starter prompt below.')]
P_START = ('أنت مساعدي الشخصي لحساب إنستغرام. ادخل حسابي المرتبط واقرأ محتواي وأرقامي وتعليقات جمهوري، واكتشف بنفسك: أنا منو، شنو أقدم أو أبيع، جمهوري منو، أقوى نقاطي، ومنافسيني. '
           'لا تسألني عن شي تقدر تشوفه بنفسك. إذا ما لقيت حساب مرتبط اطلب اسم المستخدم بس وكمل من المحتوى العام.\n'
           'كلمني بلهجتي مثل ما تلقاها بمحتواي، وردودك قصيرة وواضحة. اعرض علي أول شي اللي اكتشفته مع الدليل من أرقامي ومنشوراتي، واقترح شنو تشيل عني من اليوم.\n'
           'قواعدي: لا تنشر ولا ترسل ولا تشتري ولا تلغي شي إلا بموافقتي، وإذا مو متأكد قل مو متأكد ولا تخترع أرقام.\n\n'
           'You are my personal assistant for my Instagram account. Open my connected account, read my content, numbers and audience comments, and discover on your own: who I am, what I offer or sell, who my audience is, my strongest points and my competitors. '
           'Do not ask me anything you can see yourself. If no account is connected, ask only for my username and continue from public content.\n'
           'Talk to me in my dialect as you find it in my content, with short clear replies. First show me what you found, with evidence from my numbers and posts, and suggest what you can take off my plate from today.\n'
           'My rules: never post, send, buy or cancel anything without my approval; if you are not sure, say so and never invent numbers.')
P_AN = ('حلل حسابي بإنستغرام كأنك محلل بيانات ومخرج ريلز وخبير مبيعات. ابدأ من الحساب المرتبط، وإذا ما فيه وصول اطلب اسم المستخدم بس وكمل من المحتوى العام.\n'
        '١. من أنا: شنو أقدم، لمن، وشنو الوعد اللي يصدقه جمهوري عني فعلاً (بدليل من منشوراتي).\n'
        '٢. أحسن ٥ ريلات وأضعف ٥: ليش ضرب كل واحد وليش مات الثاني (الهوك أول ثانيتين، وين يطلع الناس، سبب الحفظ والمشاركة). استخرج «بصمة الفائز» كشي أقدر أكرره.\n'
        '٣. جمهوري: من يتابعني فعلاً، أسئلتهم المتكررة واعتراضاتهم بكلماتهم، ومنو منهم ممكن يشتري.\n'
        '٤. أقوى أوقات وأيام النشر من بيانات جمهوري أنا، مو من قواعد عامة.\n'
        '٥. ٣ فرص و٣ مشاكل بالأرقام، و١٠ أفكار ريل بهوك مكتوب حرفياً لكل فكرة.\n'
        '٦. خطة أسبوع وحدة أقدر أمشي عليها، و٣ تجارب هالشهر: كل تجربة لها فرضية ورقم يحسمها.\n'
        'قواعد الدقة: لا تخترع رقم. كل رقم اربطه بمنشوره وفترته. ما تقدر تشوفه اكتب «غير متاح» وقل شنو يلزم. فرّق بين حقيقة من البيانات واستنتاج وفرضية. لا تعدني بنتائج، عطني احتمالات وطريقة قياس. '
        'ابدأ بملخص صفحة وحدة (من أنا، أكبر ٣ نقاط قوة، أكبر ٣ تسريبات، القرار الوحيد هالأسبوع)، وبعدين التفاصيل.\n\n'
        'Analyze my Instagram account as a data analyst, reel director and sales expert. Start from the connected account; if there is no access, ask only for my username and continue from public content.\n'
        '1. Who I am: what I offer, to whom, and the promise my audience actually believes about me (with evidence from my posts).\n'
        '2. My top 5 and bottom 5 reels: why each one worked or died (hook in the first 2 seconds, where people drop, why people save and share). Extract the "winner pattern" I can repeat.\n'
        '3. My audience: who actually follows me, their repeated questions and objections in their own words, and who might buy.\n'
        '4. My best posting days and times from MY audience data, not generic rules.\n'
        '5. 3 opportunities and 3 problems with numbers, and 10 reel ideas with the hook written word for word.\n'
        '6. One week plan I can follow, and 3 experiments this month, each with a hypothesis and the number that decides it.\n'
        'Accuracy rules: never invent a number. Tie every number to its post and period. If you cannot see something, write "not available" and say what is needed. Separate fact from inference from hypothesis. Do not promise results; give probabilities and how to measure. '
        'Start with a one-page summary (who I am, top 3 strengths, top 3 leaks, the one decision this week), then the details.')
G = [('حلّل وافهم حسابك', [
 ('تحليل حسابك كامل', 'حلل حسابي آخر ٢٨ يوم، وقول لي أهم ٣ فرص و٣ مشاكل بالأرقام.', 'Analyze my account for the last 28 days and tell me the top 3 opportunities and 3 problems, with numbers.'),
 ('تشريح جمهورك', 'من يتابعني فعلاً؟ عطني أعمارهم ودولهم ولغتهم واهتماماتهم من بيانات حسابي.', 'Who actually follows me? Give me their ages, countries, language and interests from my account data.'),
 ('أوقات نشاط جمهورك', 'شنو أقوى ٥ أوقات نشر عندي هالأسبوع من بيانات جمهوري؟ ورتب جدولي عليها.', 'What are my 5 strongest posting times this week, from my audience data? Arrange my schedule around them.'),
 ('ليش ريل ضرب وريل مات', 'قارن أحسن ٣ ريلات وأضعف ٣ عندي: الهوك، وين يطلع الناس، وليش يحفظون ويشاركون.', 'Compare my best 3 and weakest 3 reels: the hook, where people drop off, and why they save and share.'),
 ('درجة هوك أي ريل قبل النشر', 'هذا الريل: عطه درجة هوك من ١٠ وقول لي شنو أصلح قبل النشر.', 'Score this reel\'s hook out of 10 and tell me what to fix before I post.'),
 ('توقع أداء مقارن بمتوسطك', 'قارن هالفكرة بمتوسط ريلاتي وقل لي احتمال أدائها، بدون وعود، وكيف أقيس.', 'Compare this idea to my average reels and give me the likelihood of how it performs, no promises, and how to measure it.'),
 ('تحليل تعليقات جمهورك', 'اقرأ تعليقات آخر ٥ ريلات: شنو يطلبون، وشنو اعتراضاتهم بكلماتهم.', 'Read the comments on my last 5 reels: what they ask for and their objections in their own words.'),
 ('كشف تسرب الفانل', 'وين يضيع الناس بين المشاهدة والتعليق والرسالة والشراء عندي بالضبط؟', 'Where exactly do people drop off between watching, commenting, messaging and buying?'),
 ('داشبورد أسبوعي', 'سوّ لي كل أسبوع ملخص: النمو، أقوى منشوراتي، الجمهور، وأفضل أوقاتي بمكان واحد.', 'Every week, make me one summary: growth, my best posts, audience and best times, in one place.'),
 ('تنبيه إذا نزل أداؤك', 'نبهني إذا نزل أداء حسابي عن المعتاد، وقل لي ليش.', 'Alert me if my account performance drops below normal, and tell me why.')]),
 ('اصنع محتوى يبيع', [
 ('أفكار ريلز من أسئلة جمهورك', 'طلّع لي ١٠ أفكار ريلز من أكثر أسئلة جمهوري تكراراً، بهوك لكل وحدة.', 'Give me 10 reel ideas from my audience\'s most repeated questions, with a hook for each.'),
 ('سكربت كلمة بكلمة بلهجتك', 'اكتب لي سكربت ريل لفكرة [الفكرة] كلمة بكلمة بلهجتي، ٣٠ ثانية.', 'Write me a word-for-word 30-second reel script for [idea] in my dialect.'),
 ('٢٠ هوك لنفس الفكرة', 'عطني ٢٠ هوك لفكرة [الفكرة]، مرتبة من الأقوى، بصوتي ولهجتي.', 'Give me 20 hooks for the idea [idea], ranked strongest first, in my voice and dialect.'),
 ('إعادة تدوير ريل ناجح', 'خذ أنجح ريل عندي وحوله لكاروسيل وستوري وجزء ثاني.', 'Take my most successful reel and turn it into a carousel, a story and a part two.'),
 ('سلسلة محتوى ٣٠ يوم', 'ابنِ لي سلسلة ٣٠ يوم بموضوع [الموضوع]، كل يوم هوك وCTA واحد.', 'Build me a 30-day series on [topic], one hook and one CTA per day.'),
 ('ركوب ترند بدون ما تضيع هويتك', 'شنو الترند اللي ماشي الحين بمجالي؟ شلون أسويه بطريقتي أنا؟', 'What trend is running in my niche right now? How do I do it my own way?'),
 ('كابشنات وCTA لكل منشور', 'اكتب لي كابشن وCTA واضح لهذا المنشور بأسلوبي.', 'Write me a caption and a clear CTA for this post in my style.'),
 ('أسئلة ستوري واستطلاعات', 'اقترح علي ٥ أسئلة واستطلاعات ستوري هالأسبوع تقرب جمهوري من الشراء.', 'Suggest 5 story questions and polls this week that move my audience closer to buying.'),
 ('محتوى لايف كامل', 'جهز لي لايف عن [الموضوع]: العنوان، الأسئلة، وإعلان قبل البث.', 'Prepare a live about [topic]: the title, the questions and an announcement before it starts.'),
 ('تقويم محتوى سنة', 'سوّ لي تقويم محتوى للسنة مربوط بمنتجاتي ومواسمي، مو عشوائي.', 'Make me a year-long content calendar tied to my products and seasons, not random.')]),
 ('صمّم وامنتج', [
 ('كفرات ريلز بهوية وحدة', 'سوّ لي كفر لهذا الريل بهويتي: ألواني وخطي، وعنوان كبير يقرأ من الشبكة.', 'Make me a cover for this reel in my identity: my colors and font, with a big title that reads in the grid.'),
 ('كاروسيلات كاملة', 'اكتب لي كاروسيل عن [الموضوع]: نص كل شريحة وتصميمها جاهز للنشر.', 'Write me a carousel about [topic]: the text and design of every slide, ready to post.'),
 ('صور ستوري وموكب تلفون', 'سوّ لي صور ستوري وموكب تلفون لعرضي أو منتجي.', 'Make me story images and a phone mockup for my offer or product.'),
 ('قص فيديو وتغيير مقاساته', 'قص هذا الفيديو لأقوى ٤٥ ثانية، ووجهه بمقاس ريلز وستوري.', 'Cut this video to its strongest 45 seconds and format it for reels and stories.'),
 ('ترجمة وكابشن محروق', 'أضف لهذا الفيديو ترجمة وكابشن محروق عشان ينشاف بدون صوت.', 'Add a translation and burned-in captions to this video so it works without sound.'),
 ('تفريغ صوتي لأي لقاء', 'فرغ لي هذا اللقاء نص مرتب أقدر أعيد استخدامه.', 'Transcribe this meeting into a clean text I can reuse.'),
 ('تحويل لقاء طويل لمقاطع قصيرة', 'حول هذا اللقاء الطويل لمقاطع قصيرة تصلح ريلات.', 'Turn this long recording into short clips that work as reels.'),
 ('صور منتجات وعروض للمتجر', 'سوّ لي صور لمنتجي الرقمي وعروضه تبيعه.', 'Make me images for my digital product and its offers that sell it.'),
 ('هوية مصغرة لحملة أو منتج', 'سوّ لي هوية مصغرة لإطلاق [المنتج]: ألوان وخط وشكل ينعرف.', 'Make me a mini identity for launching [product]: colors, font and a look people recognize.'),
 ('كتيبات وPDF', 'سوّ لي كتيب PDF مجاني عن [الموضوع] يجمع إيميلات جمهوري.', 'Make me a free PDF guide about [topic] that collects my audience\'s emails.')]),
 ('انشر وتفاعل', [
 ('جدولة ريلز وبوستات وكاروسيل', 'جدول محتوى هالأسبوع، كل حساب بوقت جمهوره الأقوى، وأنا أوافق قبل النشر.', 'Schedule this week\'s content, each account at its audience\'s strongest time, and I approve before anything posts.'),
 ('جدولة ستوريات بأوقاتها', 'جدول ستوريات هالأسبوع بأوقاتها حتى لو ما مسكت التلفون.', 'Schedule this week\'s stories at their times even when I am not on my phone.'),
 ('النشر على ثلاث حسابات', 'انشر هالفكرة على حساباتي الثلاثة، وعدل الهوك والكابشن لكل جمهور.', 'Publish this idea on my three accounts and adjust the hook and caption for each audience.'),
 ('النشر من فولدر Google Drive', 'رتب محتواي بفولدر Drive حسب الأيام، وجدول الباقي بنفسك.', 'My content is arranged by day in a Drive folder; schedule the rest yourself.'),
 ('إعادة نشر أفضل محتواك', 'اللي ضرب عندي قبل، رشح لي منه شنو أعيد نشره بتوقيت جديد.', 'Of what worked for me before, recommend what to repost at a new time.'),
 ('قراءة التعليقات وتصنيفها', 'صنف تعليقاتي: سؤال، اعتراض، طلب شراء، وكل واحد بمكانه.', 'Sort my comments: question, objection, buying request, each in its own place.'),
 ('الرد على التعليقات', 'اكتب ردود على التعليقات بنصوص أعتمدها أنا، بصوتي وبسرعة.', 'Write replies to the comments in texts I approve, in my voice and fast.'),
 ('إخفاء التعليقات المسيئة', 'حدد التعليقات المسيئة عندي واقترح إخفاءها، وأنا أقرر.', 'Flag the abusive comments on my posts and suggest hiding them; I decide.'),
 ('فرز الخاص', 'فرز رسائلي الخاصة: منو جاد ومنو يضيع وقتي.', 'Sort my DMs: who is serious and who is wasting my time.'),
 ('متابعة من تفاعل وما اشترى', 'اقترح رسالة متابعة لمن تفاعل مع عرضي وما اشترى، هذولا أقرب ناس للشراء.', 'Suggest a follow-up message for people who engaged with my offer and did not buy; they are closest to buying.')]),
 ('بِع وكبّر', [
 ('فانل كلمة مفتاحية كامل', 'ابنِ لي فانل كلمة [الكلمة]: هدية مجانية، ٥ رسائل خاص، ومتابعة بعد يوم و٣ أيام.', 'Build me a [keyword] funnel: a free gift, 5 DMs, and a follow-up after 1 and 3 days.'),
 ('تسلسل رسائل خاص يبيع', 'اكتب لي تسلسل رسائل خاص يبيع، بدون إزعاج وبدون خصم وهمي.', 'Write me a DM sequence that sells, with no pestering and no fake discounts.'),
 ('مغناطيس جمهور', 'اقترح لي ٣ هدايا مجانية تجمع إيميلات جمهوري، واختر الأقوى وبرر.', 'Suggest 3 free gifts that collect my audience\'s emails, pick the strongest and explain why.'),
 ('سلّم منتجات من المجاني للغالي', 'رتب لي درجات منتجات من المجاني للغالي، كل متابع له درجة تناسبه.', 'Lay out my product ladder from free to premium, so every follower has a step that fits.'),
 ('إعادة كتابة صفحة بيع', 'أعد كتابة صفحة البيع هذي عشان تحول أعلى من نفس الزوار.', 'Rewrite this sales page so it converts more of the same visitors.'),
 ('تسعير وعروض وحزم', 'اقترح تسعير وحزم لعرضي بسعر مبرر بقيمة، مو رقم عشوائي.', 'Suggest pricing and bundles for my offer with a price justified by value, not a random number.'),
 ('إيميلات إطلاق لطلابك القدامى', 'اكتب إيميلات إطلاق لطلابي القدامى، أدفأ جمهور عندي.', 'Write launch emails for my past students, my warmest audience.'),
 ('استرجاع من ما اشترى', 'اكتب رسالة لمن دخل صفحة البيع وطلع بدون شراء.', 'Write a message for people who visited the sales page and left without buying.'),
 ('قياس كل خطوة بالفانل', 'اقترح لي طريقة أقيس بها كل خطوة: تعليق، خاص، نقرة، شراء، بالأرقام.', 'Suggest how I measure every step: comment, DM, click, purchase, with numbers.'),
 ('تقرير مبيعات صباحي', 'كل صباح أرسل لي تقرير: شنو صار أمس بالضبط بالمبيعات والفانل.', 'Every morning send me a report: exactly what happened yesterday in sales and the funnel.')])]
P_DASH = ('سوّ لي لوحة قياس أسبوعية لحسابي بإنستغرام، وتتحدث كل أسبوع بنفس الصيغة.\n'
          '١. المؤشرات القليلة اللي أراجعها كل أسبوع (٥ إلى ٧ بالكثير): النمو، الوصول، الاحتفاظ بالهوك، الحفظ والمشاركة، التعليقات والرسائل، النقرات للرابط.\n'
          '٢. تعريف كل مؤشر بسطر، وخط الأساس الحالي من بياناتي أنا مع فترته.\n'
          '٣. أقوى ٣ منشورات هالأسبوع وأضعف ٣، وليش.\n'
          '٤. قاعدة قرار لكل مؤشر: متى أكرر الصيغة، متى أعدلها، ومتى أوقفها.\n'
          '٥. قرار واحد أسويه الأسبوع الجاي، وتجربة وحدة لها فرضية ورقم يحسمها.\n'
          'قواعد: لا تخترع رقم. ما تقدر تشوفه اكتب «غير متاح». قارن فترة بفترة مساوية، وفرق بين حقيقة واستنتاج وفرضية. لا تعدني بنتائج.\n\n'
          'Build me a weekly dashboard for my Instagram account that refreshes every week in the same format.\n'
          '1. The few metrics I review each week (5 to 7 at most): growth, reach, hook retention, saves and shares, comments and DMs, link clicks.\n'
          '2. A one-line definition of each metric, and my current baseline from my own data with its period.\n'
          '3. My top 3 and bottom 3 posts this week, and why.\n'
          '4. A decision rule for each metric: when I repeat a format, when I adjust it and when I stop it.\n'
          '5. One decision for next week, and one experiment with a hypothesis and the number that decides it.\n'
          'Rules: never invent a number. If you cannot see it, write "not available". Compare equal periods, and separate fact from inference from hypothesis. Do not promise results.')
D = [('اليوم ١: نزل ميوز، اربط إنستغرام بس، والصق برومبت البداية.', 'Day 1: install Muse, connect Instagram only, paste the starter prompt.'),
     ('اليوم ٢: الصق برومبت تحليل الحساب واقرأ الملخص.', 'Day 2: paste the account-analysis prompt and read the summary.'),
     ('اليوم ٣: اختر أقوى ٣ فرص، واطلب ١٠ أفكار ريل بهوكاتها.', 'Day 3: pick the top 3 opportunities and ask for 10 reel ideas with hooks.'),
     ('اليوم ٤: صور ٣ ريلات من الأفكار.', 'Day 4: film 3 reels from the ideas.'),
     ('اليوم ٥: اطلب الكابشنات وخطة الأسبوع، وراجعها قبل النشر.', 'Day 5: ask for captions and the week plan, and review them before posting.'),
     ('اليوم ٦: اقرأ التعليقات وصنفها، وجهز ردود تراجعها بنفسك.', 'Day 6: read and sort the comments, and prepare replies you review yourself.'),
     ('اليوم ٧: راجع أرقام الأسبوع، كرر اللي ضرب واترك اللي مات.', 'Day 7: review the week\'s numbers, repeat what worked and drop what did not.')]
body = (
 '<p class="lead" style="margin-top:22px">دليل مختصر لتشغيل ميوز على حسابك بإنستغرام: الخطوات، ٣ برومبتات جاهزة (البداية، تحليل الحساب، الداشبورد)، و٥٠ شغلة تجربها. الخطوات عربي وإنجليزي.</p>'
 + sec(1, 'شنو ميوز؟', ''.join(bi(a, e) for a, e in KNOW) + go('https://muse.ai/', 'الموقع الرسمي muse.ai ←'))
 + sec(2, 'ابدأ بـ٥ خطوات', B.steps(S) + go('https://about.fb.com/news/2026/11/muse-is-rolling-out-to-more-people-around-the-world-muse-does-the-work-you-stay-in-control/', 'شرح ميتا الرسمي للربط والإعدادات ←'))
 + sec(3, 'برومبت البداية', pr('الصق هذا بميوز · Paste to Muse', P_START, 'ما تحتاج تعبي فراغات: هو يكتشفك من حسابك.'))
 + sec(4, 'برومبت تحليل حسابك', pr('الصق هذا بميوز · Paste to Muse', P_AN, 'ميوز يشوف اللي تقدر تشوفه بحسابك. أرقام الأداء تحتاج حساب احترافي (Professional) مربوط.') + go('https://business.meta.com/news/more-ways-to-grow-your-small-business-with-muse/', 'شرح ميتا لربط الحساب الاحترافي والصفحات والإعلانات ←'))
 + sec(5, 'برومبت الداشبورد الأسبوعي', pr('الصق هذا بميوز · Paste to Muse', P_DASH, 'يعطيك لوحة قياس بنفس الصيغة كل أسبوع، وقاعدة قرار لكل رقم.'))
 + sec(6, '٥٠ شغلة تجربها', '<p class="hint" style="margin:0 0 6px">٥ مجموعات، ١٠ شغلات بكل وحدة. بدّل اللي بين [ ]. مو كل شغلة متاحة بكل حساب وكل سوق، والنشر والإرسال دايماً بموافقتك.</p>' + ''.join(f'<div class="lab">{E_(t)}</div>' + ''.join(f'<p class="hint" style="margin:10px 0 0"><b>{E_(n)}</b></p>' + short(a + '\n' + e) for n, a, e in rows) for t, rows in G))
  + sec(7, 'خطة ٧ أيام', B.steps(D)))
sects = [('s1', '١. شنو ميوز'), ('s2', '٢. ٥ خطوات'), ('s3', '٣. برومبت البداية'), ('s4', '٤. تحليل حسابك'), ('s5', '٥. الداشبورد'), ('s6', '٦. ٥٠ شغلة'), ('s7', '٧. خطة ٧ أيام')]
pg = B.page('دليل ميوز لإنستغرام', 'ملف مجاني', 'ميوز <em>يشتغل على حسابك</em> بإنستغرام',
            'ميوز من ميتا ينزل بالكويت. هذا دليلك: ٥ خطوات و٣ برومبتات و٥٠ شغلة وخطة ٧ أيام.', sects, body,
            'المصادر الرسمية: about.fb.com (إعلانات ميتا عن ميوز)، business.meta.com (ميوز للأعمال)، muse.ai. تأكدنا منها ١٢ ديسمبر ٢٠٢٦، والمزايا تتغير بحسب السوق والحساب. © حمد الخضري @hmdalkhudhari',
            slug='muse-instagram', cprompt=B.CPR('muse-instagram'))
pg = pg.replace('href="../../../library/"', 'href="../library/"')
pg = re.sub(r'<a href="[^"]*\.pdf" download>PDF</a>', '', pg)
out = ROOT / 'muse-instagram'; out.mkdir(exist_ok=True); (out / 'index.html').write_text(pg, encoding='utf8'); print('wrote', out / 'index.html')
