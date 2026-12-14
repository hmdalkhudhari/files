#!/usr/bin/env python3
"""Builds /ai-agents-prompts/ : one people-file page, 4 AI agents (Muse, Grok Bot, OpenAI dots, Claude Duet): differences, prices, setup, top use, prompt library.
Facts verified from official sources 2026-12-12 (x.ai, docs.x.ai, help.openai.com, openai.com, support.claude.com, about.fb.com)."""
import re, pathlib, html, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import build2 as B
E_ = html.escape
ROOT = pathlib.Path(__file__).parent.parent
AR = B.AR
LOGO = {'muse':'muse','grok':'grok','dots':'chatgpt','duet':'claude'}
def lg(k, sz=34): return f'<img src="logos/{LOGO[k]}.svg" alt="" width="{sz}" height="{sz}" style="vertical-align:middle;margin-inline-end:8px;border-radius:8px">'
def sec(i, title, inner, logo=''): return f'<section id="s{i}"><h2>{lg(logo) if logo else ""}{(AR(i)+'. ') if i else ''}{E_(title)}</h2><div class="card">{inner}</div></section>'
def go(url, txt): return f'<a class="go" href="{E_(url)}" target="_blank" rel="noopener">{E_(txt)}</a>'
def short(t): return B.pbox(t).replace('class="pr"','class="pr open"').split('<button class="mo"')[0]
def bi(a, e): return f'<div class="stp" style="grid-template-columns:minmax(0,1fr) 1px minmax(0,1fr)"><span class="a">{E_(a)}</span><i></i><span class="e" dir="ltr">{E_(e)}</span></div>'
def lab(t): return f'<div class="lab">{E_(t)}</div>'

# ---------- comparison ----------
CMP = [
 ('muse', 'ميوز Muse (ميتا)', 'Muse (Meta)',
  'وكيل شخصي: تكلمه بتطبيقه أو muse.ai أو واتساب. يربط إنستغرام وحساباتك بميتا. مجاني للبداية، أسعار الخليج ما أعلنت.',
  'Personal agent in its app, muse.ai or WhatsApp. Connects with Instagram and Meta accounts. Free to start; Gulf prices not announced.'),
 ('grok', 'قروك بوت Grok Bot (xAI)', 'Grok Bot (xAI)',
  'فريق «بوتات» شغالة ٢٤/٧ على كمبيوترها الخاص، تدخل أدواتك وتشتغل بالمتصفح، وتشتغل بروتين مجدول. تطبيق مكتب وجوال. اشتراك Premium بـ٣٠$ شهرياً.',
  'A team of bots working 24/7 on their own computer: they sign into your tools, use the browser and run scheduled routines. Desktop and mobile app. Premium is $30/month.'),
 ('dots', 'دوت dots (OpenAI)', 'dots (OpenAI, inside ChatGPT)',
  'مساعد استباقي داخل ChatGPT له كمبيوتر سحابي، يكمل شغلك بين المحادثات ويطلع لك بتحديثات. مضمّن مع Plus وPro وBusiness.',
  'A proactive assistant inside ChatGPT with its own cloud computer; keeps working between chats and reaches out with updates. Included with Plus, Pro and Business.'),
 ('duet', 'دويت Claude Duet (Anthropic)', 'Claude Duet (Anthropic)',
  'مساعد يشتغل على حساب Claude: ذاكرتك وسكيلاتك وكونكترزك موجودة من أول رسالة. بريف كل صباح، وشغل أكبر يطلع ملفات بتبويب Make. بدون سعر إضافي مع Pro وMax وUltra وTeam. الكويت بقائمة الدول المدعومة.',
  'Works on your Claude account: your memory, skills and connectors are there from the first message. Morning brief; bigger jobs land as files in the Make tab. No extra cost on Pro, Max, Ultra, Team. Kuwait is on the supported list.')]
