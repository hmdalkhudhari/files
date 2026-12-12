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
     ('من الإعدادات (Settings) ← التحكم بالبيانات (Data controls) قرر إذا تسمح لميتا تستخدم محادثاتك بتدريب الذكاء الاصطناعي.', 'In Settings → Data controls, decide whether Meta may use your chats to train AI.'),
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
        ('حلّل حسابي آخر ٢٨ يوم، وقول لي أهم ٣ فرص و٣ مشاكل بالأرقام.', 'Analyze my account for the last 28 days and tell me the top 3 opportunities and 3 problems, with numbers.'),
        ('شنو أقوى ٥ أوقات نشر عندي هالأسبوع من بيانات جمهوري؟ ورتب جدولي عليها.', 'What are my 5 strongest posting times this week, from my audience data? Arrange my schedule around them.'),
        ('هذا الريل: عطه درجة هوك من ١٠ وقول لي شنو أصلح قبل النشر.', 'Score this reel\'s hook out of 10 and tell me what to fix before posting.')]),
     ('اصنع محتوى', [
        ('طلّع لي ١٠ أفكار ريلز من أكثر أسئلة جمهوري تكراراً، بهوك لكل وحدة.', 'Give me 10 reel ideas from my audience\'s most repeated questions, with a hook for each.'),
        ('عطني ٢٠ هوك لفكرة [الفكرة]، مرتبة من الأقوى، بصوتي ولهجتي.', 'Give me 20 hooks for the idea [idea], ranked strongest first, in my voice and dialect.'),
        ('ابنِ لي سلسلة ٣٠ يوم بموضوع [الموضوع]، كل يوم هوك وCTA واحد.', 'Build me a 30-day series on [topic], one hook and one CTA per day.')]),
     ('تفاعل وتواصل', [
        ('اقرأ تعليقات آخر ٥ ريلات وصنفها: أسئلة، اعتراضات، طلبات شراء.', 'Read the comments on my last 5 reels and sort them: questions, objections, buying requests.'),
        ('اكتب لي ردود قصيرة على هالتعليقات بأسلوبي، وأنا أراجعها قبل ما تنزل.', 'Write short replies to these comments in my style; I will review them before they go up.'),
        ('شنو أكثر اعتراض يتكرر عند جمهوري؟ وشلون أجاوبه بريل؟', 'What objection repeats most in my audience, and how do I answer it in a reel?')]),
     ('خطط وانشر', [
        ('جهز لي خطة محتوى الأسبوع الجاي: ريلات وكاروسيل وستوري، وأنا أوافق عليها قبل أي نشر.', 'Prepare my content plan for next week: reels, a carousel and stories; I approve it before anything is posted.'),
        ('جدول المحتوى اللي وافقت عليه بأحسن أوقات جمهوري.', 'Schedule the content I approved at my audience\'s best times.'),
        ('إذا عندي حساب إعلانات مربوط: حلل شنو شغال وشنو لا بإعلاناتي، ولا تصرف ريال بدون موافقتي.', 'If my ad account is connected: analyze what works and what does not in my ads, and do not spend a single fils without my approval.')])]
SAFE = [('اترك الموافقة شغالة: ميتا تقول ما ينشر ولا يرسل ولا يصرف شي بدون موافقتك. لا تخليه يشتغل بدون ما تشوف.', 'Keep approvals on: Meta says nothing is published, sent or spent without your approval. Never let it act unseen.'),
        ('اقرأ سجل الأحداث (audit trail): ميوز يعرض كل شي سواه وكل شي ناوي يسويه.', 'Read the audit trail: Muse shows everything it has done and plans to do.'),
        ('ابدأ بحساب واحد (إنستغرام) وبعدين وسّع. تقدر تفصل أي ربط بأي وقت من الإعدادات.', 'Start with one account (Instagram), then expand. You can disconnect any link at any time in Settings.'),
        ('التدريب: ميتا تقول رسائلك الخاصة (مثل رسائل إنستغرام) ما تُستخدم لتطوير نماذجها، وتقدر تقفل التدريب من الإعدادات ← التحكم بالبيانات.', 'Training: Meta says your private messages (such as Instagram DMs) are not used to develop its models, and you can switch training off in Settings → Data controls.'),
        ('تقدر تقول له «انسَ» موضوع أو شخص، أو تسوي إعادة ضبط (Reset) تمسح كل بياناتك عنده.', 'You can tell it to forget a topic or person, or Reset to delete all your Muse data.'),
        ('الشراء يحتاج موافقتك كل مرة، وميتا تقول ما يحتاج يشوف كلمات سرك أو بيانات بطاقتك.', 'Purchases need your approval every time, and Meta says it never needs to see your passwords or payment details.'),
        ('حد صريح: ميتا نفسها تقول إن حقن التعليمات الخبيثة (prompt injection) مشكلة لسا مو محلولة بالصناعة. لا تربط البنك ولا شي حساس، وراجع الأرقام والأسعار والمواعيد قبل ما تعتمد شي.', 'Honest limit: Meta itself says prompt injection is still an open problem in the industry. Do not connect your bank or anything sensitive, and check numbers, prices and dates before you rely on anything.'),
        ('ميوز ما يضمن انتشار ولا مبيعات: يعطيك تحليل واحتمالات، والنتيجة تعتمد على محتواك وعرضك.', 'Muse does not guarantee reach or sales: it gives analysis and probabilities, and results depend on your content and offer.')]
