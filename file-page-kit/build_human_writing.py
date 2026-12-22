#!/usr/bin/env python3
"""Builds /claude-human-writing/ (reel «اكتب مثل الإنسان»: Wikipedia Signs of AI writing -> Claude skill «Human Writing»).
Source: en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing (opened 2026-12-22). Steps as said in the video."""
from _common import *
WIKI = 'https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing'
b = '<p class="lead" style="margin-top:22px">بدل ما تقول لـClaude «اكتب مثل الإنسان»، خله يتعلم علامات كتابة الـAI من ويكيبيديا ويسوي منها سكيل يشتغل كل ما تكتب أو تعدل. · Let Claude learn the signs of AI writing from Wikipedia and turn them into a skill.</p>'
b += sec(1, 'اجمع العلامات · Collect the signs',
  B.steps([('افتح Claude (محادثة جديدة)', 'Open a new Claude chat'),
           ('الصق الأمر تحت', 'Paste the prompt below'),
           ('بيطلع لك علامات مثل: كلمات كبيرة وفاضية، تبديل بعض الكلمات، عناوين بإيموجي، والشرطة الطويلة', 'You get signs such as inflated wording, swapped vocabulary, emoji headings and long dashes')])
  + B.pbox('روح على ويكيبيديا وافتح صفحة Signs of AI writing، واكتب لي كل علامة فيها مع مثال لكل وحدة.\nGo to Wikipedia, open the page "Signs of AI writing", and list every sign with an example for each.')
  + go(WIKI, 'صفحة ويكيبيديا الأصلية ←'))
b += sec(2, 'سوّ منها سكيل · Turn them into a skill',
  B.steps([('بنفس المحادثة اكتب /skill-creator', 'In the same chat type /skill-creator'),
           ('الصق الأمر تحت', 'Paste the prompt below'),
           ('Claude يسوي السكيل وتحفظه', 'Claude builds the skill and you save it')])
  + B.pbox('سوّ لي سكيل اسمها Human Writing من كل العلامات اللي طلعتها، وخلها تشتغل كل ما أكتب أو أعدل أي شي.\nCreate a skill called Human Writing from all the signs you listed, and make it run whenever I write or edit anything.')
  + '<p class="hint">إذا ما ظهر لك الأمر /skill-creator حدّث التطبيق وجرب من جديد. · If the command does not appear, update the app and try again.</p>')
b += sec(3, 'استخدمها · Use it',
  B.steps([('من الحين أي نص تكتبه أو تعدله يمر على السكيل', 'From now on anything you write or edit goes through the skill'),
           ('جرب: الصق نص من ChatGPT واكتب «عدله»', 'Try it: paste a ChatGPT text and say "edit it"')])
  + B.pbox('عدّل هالنص بسكيل Human Writing وخله يطلع كأني كاتبه بيدي:\nEdit this text with the Human Writing skill so it reads like I wrote it by hand:'))
b += '<section id="s4"><h2>المصادر · Sources</h2><div class="card">' + go(WIKI, 'Wikipedia: Signs of AI writing ←') + '</div></section>'
sects = [('s1','١. العلامات'),('s2','٢. السكيل'),('s3','٣. استخدمها'),('s4','المصادر')]
write('claude-human-writing', 'Claude يكتب مثل الإنسان', 'ملف حصري للمجتمع', 'خل Claude يكتب <em>مثل الإنسان</em>', 'علامات كتابة الـAI من ويكيبيديا وسكيل يطبقها. الخطوات عربي وإنجليزي.', sects, b,
      'الخطوات من فيديو حمد، والعلامات من صفحة ويكيبيديا «Signs of AI writing»، آخر فحص ٢٢ ديسمبر ٢٠٢٦. © حمد الخضري @hmdalkhudhari')