SAME = [('الأربعة: شغل فعلي مو بس جواب، وكل واحد يطلب موافقتك قبل الأشياء المهمة مثل إرسال إيميل أو دفع.',
         'All four do real work, not only answers, and each asks for your approval before sensitive actions such as sending an email or paying.'),
        ('سمّ الأداة بالحرف: قروك بوت مو Grok العادي، ودوت اسمه الرسمي dots، ودويت Claude Duet. الأسعار والمزايا تتغير، افتح الرابط الرسمي قبل ما تدفع.',
         'Names: Grok Bot is not regular Grok, dots is the official name, Duet is Claude Duet. Prices and features change; check the official link before you pay.')]

# ---------- Muse ----------
MUSE_TOP = [('أهم شي: ربط إنستغرام وتحليل حسابك وأفكار ريلات وكابشنات وخطة أسبوع.', 'Top use: connect Instagram, analyse your account, get reel ideas, captions and a weekly plan.'),
            ('الدليل الكامل بـ١٢ أمر وبرومبت البداية وخطة ٧ أيام بصفحته الخاصة، ما نكرره هنا.', 'The full guide with 12 commands, the starter prompt and a 7-day plan is on its own page, not repeated here.')]
# ---------- Grok Bot ----------
GROK_S = [('حمّل تطبيق Grok Bot من x.ai/bot (ماك وويندوز ولينكس)، أو من App Store وGoogle Play للجوال.', 'Download Grok Bot from x.ai/bot (macOS, Windows, Linux) or from the App Store / Google Play on mobile.'),
          ('اختر Sign in وكمل بالمتصفح. لازم اشتراك يشمله: Premium أو Super أو Ultra من X Subscription، أو SuperGrok مربوط.', 'Choose Sign in and finish in the browser. You need a plan that includes it: Premium, Super or Ultra on The X Subscription, or a linked SuperGrok.'),
          ('بعد مقدمة قصيرة يجهز لك أول بوت اسمه Grok Bot ويفتح محادثة معاه.', 'After a short intro it sets up your first Bot, named Grok Bot, and opens a chat with it.'),
          ('أعطه أول مهمة مثل ما تعطي زميل: شنو تبي، من وين، حدودك، ومتى يرجع لك.', 'Hand it a first task like a coworker: what you want, which sources, your limits, and when to check with you.'),
          ('إذا بغى يسوي شي يحتاج موافقتك يطلع كرت موافقة وينتظر.', 'When an action needs your OK it shows an approval card and waits.'),
          ('إذا طلعت النتيجة صح، قله «كررها بجدول» وتصير روتين.', 'When the result is right, ask it to repeat the task on a schedule and it becomes a routine.')]
GROK_P = [('من التوثيق الرسمي', [
  ('لخّص شنو تغير من أمس بإيميلي وتقويمي وسلاك ومستنداتي، ونبهني على اللي يحتاجني. اكتبه كمنشور للفريق ولا ترسله.', 'Sum up what changed since yesterday in my inbox, calendar, Slack, and docs, and flag what needs me. Draft it as a post for #team; don\'t send it.'),
  ('رتب إيميلاتي غير المقروءة: عاجل، يحتاج رد، للعلم فقط. اكتب ردود للعاجل ولا ترسل شي.', 'Sort my unread email into urgent, needs a reply, and FYI. Draft replies to the urgent ones and don\'t send anything.'),
  ('شوف هالمنافسين الثلاثة: شنو أطلقوا أو غيروا سعره هالأسبوع؟ أرسل لي قائمة قصيرة بروابط وشنو يعني لرسالتنا التسويقية.', 'Check these three competitors for anything they launched or repriced this week. Send me a short list with links and what it means for our messaging.')]),
 ('صيغناها لك (على نفس الأسلوب)', [
  ('كل صباح الساعة ٨ لخّص لي إيميلاتي الجديدة بثلاث نقاط وعاجل أول، ولا ترسل شي بدون موافقتي. كررها كل يوم.', 'Every morning at 8, summarise my new email in three points with urgent first, and send nothing without my approval. Repeat it daily.'),
  ('راقب ذكر اسمي ومشروعي بالأخبار وX وReddit، وأرسل لي ملخص قصير بأيام العمل لما يكون فيه شي يستاهل. لا تنشر بالنيابة عني.', 'Watch for mentions of my name and business on news sites, X and Reddit, and send a short weekday digest when something is worth it. Never post on my behalf.')])]
