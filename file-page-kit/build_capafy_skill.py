#!/usr/bin/env python3
"""Builds /capafy-skill/ (reel «٣٠ ألف دولار ب٣٠ يوم»): skill-creator -> SKILL.md -> publish on Capafy.
Checked 2027-01-01: support.claude.com 12599426 / 12512180 / 11817273, capafy.ai/developer/doc 1.3 2.1 2.2 3.4 3.5,
capafy.ai/publisher-agreement (Schedules B and E), capafy.ai/earn."""
from _common import *
P1 = '''استخدم skill-creator. راجع محادثاتي السابقة معاك وطلّع الشغلات اللي أكررها وأعرف أسويها زين.
اعرض لي أقوى ٣ أفكار تنفع تصير Skill يدفع عليها ناس ما يعرفوني، ولكل فكرة: منو يشتريها، شنو المشكلة اللي تحلها، وليش أنا أعرف أسويها.
لا تبدأ البناء لين أختار وحدة.

Use skill-creator. Review my past chats and find the tasks I repeat and do well. Show me the 3 strongest ideas for a Skill strangers would pay for: who buys it, what problem it solves, and why I can do it. Wait for me to pick one before building.'''
P2 = '''اخترت رقم [١]. ابنِ الـSkill كامل: ملف SKILL.md واضح، وأمثلة، وأي ملفات يحتاجها.
القواعد:
- لا تحط أي أسماء أو أرقام أو بيانات خاصة فيني أو بعملائي، ولا أي مفاتيح أو كلمات سر.
- لا تنسخ شغل غيري.
- جربه على ٣ طلبات مختلفة كأنك مشتري، وصلح اللي ما ضبط.
بالنهاية عطني ملف ZIP واحد أنزله، ومعاه العنوان ووصف قصير ووصف طويل وTags بالإنجليزي.

I pick number [1]. Build the full Skill: a clear SKILL.md, examples and any files it needs. No personal or client data, no keys or passwords, nothing copied from others. Test it on 3 different requests as a buyer would and fix what fails. Then give me one ZIP to download, plus a title, short description, long description and tags in English.'''
P3 = '''اكتب لي ٥ أفكار فيديوات قصيرة أسوق فيها هذا الـAgent: [اسم الـAgent والرابط].
كل فيديو يبدأ بمشكلة يعيشها المشتري، بعدها أوريه النتيجة على الشاشة، وآخر شي الرابط. لا تحط أي وعود بأرباح ولا أرقام ما عندي دليل عليها.

Write 5 short video ideas to market this Agent: [name and link]. Each one opens with a problem the buyer has, shows the result on screen, then gives the link. No income promises and no numbers I can't prove.'''
b = sec(1, 'قبل ما تبدأ · Before you start', B.steps([
    ('هذا شغل مو زر فلوس: المبيعات تعتمد على فكرتك وتسويقك، وممكن ما تبيع شي', 'This is work, not a money button. Sales depend on your idea and marketing, and you may sell nothing'),
    ('رقم الفيديو من لوحة المبيعات بموقع Capafy: السعر × عدد المبيعات من بداية البيع، قبل الخصومات. مو صافي ربح ولا ضمان', 'The figure in the video comes from the Capafy leaderboard: price × all-time sales, before fees. It is not profit or a guarantee'),
    ('الـSkills تشتغل على كل باقات Claude حتى المجانية. بس مراجعة محادثاتك السابقة تحتاج اشتراك مدفوع', 'Skills work on every Claude plan, including Free. Searching your past chats needs a paid plan'),
  ]))
b += sec(2, 'جهّز Claude · Set up Claude', B.steps([
    ('افتح Claude ← Settings ← Capabilities وشغّل Code execution and file creation', 'Open Claude → Settings → Capabilities and turn on Code execution and file creation'),
    ('شغّل البحث بالمحادثات السابقة: Search and reference chats', 'Turn on Search and reference chats'),
    ('افتح محادثة جديدة، اكتب / واختر skill-creator. ما طلع لك؟ الصق الأمر اللي تحت وClaude يستخدمه بروحه', 'Open a new chat, type / and pick skill-creator. Not there? Paste the prompt below and Claude loads it by itself'),
  ]) + go('https://support.claude.com/en/articles/12599426-how-to-create-a-skill-with-claude-through-conversation', 'شرح Claude الرسمي ←'))
