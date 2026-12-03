// Link-preview images (og:image) for every people-file page: ../<slug>/og.jpg (1200x630). Data: library.json (+ library itself).
// Run: node og.js [slug ...]
const {chromium} = require('playwright');
const fs = require('fs'), path = require('path');
const H = __dirname, ROOT = path.join(H, '..');
const photo = 'data:image/jpeg;base64,' + fs.readFileSync(path.join(H, 'og_photo.jpg')).toString('base64');
const logo = fs.readFileSync(path.join(H, 'logo-navy.b64'), 'utf8').trim();
const src = s => s.startsWith('data:') ? s : (s.startsWith('/9j') ? 'data:image/jpeg;base64,' + s : 'data:image/png;base64,' + s);
let items = JSON.parse(fs.readFileSync(path.join(H, 'library.json'), 'utf8'));
items.push({slug: 'library', title: 'مكتبة الملفات المجانية', desc: 'كل الأوامر والأدوات الجاهزة بمكان واحد', cat: 'ملفات مجانية'});
const only = process.argv.slice(2); if (only.length) items = items.filter(i => only.includes(i.slug));
const esc = s => s.replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
const html = it => `<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@500;800;900&display=swap" rel="stylesheet"><style>
*{box-sizing:border-box;margin:0}body{width:1200px;height:630px;font-family:'Tajawal',sans-serif;background:#fff;color:#1E2A66;overflow:hidden;position:relative}
.band{position:absolute;inset:auto 0 0 0;height:14px;background:#F2C230}
.side{position:absolute;left:0;top:0;bottom:14px;width:430px;background:${it.nophoto ? 'linear-gradient(135deg,#1E2A66,#0B1638)' : "#0B1638 url('"+photo+"') center top/cover"}}
.ph{display:none}
.txt{position:absolute;right:70px;left:500px;top:60px;bottom:60px;display:flex;flex-direction:column;justify-content:center}
.k{align-self:flex-start;background:#F2C230;color:#1E2A66;font-weight:900;font-size:30px;padding:6px 22px;border-radius:999px;margin-bottom:22px}
h1{font-weight:900;font-size:${it.title.length > 34 ? 54 : 64}px;line-height:1.25}
p{font-weight:500;font-size:30px;color:#4A5078;margin-top:18px;line-height:1.4}
.ft{position:absolute;right:70px;bottom:44px;display:flex;align-items:center;gap:18px;font:800 26px 'Tajawal';color:#1E2A66}
.lg{width:170px;height:48px;background:url('${src(logo)}') right center/contain no-repeat}
</style></head><body><div class="side"><div class="ph"></div></div>
<div class="txt"><span class="k">${it.slug === 'library' ? 'ملفات مجانية' : 'ملف مجاني'}</span><h1>${esc(it.title)}</h1><p>${esc(it.desc || '')}</p></div>
<div class="ft"><div class="lg"></div><span dir="ltr">@hmdalkhudhari</span></div><div class="band"></div></body></html>`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 1200, height: 630}});
  for (const it of items) {
    if (!fs.existsSync(path.join(ROOT, it.slug))) continue;
    await p.setContent(html(it), {waitUntil: 'networkidle'}); await p.evaluate(() => document.fonts.ready);
    await p.screenshot({path: path.join(ROOT, it.slug, 'og.jpg'), type: 'jpeg', quality: 86});
    console.log('og', it.slug);
  }
  await b.close();
})();