GROK_TOP = [('أهم شي: بوت له وظيفة ثابتة (مثل ترتيب الإيميل أو متابعة المنافسين) يشتغل بجدول ٢٤/٧ ويرجع لك بس لما يحتاج موافقتك.', 'Top use: a Bot with one steady job (inbox sorting, competitor watch) that runs on a schedule 24/7 and only comes back for your approval.'),
            ('فرقه: يشتغل بفريق بوتات، ويدخل Slack وTeams (خطط Team وEnterprise) ومكالمات الفيديو (Team وEnterprise وUltra).', 'What sets it apart: a team of Bots, and they join Slack, Teams (Team/Enterprise plans) and video calls (Team, Enterprise, Ultra).')]
# ---------- dots ----------
DOTS_S = [('افتح chatgpt.com/dots من متصفح الكمبيوتر، أو من تطبيق ChatGPT للمكتب، أو من تبويب Dot بتطبيق الجوال (مو من متصفح الجوال).', 'Open chatgpt.com/dots in a desktop browser, the ChatGPT desktop app, or the Dot tab in the mobile app (not mobile web).'),
          ('لازم ChatGPT Plus أو Pro أو Business Standard/Premium، وعمرك ١٨ فوق.', 'You need ChatGPT Plus, Pro or Business Standard/Premium, and be 18+.'),
          ('أتبع خطوات الإعداد وسمّ الـdot لو تبي (يصير handle مثل @اسمك-اسم).', 'Follow the setup prompts and name your dot if you like (its handle becomes @yourname-agentname).'),
          ('اربط تطبيقاتك من Customize ← Plugins وراجع الصلاحيات قبل الربط. تقدر تربط Slack وإيميلك الشخصي.', 'Connect apps in Customize → Plugins and review permissions first. You can connect Slack and your personal email.'),
          ('حدد متى يسألك: قل له بالمحادثة «اكتب الردود وانتظر موافقتي قبل الإرسال» (Custom Instructions).', 'Set when it must ask: tell it in chat «draft replies but wait for my approval before sending» (Custom Instructions).'),
          ('تابع شغله من Activity: اضغط على صورته بأعلى المحادثة وافتح أي مهمة تشوف وش سوى.', 'Follow its work in Activity: select its avatar at the top of the chat and open any task to see what it did.')]
DOTS_P = [('من أمثلة OpenAI الرسمية', [
  ('راقب فواتيري المتكررة ونبهني على أي زيادة غير متوقعة. إذا لقيت زيادة، شوف شنو تغير ودور لي على طريقة أدفع فيها أقل لنفس الخدمة.', 'Keep an eye on my recurring bills and flag any unexpected increases. When you spot one, look into what changed and find ways I could pay less for the same service.'),
  ('حضّر لي عرض تقديمي: اجمع البيانات وآراء العملاء، وشوف شنو تغير، وحدّث العرض كلما جت معلومة جديدة.', 'Prepare a presentation. Pull together data and customer feedback, investigate what changed, and update the deck as new information comes in.'),
  ('حوّل تفريغ المقابلة لملاحظات حلقة ومنشورات سوشال، وانقل تعديلاتي على كل المسودات.', 'Turn an interview transcript into show notes and social posts, then carry my edits across the drafts.')]),
 ('صيغناها لك', [
  ('راجع تقويمي لهالأسبوع وانبهني على أي تعارض، واقترح لي أوقات أفضل. لا تغيّر شي بدون موافقتي.', 'Review my calendar for this week, flag any conflicts and suggest better times. Do not change anything without my approval.'),
  ('تابع العملاء اللي وعدتهم برد: اكتب لي قائمة بمين ينتظرني، ومسودة متابعة لكل واحد، وأنا أراجعها وأرسل.', 'Track the customers I promised a reply: list who is waiting on me with a follow-up draft for each, and I will review and send.')])]
