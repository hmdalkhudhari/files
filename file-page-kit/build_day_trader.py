#!/usr/bin/env python3
"""Builds /day-trader/ (reels «كلود حطم التداول» + «لا تخاطر بدولار»): Jakeschincariol/day-trader-skill.
Commands copied from the repo README, opened 2027-01-01. Broker link is the one already used in /claude-trading/."""
from _common import *
R = 'https://github.com/Jakeschincariol/day-trader-skill'
P = '''أبي أجرب على سهم [TSLA] بدون أي فلوس حقيقية.
١. شغّل trader-scanner وشوف إذا فيه فرصة واضحة على السهم.
٢. شغّل trader-exit وحدد وقف الخسارة والهدف قبل الدخول.
٣. شغّل trader-timemachine وعد الصفقة ١٠,٠٠٠ مرة.
اشرح لي بكلام بسيط: كم مرة وصلت الهدف أول، كم مرة ضربت الوقف، وكم مرة ما وصلت ولا واحد.
لا تنفذ أي صفقة ولا تربط أي بروكر.

Test [TSLA] with no real money. Run trader-scanner for a clear setup, trader-exit to set the stop and target, then trader-timemachine to replay it 10,000 times. Explain in simple words how often it hit the target first, the stop first, or neither. Do not place any order or connect a broker.'''
b = sec(1, 'اقرا هذا أول · Read this first', B.steps([
    ('أغلب اللي يتداولون يومياً يخسرون فلوس. لا تحط مبلغ ما تقدر تخسره', 'Most people who day trade lose money. Never use money you cannot afford to lose'),
    ('النتيجة محاكاة على حركة السهم بآخر ٦٠ يوم. مو توقع ولا ضمان ربح', 'The result is a simulation on the last 60 days of prices. It is not a prediction or a guarantee'),
    ('ابدأ بحساب تجريبي، ولا تربطه بفلوس حقيقية على طول', 'Start with a paper account. Do not connect real money right away'),
    ('الملف شرح أداة، مو نصيحة مالية', 'This explains a tool. It is not financial advice'),
  ]))
b += sec(2, 'ثبّت الأداة · Install it', B.steps([
    ('اسمها Day Trader skill: ١١ مهارة، مجانية ومفتوحة المصدر (MIT)، بدون تسجيل ولا API key', 'The Day Trader skill: 11 skills, free and open source (MIT), no sign-up and no API key'),
    ('تحتاج Claude Code (باشتراك Claude مدفوع أو رصيد API) وPython 3.8 أو أحدث على جهازك', 'You need Claude Code (paid Claude plan or API credit) and Python 3.8 or newer'),
    ('أسهل طريقة: الصق هذا داخل Claude', 'Easiest way: paste this into Claude'),
  ]) + B.pbox(R + '\n\ninstall skill') + '<p class="hint">أو ثبتها كـPlugin داخل Claude Code، أمر واحد كل مرة · Or install it as a plugin in Claude Code, one command at a time:</p>'
  + B.pbox('/plugin marketplace add Jakeschincariol/day-trader-skill') + B.pbox('/plugin install day-trader-skill@day-trader-skill')
  + '<p class="hint">إذا ثبتها كـPlugin، أسماء الأوامر تصير مثل ‎/day-trader-skill:trader-scanner · As a plugin, commands look like /day-trader-skill:trader-scanner</p>'
  + go(R, 'الصفحة الرسمية على GitHub ←') + go('https://www.python.org/downloads/', 'تنزيل Python ←'))
b += sec(3, 'أول تجربة بدون فلوس · First test, no money', B.steps([
    ('الصق الأمر، وغيّر رمز السهم اللي بين القوسين', 'Paste the prompt and change the stock symbol inside [ ]'),
    ('اقرا النسب الثلاث: الهدف أول، الوقف أول، ولا واحد', 'Read the three odds: target first, stop first, neither'),
    ('النسب قريبة من بعض؟ يعني الصفقة مثل رمية عملة', 'Close odds mean the trade is about a coin flip'),
  ]) + B.pbox(P))
