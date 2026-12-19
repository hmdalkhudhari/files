قائمة انتظار الدورة المسجلة (bznstatus.com). الملفات = نسخة معدلة من نفس المسارات بمجلد الموقع `bznstatus-site`؛ تنسخ فوق الأصل ثم نشر Netlify (طريقة bznstatus-netlify-deploy-method).
- courses/config.js: لما COURSE_OPEN=false أزرار الشراء تفتح فورم (اسم + واتساب + إيميل اختياري) ويحفظ بـ/api/sub بـpage=waitlist-course.
- netlify/functions/sub.mjs: يحفظ حقل name.
- admin/index.html: كرت «قائمة انتظار الدورة المسجلة» بلوحة /admin مع نسخ الأرقام والإيميلات، ويطلعها من كرت مشتركي الملفات.

- links/index.html + links/hamad-links.webp: صفحة روابط البايو الجديدة (bznstatus.com/links) بشكل Apple، كحلي غامج، قسم «احجز» (دورة Claude → قائمة الانتظار، جلسة ١:١) وباقي الروابط. حمد وافق ١٩ ديسمبر «ادمجها و انشرها»: تنزل بنفس نشرة تعديل صفحة الدورة. خذ نسخة احتياطية من links/index.html القديم قبل النسخ.
- links/index.html يرسل ضغطات الروابط لـ /api/hit بـ POST JSON {page:"links", target, t}. قبل النشر شيك netlify/functions/hit.mjs: إذا يبي شكل ثاني عدّل دالة hit بالصفحة بس، ولا تغير الفنكشن. والضغطات تطلع بلوحة /admin إذا stats يقراها.
- صورة hamad-links.webp: خلفيتها تغيرت لكحلي يمشي مع الصفحة.