DOTS_TOP = [('أهم شي: مشروع طويل يكمله بين المحادثات (عرض، محتوى، متابعة عملاء) ويرجع لك بتحديثات، بذاكرة ChatGPT اللي تعرفك.', 'Top use: a longer project it carries between chats (a deck, content, customer follow-up), reporting back, with ChatGPT memory that already knows you.'),
            ('فرقه: داخل ChatGPT نفسه، يستخدم تسجيل دخول محفوظ بـ1Password أو مدير كلمات ChatGPT، والشراء بمحفظة ChatGPT Wallet بموافقتك (Plus وPro بأميركا بس). الرسائل النصية بيتا لعدد محدود من مستخدمي Pro بأميركا وكندا والمكسيك.', 'What sets it apart: it lives inside ChatGPT; it can use saved logins (1Password or ChatGPT Password Manager) and check out with ChatGPT Wallet with your approval (Plus/Pro in the US only); texting is beta for a limited number of Pro users in the US, Canada and Mexico.')]
# ---------- Duet ----------
DUET_S = [('تحتاج خطة Claude مدفوعة: Pro أو Max أو Ultra أو Team (مو المجانية). وإذا Team لازم المالك يشغله.', 'You need a paid Claude plan: Pro, Max, Ultra or Team (not Free). On Team an owner must turn it on.'),
          ('حمّل التطبيق من claude.com/product/claude-duet (آيفون أو أندرويد أو ماك) أو افتح claude.ai/duet.', 'Get the app from claude.com/product/claude-duet (iPhone, Android or Mac) or open claude.ai/duet.'),
          ('اربط إيميلك وتقويمك وتطبيقاتك. اللي ربطته بـClaude قبل ينتقل معاك.', 'Connect your email, calendar and apps. Anything you already connected to Claude carries over.'),
          ('كلمه مثل شخص: اكتب أو سجل رسالة صوتية. تقدر تفتح قنوات لمواضيع مختلفة وتشترك بنفس الذاكرة.', 'Message it like a person: type or record a voice message. You can open channels for different topics that share the same memory.'),
          ('لما يحتاج قرار يطلع كرت فيه توصيته: Allow once للموافقة مرة وحدة، أو حدد له قاعدة دائمة من Settings ← Rules.', 'When it needs a decision it shows a card with its recommendation: Allow once, or set a standing rule in Settings → Rules.'),
          ('شغله الكبير (ملف، عرض، داشبورد) تلقاه بتبويب Make.', 'Larger finished work (files, decks, dashboards) appears in the Make tab.')]
DUET_P = [('من أمثلة Anthropic الرسمية', [
  ('نظف إيميلي من أي شي ما يحتاج أقراه.', 'Clear out anything in my inbox that I don\'t need to read.'),
  ('شوف Stripe عن فواتير ما انسددت واكتب لي رسائل تذكير أراجعها وأوافق عليها.', 'Check Stripe for unpaid invoices and draft reminder emails for me to approve.'),
  ('جهز لي ملخص عن هالشركة قبل اجتماعي الساعة ٢.', 'Pull together a brief on this company before my 2 pm meeting.')]),
 ('صيغناها لك', [
  ('كل صباح أرسل لي بريف بأهم ٣ أولويات اليوم، وابدأ بمسودات الردود اللي تنتظرني. لا ترسل شي بدون موافقتي.', 'Every morning send me a brief with my top 3 priorities and start on the reply drafts waiting for me. Send nothing without my approval.'),
  ('اقرأ إيميلات عملائي وصنفها: استفسار، شكوى، فرصة بيع. جهز رد مقترح لكل نوع وأنا أراجعه.', 'Read my customers\' emails and sort them: question, complaint, sales opportunity. Draft a suggested reply for each type for my review.')])]