b += sec(4, 'المهارات الـ١١ · The 11 skills', B.steps([
    ('‎/trader-scanner يمسح آلاف الشارتات ويدور الفرص', 'Scans thousands of charts for setups'),
    ('‎/trader-news يتابع أخبار أسهمك', 'Tracks news on the stocks you watch'),
    ('‎/trader-entry يراقب السهم ويقول لك متى تحقق شرط الدخول', 'Watches a setup and says when it triggers'),
    ('‎/trader-exit يحدد وقف الخسارة والهدف قبل الدخول', 'Sets your stop and target before you enter'),
    ('‎/trader-timemachine يعيد الصفقة ١٠,٠٠٠ مرة', 'Replays the trade 10,000 times'),
    ('‎/trader-risk يوقف أي صفقة تتعدى حدودك', 'Blocks any trade over your limits'),
    ('‎/trader-budget يحسب حجم الصفقة حسب ميزانيتك', 'Sizes the trade to your budget'),
    ('‎/trader-broker يجهز الطلب، تجريبي تلقائياً، وما ينفذ بدون موافقتك', 'Prepares the order. Paper by default, never without your yes'),
    ('‎/trader-alerts ينبهك على السعر والوقف', 'Alerts you on a price or a stop'),
    ('‎/trader-analyst يلخص تقارير أرباح الشركات', 'Sums up earnings reports'),
    ('‎/trader-pelosi يقرا إفصاحات تداول أعضاء الكونغرس', 'Reads trade disclosures from Congress'),
  ]) + '<p class="hint">الأداة للأسهم الأمريكية، وبياناتها مجانية من Yahoo Finance وممكن تتأخر. · It covers US stocks with free Yahoo Finance data, which can lag.</p>')
b += sec(5, 'قبل أي فلوس حقيقية · Before real money', B.steps([
    ('خل الحساب التجريبي هو الأساس لين تفهم النتايج', 'Stay on the paper account until you understand the results'),
    ('بإعدادات Claude خل أداة البروكر على Needs approval، أبداً مو Always allow', 'Keep the broker tool on Needs approval in Claude, never Always allow'),
    ('لا تعطي أحد كلمة سر حسابك، ولا تحول فلوس لشخص يوعدك بربح', 'Never share your password or send money to anyone who promises profit'),
  ]))
b += sec(6, 'البروكر اللي بالفيديو · The broker in the video', B.steps([
    ('البروكر اللي يتعامل معاه حمد: EM Markets', 'The broker Hamad uses: EM Markets'),
    ('هذا رابط إحالة. التسجيل اختياري، والأداة ما تحتاجه', 'This is a referral link. Signing up is optional and the tool does not need it'),
    ('تأكد بنفسك من ترخيص أي بروكر قبل ما تودع، وجرب السحب بمبلغ صغير', 'Check any broker\'s licence yourself before depositing, and test a small withdrawal'),
  ]) + go('https://my.em-markets.com/register/forex/live?parentRef=14672&agRef=10199', 'صفحة التسجيل في EM Markets ←'))
sects = [('s1','اقرا هذا أول'),('s2','ثبّت الأداة'),('s3','أول تجربة بدون فلوس'),('s4','المهارات الـ١١'),('s5','قبل أي فلوس حقيقية'),('s6','البروكر')]
write('day-trader', 'جرّب الصفقة ١٠,٠٠٠ مرة بـClaude', 'ملف مجاني', 'لا تخاطر بدولار <em>قبل لا تجربها</em>', '١١ مهارة مجانية داخل Claude تعيد صفقتك ١٠,٠٠٠ مرة وتوريك الاحتمالات.', sects, b,
      'الأوامر من صفحة المشروع الرسمية على GitHub، آخر فحص ١ يناير ٢٠٢٧. المشروع للمطور Jake Schincariol. مو نصيحة مالية. © حمد الخضري @hmdalkhudhari')
