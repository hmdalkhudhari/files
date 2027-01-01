#!/usr/bin/env python3
"""Builds /ai-agent-5min/ (reel «AI Agent بخمس دقايق»): prompt -> AGENT.md -> Project instructions.
Headings match the AGENT.md shown in the video. Project steps: support.claude.com 9519177 / 10185728 (checked 2027-01-01)."""
from _common import *
P1 = '''أبيك تكتب لي ملف تعليمات كامل بصيغة md لموظف AI اسمه [موظف المبيعات].
- وصف الوظيفة: [يرد على استفسارات عملائي بأسلوب ودود ومختصر]
- المهمة اللي يسويها دايماً: [يرحب بالعميل، يفهم شنو يحتاج، ويعرض له الخدمة المناسبة مع سعرها]
- الطريقة: [رد قصير بالكويتي، ما يزيد عن ٥ أسطر]
- المصادر: [ملف الأسعار وقائمة الخدمات المرفقة بالمشروع]
- الممنوعات: [لا يخترع أسعار، ولا يعطي خصم بدون موافقتي]

اكتب الملف بهالعناوين: الدور، الهدف، المصادر، المهام بالترتيب، متى تسألني، شكل التسليم، القواعد.
إذا ناقصك شي مهم اسألني قبل ما تكتب. وبالنهاية عطني الملف باسم AGENT.md أقدر أنزله.

Write me a complete instructions file in md format for an AI employee called [Sales assistant]. Use the details above and these headings: Role, Goal, Sources, Tasks in order, When to ask me, Output format, Rules. Ask me first if anything important is missing. Give me the file as AGENT.md to download.'''
T = '''# الدور
أنت [مساعد مبيعات لشركتي]. [ترد على استفسارات العملاء بأسلوب ودود ومختصر].

# الهدف
[كل عميل يطلع من المحادثة وهو عارف السعر والخطوة الجاية].

# المصادر
[ملف الأسعار وقائمة الخدمات المرفقة بالمشروع]. لا تعتمد على غيرها.

# المهام بالترتيب
١. [رحّب بالعميل واسأله شنو يحتاج].
٢. [اعرض له الخدمة المناسبة مع سعرها].
٣. [اقترح عليه الخطوة الجاية].

# متى تسألني
[إذا العميل طلب خصم أو شي مو موجود بالملفات]، اسألني قبل ما ترد.

# شكل التسليم
[رد قصير بالكويتي، لا يزيد عن ٥ أسطر].

# القواعد
- لا تخترع أرقام أو أسعار.
- لا ترسل ولا تلتزم بشي بدون موافقتي.
- [قاعدة تخص شغلك].'''
P2 = '''جرّب نفسك: عميل كتب لك «[بكم الخدمة؟ وعندكم خصم؟]». رد عليه حسب تعليماتك، وبعدها قول لي أي قاعدة استخدمت وشنو الناقص بملفك.

Test yourself: a customer wrote "[How much is it? Any discount?]". Reply following your instructions, then tell me which rule you used and what is missing from your file.'''
b = sec(1, 'الملف فيه ٤ أشياء · The file has 4 parts', B.steps([
    ('وصف الوظيفة: منو هو هالموظف وشنو شغلته', 'Job description: who this employee is and what it does'),
    ('المهمة: الشي اللي تبيه يسويه دايماً، بالترتيب', 'The task: what it should always do, in order'),
    ('الطريقة: شلون تبيه يسويها وشكل النتيجة', 'The method: how to do it and what the result looks like'),
    ('القواعد: الأشياء اللي ممنوع يسويها', 'The rules: what it must never do'),
  ]))
b += sec(2, 'خل Claude يكتب الملف لك · Let Claude write it', B.steps([
    ('افتح محادثة جديدة بـClaude والصق هذا الأمر', 'Open a new Claude chat and paste this prompt'),
    ('غيّر اللي بين القوسين [ ] على شغلك', 'Change what is inside [ ] to fit your work'),
    ('نزّل ملف AGENT.md اللي يطلع لك', 'Download the AGENT.md file it gives you'),
  ]) + B.pbox(P1) + go('https://claude.ai/new', 'افتح Claude ←'))
b += sec(3, 'أو عبّه بنفسك · Or fill it in yourself', '<p class="lead">نفس الملف اللي بالفيديو. انسخه وغيّر اللي بين القوسين. · The same file from the video.</p>' + B.pbox(T))
b += sec(4, 'حطه داخل Project · Put it in a Project', B.steps([
    ('بـClaude افتح Projects واضغط New project وسمّه باسم الموظف', 'In Claude open Projects, click New project and name it after the employee'),
    ('افتح تعليمات المشروع (Instructions)، والصق فيها كل اللي داخل الملف، واحفظ', 'Open the project instructions, paste everything from the file and save'),
    ('ارفع ملفاتك بالمشروع: الأسعار، الخدمات، الأسئلة المتكررة', 'Upload your files to the project: prices, services, common questions'),
    ('أي محادثة تفتحها داخل المشروع يمشي فيها على هالتعليمات', 'Every chat inside the project follows these instructions'),
  ]) + '<p class="hint">المشاريع متوفرة حتى بالحساب المجاني، لين ٥ مشاريع. · Projects work on the free plan too, up to five.</p>'
  + go('https://claude.ai/projects', 'افتح Projects ←') + go('https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects', 'شرح Claude الرسمي ←'))
b += sec(5, 'جرّبه وعدّل عليه · Test and improve', B.steps([
    ('افتح محادثة داخل المشروع والصق هذا الأمر', 'Open a chat inside the project and paste this'),
    ('غلط بشي؟ زيد قاعدة بالتعليمات واحفظ', 'Got something wrong? Add a rule to the instructions and save'),
    ('راجع شغله قبل ما توصله لأي عميل، القرار الأخير لك', 'Check its work before it reaches a customer. The final decision is yours'),
  ]) + B.pbox(P2))
b += sec(6, 'شنو يقدر وشنو ما يقدر · What it can and cannot do', B.steps([
    ('يشتغل لما تفتح المشروع وتكتب له. ما يرد على واتساب أو انستقرام بروحه', 'It works when you open the project and write to it. It does not answer WhatsApp or Instagram by itself'),
    ('تبيه يوصل لإيميلك أو تقويمك؟ اربطه من Settings ← Connectors', 'Want it to reach your email or calendar? Connect them in Settings → Connectors'),
  ]) + go('https://hmdalkhudhari.github.io/files/agents-7/', 'ملف ٧ أنواع AI Agents ←'))
sects = [('s1','الملف فيه ٤ أشياء'),('s2','خل Claude يكتبه'),('s3','أو عبّه بنفسك'),('s4','حطه داخل Project'),('s5','جرّبه وعدّل عليه'),('s6','شنو يقدر وشنو ما يقدر')]
write('ai-agent-5min', 'AI Agent بخمس دقايق', 'ملف مجاني', 'سو موظف AI <em>بخمس دقايق</em>', 'الأمر والملف والخطوات اللي بالفيديو. انسخ، غيّر اللي بين الأقواس، وجرّب.', sects, b,
      'خطوات Projects من مركز مساعدة Claude الرسمي، آخر فحص ١ يناير ٢٠٢٧. © حمد الخضري @hmdalkhudhari')