DUET_TOP = [('أهم شي: بريف الصباح ومتابعة تطبيقاتك كل كم ساعة، والشغل الكبير يطلع ملف جاهز تعدله.', 'Top use: the morning brief and checking your apps every few hours, with bigger jobs delivered as editable files.'),
            ('فرقه: يستعمل ذاكرتك وسكيلاتك وكونكترزك وبلوجنزك من Claude. ما يشوف ملفات جهازك إلا اللي تحطه له، وما يتصل أو يرسل رسائل نصية.', 'What sets it apart: it uses your Claude memory, skills, connectors and plugins. It can\'t see your computer\'s files unless you attach them, and it doesn\'t call or text people.')]

PICK = [('muse','شغلك إنستغرام وحساباتك بميتا؟ خذ ميوز Muse.','Your work is Instagram and Meta accounts? Take Muse.'),
 ('grok','تبي بوتات تشتغل عنك ٢٤ ساعة بروتين مجدول؟ خذ قروك بوت Grok Bot.','Want Bots working 24/7 on a schedule? Take Grok Bot.'),
 ('dots','مشترك ChatGPT Plus أو Pro؟ خذ دوت dots، موجود عندك.','On ChatGPT Plus or Pro? Take dots, you already have it.'),
 ('duet','مشترك Claude مدفوع وتبي بريف كل صباح وملفات جاهزة؟ خذ دويت Claude Duet.','On a paid Claude plan and want a morning brief and ready files? Take Claude Duet.')]
def prompts(groups):
    return ''.join(lab(t) + ''.join(short(a + '\n' + e) for a, e in rows) for t, rows in groups)
def tool(i, logo, name, top, steps_rows, groups, link_txt, link_url, price_ar, price_en):
    inner = ''.join(bi(a, e) for a, e in top) + bi(price_ar, price_en) + lab('الإعداد · Setup') + B.steps(steps_rows) + lab('مكتبة الأوامر · Prompt library') + prompts(groups) + go(link_url, link_txt)
    return sec(i, name, inner, logo)
