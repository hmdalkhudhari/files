#!/usr/bin/env python3
"""Builds /mailerfind/ (reel «ربع الماركتنق شوفوا هالموقع»). Source: mailerfind.com home + instagram tool page (opened 2026-12-22):
Instagram sources followers/following/comments/hashtags/location/keyword, 500 free credits, no card."""
from _common import *
REG = 'https://app.mailerfind.com/register?plan=free'; IG = 'https://www.mailerfind.com/instagram-scraper/'; HELP = 'https://help.mailerfind.com/'
b = '<p class="lead" style="margin-top:22px">موقع يطلع لك عملاء محتملين من متابعين أي حساب انستقرام: تختار حساب منافس أو حساب بمجالك، ويطلع لك الناس المهتمين مع بيانات التواصل. · Build a prospect list from any Instagram account\'s audience.</p>'
b += sec(1, 'سجّل ببلاش · Sign up free',
  B.steps([('افتح رابط التسجيل', 'Open the signup link'),
           ('الخطة المجانية فيها ٥٠٠ رصيد للتجربة وبدون بطاقة', 'The free plan gives 500 credits to try, no card needed')])
  + go(REG, 'سجّل مجاناً ←'))
b += sec(2, 'اختر الحساب · Pick the account',
  B.steps([('اختر مصدر انستقرام: المتابعين (Followers) أو المتابَعين أو الكومنتات أو الهاشتاقات أو الموقع', 'Choose the Instagram source: followers, following, comments, hashtags or location'),
           ('حط حساب منافس أو حساب بنفس مجالك', 'Enter a competitor or an account in your niche'),
           ('شغّل البحث وانتظر القائمة', 'Run the search and wait for the list'),
           ('كل جهة تجي مع بيانات مثل الإيميل والتلفون والموقع والمجال والمدينة واللغة', 'Each contact comes with fields such as email, phone, website, industry, location and language')])
  + go(IG, 'صفحة أداة انستقرام ←'))
b += sec(3, 'استخدم القائمة · Use the list',
  B.steps([('راجع القائمة واختر الأنسب لعرضك', 'Review the list and pick the best fit for your offer'),
           ('ابدأ بحملة إيميلات صغيرة برسالة محترمة وواضحة', 'Start with a small email campaign and a clear, respectful message')])
  + '<p class="hint">راجع شروط انستقرام وقوانين الخصوصية بدولة الجهة قبل التواصل. · Check Instagram\'s terms and local privacy rules before contacting anyone.</p>'
  + go(HELP, 'مركز المساعدة ←'))
b += '<section id="s4"><h2>المصادر · Sources</h2><div class="card">' + go('https://www.mailerfind.com/', 'mailerfind.com ←') + go(IG, 'Instagram tool page ←') + '</div></section>'
sects = [('s1','١. التسجيل'),('s2','٢. الحساب'),('s3','٣. القائمة'),('s4','المصادر')]
write('mailerfind', 'Mailerfind: عملاء من متابعين أي حساب', 'ملف حصري للمجتمع', 'عملاء من <em>متابعين</em> أي حساب', 'تختار حساب انستقرام ويطلع لك الناس المهتمين مع بيانات التواصل. عربي وإنجليزي.', sects, b,
      'من موقع Mailerfind الرسمي، آخر فحص ٢٢ ديسمبر ٢٠٢٦. الأداة طرف ثالث وشروطها عليهم. © حمد الخضري @hmdalkhudhari')
