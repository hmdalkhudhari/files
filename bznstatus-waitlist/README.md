قائمة انتظار الدورة المسجلة (bznstatus.com). الملفات = نسخة معدلة من نفس المسارات بمجلد الموقع `bznstatus-site`؛ تنسخ فوق الأصل ثم نشر Netlify (طريقة bznstatus-netlify-deploy-method).
- courses/config.js: لما COURSE_OPEN=false أزرار الشراء تفتح فورم (اسم + واتساب + إيميل اختياري) ويحفظ بـ/api/sub بـpage=waitlist-course.
- netlify/functions/sub.mjs: يحفظ حقل name.
- admin/index.html: كرت «قائمة انتظار الدورة المسجلة» بلوحة /admin مع نسخ الأرقام والإيميلات، ويطلعها من كرت مشتركي الملفات.

- links/index.html + links/hamad-links.webp: صفحة روابط البايو الجديدة (bznstatus.com/links) بشكل Apple، كحلي غامج، قسم «احجز» (دورة Claude → قائمة الانتظار، جلسة ١:١) وباقي الروابط. حمد وافق ١٩ ديسمبر «ادمجها و انشرها»: تنزل بنفس نشرة تعديل صفحة الدورة. خذ نسخة احتياطية من links/index.html القديم قبل النسخ.
- links/index.html يرسل ضغطات الروابط لـ /api/hit بـ POST JSON {page:"links", target, t}. قبل النشر شيك netlify/functions/hit.mjs: إذا يبي شكل ثاني عدّل دالة hit بالصفحة بس، ولا تغير الفنكشن. والضغطات تطلع بلوحة /admin إذا stats يقراها.
- صورة hamad-links.webp: خلفيتها تغيرت لكحلي يمشي مع الصفحة.

## خيار فتح بيع الدورة المسجلة (مجلد _sale-open) — فقط إذا حمد قال بكلامه «افتح البيع»
- لا تنسخ مجلد _sale-open نفسه للموقع.
- إذا حمد قال افتح البيع: بعد نسخ الملفات العادية، انسخ فوقها _sale-open/courses/config.js → courses/config.js و _sale-open/links/index.html → links/index.html. الفرق بس: COURSE_OPEN:true، وسطر الدورة بصفحة الروابط يقول «اشترك الحين» بدل «قائمة الانتظار».
- /api/checkout يرفض بيع الدورة إلا إذا متغير Netlify COURSE_OPEN=1. حطه قبل النشر: netlify env:set COURSE_OPEN 1 (ولا تلمس أي متغير ثاني).
- بعد النشر شيك: /courses/claude/ زر «اشترك في الدورة» يودي /pay/?p=course وتطلع صفحة الدفع 40 د.ك (لا تدفع)، و /links سطر الدورة يقول «اشترك الحين».
- إذا ما قال افتح البيع: خل الملفات العادية (قائمة انتظار) ولا تلمس COURSE_OPEN.

## شيل Apple Pay من الدفع كله (حمد ٢١ ديسمبر: «للدفع بكل شي شيل الابل بي، لانه ياخذون نسبه مني»)
- بهالمجلد: شلت شارة «Apple Pay» من pay/index.html و courses/claude/index.html.
- بمجلد الموقع كامل: دوّر على "Apple Pay" و "ApplePay" بكل الصفحات (consult, kit, courses/1to1, system, ...) وشيل أي شارة أو نص يقول إن Apple Pay متاح. لا تلمس apple-touch-icon.
- netlify/functions/checkout.mjs (Hesabe): شيك إذا الطلب يحدد نوع الدفع. إذا تقدر تحصر الدفع على KNET والبطاقات بدون Apple Pay حسب توثيق Hesabe الرسمي، سوها. إذا ما تقدر من الكود أو مو متأكد، لا تخمن قيمة؛ قول لحمد إن إخفاء Apple Pay من صفحة Hesabe يكون من حسابه عندهم أو يطلبه منهم.
- بعد النشر جرّب /pay/?p=one2one لين صفحة Hesabe بس (لا تدفع) وشوف إذا Apple Pay للحين يطلع.

## ترتيب فتح البيع (٢٣ ديسمبر)
- فريق الدورة بمشروع Social media عرض على حمد: يرفعون الدروس (الافتتاحية + ٢٠ درس) يوتيوب غير مدرج ويجربونها، وبعدها يفتحون الدفع. القرار لحمد.
- إذا فريق الدورة سلّم ملفات للموقع تربط الدروس بصفحة /learn، حطها بنفس هالنشرة عشان تكون نشرة وحدة.
- لا تفعّل البيع (_sale-open و COURSE_OPEN=1) إلا إذا حمد قال افتح البيع، والدروس طالعة فعلاً داخل حساب متدرب تجريبي بـ/learn.
