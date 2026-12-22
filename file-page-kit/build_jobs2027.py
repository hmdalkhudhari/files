#!/usr/bin/env python3
"""Builds /jobs-2027/ (reel «وظايف بتختفي في 2027»): Anthropic study «Labor market impacts of AI» (5 Mar 2026).
Sources: anthropic.com/research/labor-market-impacts (opened 2026-12-22), full paper + appendix PDFs linked from it."""
from _common import *
RES = 'https://www.anthropic.com/research/labor-market-impacts'
PDF = 'https://assets.claude.com/2b5bbaf2c1eb81dbf6e6fb813c1a24e35a64d376.pdf'
APP = 'https://assets.claude.com/e5f77fc0e77c0185110b5e4b909602791ae76eae.pdf'
b = '<p class="lead" style="margin-top:22px">الدراسة والتقرير اللي ذكرتهم بالفيديو: دراسة Anthropic عن تأثير الـAI على سوق العمل. · The Anthropic study on AI and the labour market.</p>'
b += sec(1, 'الدراسة والتقرير · The study',
  B.steps([('افتح صفحة الدراسة الرسمية عند Anthropic (نُشرت ٥ مارس ٢٠٢٦)', 'Open the official Anthropic study page (published 5 March 2026)'),
           ('التقرير الكامل (PDF) والملحق من الأزرار تحت', 'Full paper (PDF) and appendix from the buttons below')])
  + go(RES, 'صفحة الدراسة ←') + go(PDF, 'التقرير الكامل PDF ←') + go(APP, 'الملحق PDF ←'))
b += sec(2, 'شنو تقول الدراسة · What it says',
  B.steps([('تقيس «التعرض المرصود»: يجمع بين اللي الـAI يقدر يسويه نظرياً وبين استخدام Claude الفعلي', 'It measures "observed exposure": theoretical AI capability combined with real Claude usage'),
           ('الأعلى تعرضاً: مبرمجي الكمبيوتر (٧٥٪)، خدمة العملاء، وإدخال البيانات (٦٧٪)', 'Most exposed: computer programmers (75%), customer service reps and data entry keyers (67%)'),
           ('حوالي ٣٠٪ من العمال ما عليهم تغطية أبداً، مثل الطباخين وميكانيكيي الدراجات والمنقذين والبارتندرز', 'About 30% of workers have zero coverage, e.g. cooks, motorcycle mechanics, lifeguards, bartenders'),
           ('ما فيه ارتفاع بطالة منتظم للأكثر تعرضاً من ٢٠٢٢، لكن فيه إشارات على بطء توظيف عمر ٢٢-٢٥', 'No systematic rise in unemployment among the most exposed since 2022, but suggestive slower hiring of ages 22-25')])
  + '<p class="hint">الدراسة تقيس التعرض الحالي ولا تحدد سنة معينة، فلا تفهم منها إن وظيفة بتختفي بتاريخ. · The study measures current exposure and does not name a year.</p>')
b += sec(3, 'اعرف وضع وظيفتك · Check your own job',
  B.steps([('افتح Claude وارفق التقرير (PDF) أو الصق رابط الدراسة', 'Open Claude and attach the PDF or paste the study link'),
           ('الصق الأمر تحت وبدّل وظيفتك', 'Paste the prompt below and replace your job')])
  + B.pbox('اقرأ هالدراسة ولخصها بالعربي البسيط. وبعدين قول لي وين وظيفتي [اكتب وظيفتك] من التعرض حسب الدراسة، وشنو المهارات اللي أطورها.\nRead this study and summarise it in simple Arabic. Then tell me where my job [write your job] stands on exposure per the study and which skills to build.\n' + RES))
b += '<section id="s4"><h2>المصادر · Sources</h2><div class="card">' + go(RES, 'Anthropic: Labor market impacts of AI ←') + '</div></section>'
sects = [('s1','١. الدراسة'),('s2','٢. شنو تقول'),('s3','٣. وظيفتك'),('s4','المصادر')]
write('jobs-2027', 'وظايف بتختفي: دراسة Anthropic', 'ملف حصري للمجتمع', 'وظايف <em>بتختفي؟</em> الدراسة كاملة', 'دراسة Anthropic عن الوظايف الأكثر تأثراً بالـAI، والتقرير الكامل. عربي وإنجليزي.', sects, b,
      'من صفحة Anthropic الرسمية «Labor market impacts of AI: A new measure and early evidence» (مارس ٢٠٢٦)، آخر فحص ٢٢ ديسمبر ٢٠٢٦. © حمد الخضري @hmdalkhudhari')