b += sec(3, 'حوّل خبرتك إلى Skill · Turn your know-how into a Skill', B.steps([
    ('الصق الأمر الأول، واختر فكرة وحدة من الثلاث', 'Paste the first prompt and pick one of the three ideas'),
  ]) + B.pbox(P1) + B.steps([
    ('الصق الأمر الثاني، وغيّر اللي بين القوسين [ ]', 'Paste the second prompt and change what is inside [ ]'),
  ]) + B.pbox(P2) + B.steps([
    ('نزّل ملف الـZIP، واقراه بنفسك قبل ما ترفعه: لا يكون فيه شي خاص', 'Download the ZIP and read it yourself before uploading, in case anything private is in it'),
  ]))
b += sec(4, 'ارفعه على Capafy · Publish it on Capafy', B.steps([
    ('افتح صفحة النشر، سو حساب، واختر Publish on Web', 'Open the publish page, create an account and choose Publish on Web'),
    ('عبّ العنوان والوصف والـTags اللي كتبها لك Claude', 'Fill in the title, description and tags Claude wrote for you'),
    ('اختر Run on Capafy: المشتري يستخدمه بدون ما ياخذ ملفك. خيار Download يعطيه الملف نفسه', 'Choose Run on Capafy: buyers use it without getting your files. Download hands the files over'),
    ('حدد السعر: اشتراك أو بالساعة', 'Set the price: subscription or hourly'),
    ('ارفع ملف الـZIP واضغط Submit for Review', 'Upload the ZIP and click Submit for Review'),
    ('أول مرة بس: توثيق هويتك برسوم 0.99 دولار ما ترجع، وبعدها يراجعون الـAgent', 'First time only: verify your ID with a non-refundable US$0.99 fee, then they review your Agent'),
  ]) + go('https://capafy.ai/developer/myAgent?openPublish=1', 'صفحة النشر في Capafy ←') + go('https://capafy.ai/developer/doc/2.2', 'دليل النشر الرسمي ←'))
b += sec(5, 'الفلوس شلون توصلك · How you get paid', B.steps([
    ('Capafy ياخذ ٢٠٪، وبالاشتراكات ينخصم قبلها مبلغ تشغيل السيرفر', 'Capafy takes 20%. On subscriptions a server fee comes off first'),
    ('التحويل شهري، وأقل مبلغ ١٠٠ دولار. الأقل ينتقل للشهر اللي بعده', 'Payouts are monthly with a US$100 minimum. Smaller balances roll over'),
    ('التحويل عن طريق Wise أو حوالة دولار لحسابك', 'Payment is by Wise or an international USD wire'),
    ('الكويت والسعودية والإمارات وقطر والبحرين وعمان ومصر ضمن الدول المسموح لها تنشر. دولتك مو هني؟ شوف القائمة بالاتفاقية', 'Kuwait, Saudi Arabia, UAE, Qatar, Bahrain, Oman and Egypt are on the supported list. Elsewhere? Check the list in the agreement'),
  ]) + go('https://capafy.ai/publisher-agreement', 'اتفاقية الناشر والدول ←'))
b += sec(6, 'سوّق له · Market it', B.steps([
    ('سو فيديوات قصيرة تبين شنو يسوي على الشاشة', 'Make short videos that show what it does on screen'),
    ('اقرا تقييمات المشترين، وعدّل الـSkill وارفع نسخة يديدة', 'Read buyer reviews, improve the Skill and publish a new version'),
  ]) + B.pbox(P3))
sects = [('s1','قبل ما تبدأ'),('s2','جهّز Claude'),('s3','ابنِ الـSkill'),('s4','ارفعه على Capafy'),('s5','الفلوس شلون توصلك'),('s6','سوّق له')]
write('capafy-skill', 'سو Skill بـClaude وبيعه', 'ملف مجاني', 'سو Skill بـClaude <em>وبيعه على Capafy</em>', 'كل خطوات الفيديو بالأوامر الجاهزة. انسخ والصق، عربي وإنجليزي.', sects, b,
      'الخطوات والرسوم من صفحات Claude وCapafy الرسمية، آخر فحص ١ يناير ٢٠٢٧. الملف للتعليم ومو وعد بأي دخل. © حمد الخضري @hmdalkhudhari')
