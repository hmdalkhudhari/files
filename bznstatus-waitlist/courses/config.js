// Site settings for the course pages. Fill PIXEL with the Meta Pixel ID to turn tracking on; empty = no tracking at all.
// COURSE_OPEN:false = the recorded course shows «قريباً» and cannot be bought (also blocked in /api/checkout unless Netlify env COURSE_OPEN=1).
window.BZ={PIXEL:'',COURSE_OPEN:false};
(function(){var id=window.BZ.PIXEL;if(!id)return;
!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
fbq('init',id);fbq('track','PageView');
if(location.pathname.indexOf('/pay/')===0&&location.pathname.indexOf('done')<0)fbq('track','InitiateCheckout');
})();
window.bzPurchase=function(v,ref){if(window.fbq)fbq('track','Purchase',{value:v,currency:'KWD'},{eventID:ref})};

(function(){if(window.BZ.COURSE_OPEN)return;
if(location.pathname.indexOf('/pay/')===0&&location.pathname.indexOf('done')<0){var p=new URLSearchParams(location.search).get('p');if(p!=='one2one'&&p!=='consult'){location.replace('/courses/claude/');return}}
var CSS='.wlm{position:fixed;inset:0;z-index:9999;background:rgba(18,26,70,.72);display:none;align-items:center;justify-content:center;padding:16px;font-family:Tajawal,sans-serif;direction:rtl}.wlm.on{display:flex}.wlb{background:#fff;color:#1E2A66;border-radius:20px;max-width:420px;width:100%;padding:26px 22px;box-shadow:0 30px 70px -20px rgba(0,0,0,.5);position:relative;text-align:right}.wlb h3{margin:0 0 6px;font-size:22px;font-weight:800}.wlb p{margin:0 0 16px;font-size:15px;line-height:1.7;opacity:.8}.wlb input{width:100%;box-sizing:border-box;border:2px solid #d9dcea;border-radius:12px;padding:13px 14px;font:500 16px Tajawal,sans-serif;margin-bottom:10px;color:#1E2A66;background:#fff}.wlb input:focus{outline:none;border-color:#F2C230}.wlb button.go{width:100%;background:#F2C230;color:#1E2A66;border:0;border-radius:14px;padding:15px;font:800 18px Tajawal,sans-serif;cursor:pointer}.wlb button.go[disabled]{opacity:.6}.wlb .x{position:absolute;top:10px;left:12px;background:none;border:0;font-size:26px;color:#1E2A66;cursor:pointer;line-height:1}.wlb .er{color:#b3261e;font-size:14px;min-height:18px;margin:0 0 8px}.wlb .ok{text-align:center;padding:10px 0}.wlb .ok b{display:block;font-size:20px;margin-bottom:6px}.wlb small{display:block;margin-top:8px;font-size:12.5px;opacity:.6;text-align:center}';
var m;
function build(){if(m)return m;var st=document.createElement('style');st.textContent=CSS;document.head.appendChild(st);
m=document.createElement('div');m.className='wlm';
m.innerHTML='<div class="wlb" role="dialog" aria-modal="true"><button class="x" type="button" aria-label="إغلاق">×</button><div class="fm"><h3>سجّل بقائمة الانتظار</h3><p>الدورة المسجلة قيد التجهيز. اترك بياناتك ونبلغك أول ما تنزل.</p><input id="wl-n" type="text" placeholder="الاسم" autocomplete="name" maxlength="80"><input id="wl-p" type="tel" inputmode="tel" dir="ltr" style="text-align:right" placeholder="رقم الواتساب" autocomplete="tel" maxlength="30"><input id="wl-e" type="email" dir="ltr" style="text-align:right" placeholder="الإيميل (اختياري)" autocomplete="email" maxlength="120"><input id="wl-h" type="text" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px;opacity:0" aria-hidden="true"><p class="er" id="wl-er"></p><button class="go" type="button">سجّلني</button><small>بدون دفع الحين، نتواصل معك بس لما تنزل الدورة.</small></div><div class="ok" style="display:none"><b>تمام، سجلناك ✅</b>أول ما تنزل الدورة بنبلغك.</div></div>';
document.body.appendChild(m);
var b=m.querySelector('.wlb'),er=m.querySelector('#wl-er'),go=m.querySelector('.go');
function close(){m.classList.remove('on')}
m.addEventListener('click',function(e){if(e.target===m)close()});m.querySelector('.x').onclick=close;
document.addEventListener('keydown',function(e){if(e.key==='Escape')close()});
go.onclick=function(){var n=m.querySelector('#wl-n').value.trim(),p=m.querySelector('#wl-p').value.trim(),e=m.querySelector('#wl-e').value.trim();er.textContent='';
if(!n){er.textContent='اكتب اسمك';return}
if(p.replace(/\D/g,'').length<7&&!e){er.textContent='اكتب رقم الواتساب أو الإيميل';return}
if(e&&!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(e)){er.textContent='الإيميل مو صحيح';return}
go.disabled=true;go.textContent='جاري الحفظ…';
var q=new URLSearchParams({name:n,phone:p,email:e,page:'waitlist-course',website_hp:m.querySelector('#wl-h').value});
fetch('/api/sub',{method:'POST',headers:{'content-type':'application/x-www-form-urlencoded'},body:q.toString()}).then(function(r){return r.json()}).then(function(j){
if(j&&j.ok){b.querySelector('.fm').style.display='none';b.querySelector('.ok').style.display='block';if(window.fbq)fbq('track','Lead')}
else{er.textContent=j&&j.error==='rate'?'محاولات كثيرة، جرب بعد شوي':'ما انحفظت، جرب مرة ثانية';go.disabled=false;go.textContent='سجّلني'}
}).catch(function(){er.textContent='ما انحفظت، جرب مرة ثانية';go.disabled=false;go.textContent='سجّلني'})};
return m}
function open(e){if(e)e.preventDefault();build().classList.add('on');setTimeout(function(){var i=document.getElementById('wl-n');if(i)i.focus()},50)}
function go(){var a=document.querySelectorAll('a[href*="p=course"]');for(var i=0;i<a.length;i++){a[i].href='#waitlist';a[i].removeAttribute('target');a[i].textContent='سجّل بقائمة الانتظار';a[i].addEventListener('click',open)}
var h=document.querySelector('a[href="/courses/claude/"] .hot');if(h)h.textContent='قريباً';
if(location.hash==='#waitlist')open()}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();

// Reviews strip moves by itself (pauses while touched; off when the visitor asked for reduced motion).
(function(){function go(){var r=document.querySelector('.rv');if(!r||r.dataset.auto)return;
if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)return;
var kids=[].slice.call(r.children);if(kids.length<2)return;r.dataset.auto=1;
kids.forEach(function(k){var c=k.cloneNode(true);c.setAttribute('aria-hidden','true');r.appendChild(c)});r.classList.add('auto');
var hold=0,dir=getComputedStyle(r).direction==='rtl'?-1:1,pos=0,last=0;
function stop(){hold=Date.now()+3500}
['pointerdown','touchstart','wheel','focusin'].forEach(function(e){r.addEventListener(e,stop,{passive:true})});
function tick(t){var dt=last?Math.min(50,t-last):16;last=t;
 if(Date.now()>hold){var half=r.scrollWidth/2;pos=Math.abs(r.scrollLeft)+dt*0.045;if(pos>=half)pos-=half;r.scrollLeft=dir*pos}
 requestAnimationFrame(tick)}
requestAnimationFrame(tick)}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();
