قائمة انتظار الدورة المسجلة (bznstatus.com). الملفات = نسخة معدلة من نفس المسارات بمجلد الموقع `bznstatus-site`؛ تنسخ فوق الأصل ثم نشر Netlify (طريقة bznstatus-netlify-deploy-method).
- courses/config.js: لما COURSE_OPEN=false أزرار الشراء تفتح فورم (اسم + واتساب + إيميل اختياري) ويحفظ بـ/api/sub بـpage=waitlist-course.
- netlify/functions/sub.mjs: يحفظ حقل name.
- admin/index.html: كرت «قائمة انتظار الدورة المسجلة» بلوحة /admin مع نسخ الأرقام والإيميلات، ويطلعها من كرت مشتركي الملفات.