body = (
 '<p class="lead" style="margin-top:22px">أربع أدوات AI «وكلاء» تشتغل عنك: ميوز، قروك بوت، دوت، دويت. هنا الفرق والأسعار والإعداد وأهم شي كل واحد، ومكتبة أوامر جاهزة بالنسخ.</p><p style="text-align:center;margin:6px 0 0">' + ''.join(lg(k, 52) for k in ('muse','grok','dots','duet')) + '</p>'
 + sec(0, 'أي وحدة تناسبك؟', ''.join(f'<div class="lab">{lg(k, 26)}</div>' + bi(a, e) for k, a, e in PICK))
 + sec(1, 'الفرق بينهم باختصار', ''.join(f'<div class="lab">{lg(k, 26)}{E_(a)} · {E_(b)}</div>' + bi(c, d) for k, a, b, c, d in CMP) + ''.join(bi(a, e) for a, e in SAME))
 + sec(2, 'ميوز Muse', ''.join(bi(a, e) for a, e in MUSE_TOP) + bi('السعر: مجاني للبداية وفيه خطط مدفوعة. أسعار الخليج ما أعلنتها ميتا للحين.', 'Price: free to start with paid plans; Meta has not announced Gulf prices yet.') + go('https://hmdalkhudhari.github.io/files/muse-instagram/', 'دليل ميوز الكامل: ١٢ أمر وبرومبتين ←') + go('https://muse.ai/', 'الموقع الرسمي muse.ai ←'), 'muse')
 + tool(3, 'grok', 'قروك بوت Grok Bot', GROK_TOP, GROK_S, GROK_P, 'صفحة Grok Bot الرسمية ←', 'https://x.ai/bot', 'السعر: Premium ٣٠$ شهرياً (فيه Grok Bot وكمبيوتره وروتينات)، Super ١٠٠$، Ultra ٢٠٠$. خطط Team فيها بوتات مشتركة واجتماعات.', 'Price: Premium $30/month (Grok Bot, its own computer, routines), Super $100, Ultra $200. Team plans add shared Bots and meetings.')
 + tool(4, 'dots', 'دوت dots (OpenAI)', DOTS_TOP, DOTS_S, DOTS_P, 'شرح OpenAI الرسمي للـdot ←', 'https://help.openai.com/en/articles/20001530-getting-started-with-your-dot', 'السعر: مضمّن مع ChatGPT Plus وPro وBusiness (Standard وPremium). حد يومي لشغل الـdot وممكن ينزل مستقبلاً.', 'Price: included with ChatGPT Plus, Pro and Business (Standard, Premium). There is a daily work limit that may go down later.')
 + tool(5, 'duet', 'دويت Claude Duet', DUET_TOP, DUET_S, DUET_P, 'شرح Claude Duet الرسمي ←', 'https://support.claude.com/en/articles/17631495-get-started-with-claude-duet', 'السعر: بدون سعر إضافي مع Pro وMax وUltra وTeam، ويحسب من حدود خطتك الأسبوعية. الشغل الكبير يستهلك أكثر.', 'Price: no extra cost on Pro, Max, Ultra, Team; it counts against your plan\'s weekly limits and bigger jobs use more.')
 + sec(6, 'قبل ما تبدأ', ''.join(bi(a, e) for a, e in [
     ('ابدأ بمهمة وحدة صغيرة (إيميل أو تقويم)، وخلي الموافقة شغالة على كل إرسال أو دفع.', 'Start with one small task (email or calendar) and keep approvals on for anything that sends or pays.'),
     ('هذي الأدوات تقرا إيميلات وصفحات ناس ثانية، فلا تعطيها صلاحية على شي مو لازم.', 'These tools read other people\'s emails and web pages, so don\'t give access to anything you don\'t need to.'),
     ('برومبتاتنا «صيغناها لك» مجرد بداية: عدّلها على شغلك.', 'The prompts marked «our own» are starters: adapt them to your work.')])))
sects = [('s0', 'أي وحدة تناسبك؟'), ('s1', '١. الفرق'), ('s2', '٢. ميوز'), ('s3', '٣. قروك بوت'), ('s4', '٤. دوت'), ('s5', '٥. دويت'), ('s6', '٦. قبل ما تبدأ')]
pg = B.page('أوامر وكلاء AI: ميوز وقروك بوت ودوت ودويت', 'ملف مجاني', 'أربع أدوات <em>تشتغل عنك</em>: الفرق والأوامر',
            'ميوز، قروك بوت، دوت، دويت: شنو كل واحد، كم سعره، شلون تبدأ، ومكتبة أوامر.', sects, body,
            'المصادر الرسمية: x.ai/bot وdocs.x.ai (Grok Bot)، help.openai.com وopenai.com (dots)، support.claude.com (Claude Duet)، about.fb.com وmuse.ai (Muse). تأكدنا منها ١٢ ديسمبر ٢٠٢٦، والأسعار والمزايا تتغير. © حمد الخضري @hmdalkhudhari',
            slug='ai-agents-prompts', cprompt=B.CPR('ai-agents-prompts'))
pg = pg.replace('href="../../../library/"', 'href="../library/"')
pg = re.sub(r'<a href="[^"]*\.pdf" download>PDF</a>', '', pg)
out = ROOT / 'ai-agents-prompts'; out.mkdir(exist_ok=True); (out / 'index.html').write_text(pg, encoding='utf8'); print('wrote', out / 'index.html')