D = [('اليوم ١: نزل ميوز، اربط إنستغرام بس، والصق برومبت البداية.', 'Day 1: install Muse, connect Instagram only, paste the starter prompt.'),
     ('اليوم ٢: الصق برومبت تحليل الحساب واقرأ الملخص.', 'Day 2: paste the account-analysis prompt and read the summary.'),
     ('اليوم ٣: اختر أقوى ٣ فرص، واطلب ١٠ أفكار ريل بهوكاتها.', 'Day 3: pick the top 3 opportunities and ask for 10 reel ideas with hooks.'),
     ('اليوم ٤: صور ٣ ريلات من الأفكار.', 'Day 4: film 3 reels from the ideas.'),
     ('اليوم ٥: اطلب الكابشنات وخطة الأسبوع، وراجعها قبل النشر.', 'Day 5: ask for captions and the week plan, and review them before posting.'),
     ('اليوم ٦: اقرأ التعليقات وصنفها، وجهز ردود تراجعها بنفسك.', 'Day 6: read and sort the comments, and prepare replies you review yourself.'),
     ('اليوم ٧: راجع أرقام الأسبوع، كرر اللي ضرب واترك اللي مات.', 'Day 7: review the week\'s numbers, repeat what worked and drop what did not.')]
body = (
 '<p class="lead" style="margin-top:22px">دليل مختصر لتشغيل ميوز على حسابك بإنستغرام: الخطوات، برومبتين جاهزين، ١٢ أمر تجربهم، والأمان. الخطوات عربي وإنجليزي.</p>'
 + sec(1, 'شنو ميوز؟', ''.join(bi(a, e) for a, e in KNOW) + go('https://muse.ai/', 'الموقع الرسمي muse.ai ←'))
 + sec(2, 'ابدأ بـ٦ خطوات', B.steps(S) + go('https://about.fb.com/news/2026/11/muse-is-rolling-out-to-more-people-around-the-world-muse-does-the-work-you-stay-in-control/', 'شرح ميتا الرسمي للربط والإعدادات ←'))
 + sec(3, 'برومبت البداية', pr('الصق هذا بميوز · Paste to Muse', P_START, 'ما تحتاج تعبي فراغات: هو يكتشفك من حسابك.'))
 + sec(4, 'برومبت تحليل حسابك', pr('الصق هذا بميوز · Paste to Muse', P_AN, 'ميوز يشوف اللي تقدر تشوفه بحسابك. أرقام الأداء تحتاج حساب احترافي (Professional) مربوط.') + go('https://business.meta.com/news/more-ways-to-grow-your-small-business-with-muse/', 'شرح ميتا لربط الحساب الاحترافي والصفحات والإعلانات ←'))
 + sec(5, '١٢ أمر تجربهم', '<p class="hint" style="margin:0 0 6px">بدّل اللي بين [ ]. مو كل أمر متاح بكل حساب وكل سوق، والنشر والإرسال دايماً بموافقتك.</p>' + ''.join(f'<div class="lab">{E_(t)}</div>' + ''.join(short(a + '\n' + e) for a, e in rows) for t, rows in G))
 + sec(6, 'الأمان والحدود', ''.join(bi(a, e) for a, e in SAFE))
 + sec(7, 'خطة ٧ أيام', B.steps(D)))
sects = [('s1', '١. شنو ميوز'), ('s2', '٢. ٦ خطوات'), ('s3', '٣. برومبت البداية'), ('s4', '٤. تحليل حسابك'), ('s5', '٥. ١٢ أمر'), ('s6', '٦. الأمان والحدود'), ('s7', '٧. خطة ٧ أيام')]
pg = B.page('دليل ميوز لإنستغرام', 'ملف مجاني', 'ميوز <em>يشتغل على حسابك</em> بإنستغرام',
            'ميوز من ميتا ينزل بالكويت. هذا دليلك: ٦ خطوات وبرومبتين وخطة ٧ أيام.', sects, body,
            'المصادر الرسمية: about.fb.com (إعلانات ميتا عن ميوز)، business.meta.com (ميوز للأعمال)، muse.ai. تأكدنا منها ١٢ ديسمبر ٢٠٢٦، والمزايا تتغير بحسب السوق والحساب. © حمد الخضري @hmdalkhudhari',
            slug='muse-instagram', cprompt=B.CPR('muse-instagram'))
pg = pg.replace('href="../../../library/"', 'href="../library/"')
pg = re.sub(r'<a href="[^"]*\.pdf" download>PDF</a>', '', pg)
out = ROOT / 'muse-instagram'; out.mkdir(exist_ok=True); (out / 'index.html').write_text(pg, encoding='utf8'); print('wrote', out / 'index.html')
