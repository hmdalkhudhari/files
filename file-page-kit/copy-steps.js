;/*copy-steps*/
(function(){var b=document.querySelector('button.cl[data-t*="Help me follow"]');if(!b)return;
var SK={SCRIPT:1,STYLE:1,FORM:1,BUTTON:1,SELECT:1,SVG:1,NAV:1,NOSCRIPT:1,INPUT:1,TEXTAREA:1,TEMPLATE:1},SC=/(^|\s)(sub|mo|acts|jump|gl|menu|back|logo|tag|kick)(\s|$)/,IN={A:1,B:1,STRONG:1,EM:1,I:1,SPAN:1,CODE:1,SMALL:1,U:1,MARK:1},BL=/(^|\s)(a|e|lab|hint|stp)(\s|$)/;
function w(n,o){if(n.nodeType===3){o.push(n.nodeValue.replace(/\s+/g,' '));return}
if(n.nodeType!==1||SK[n.tagName.toUpperCase()]||SC.test(n.getAttribute('class')||'')||n.hidden)return;
if(window.getComputedStyle(n).display==='none')return;
var t=n.tagName,cl=n.getAttribute('class')||'';
if(/(^|\s)stp(\s|$)/.test(cl)){var q=function(k){var x=n.querySelector('.'+k);return x?x.textContent.replace(/\s+/g,' ').trim():''};o.push('\n'+q('n')+'. '+q('a')+(q('e')?'\n   '+q('e'):'')+'\n');return}
if(t==='A'&&/(^|\s)(go|btn)(\s|$)/.test(cl))o.push('\n');
var h=/^H[1-6]$/.test(t),blk=!IN[t]||BL.test(n.getAttribute('class')||'');
if(t==='BR'){o.push('\n');return}
if(blk)o.push(h?'\n\n## ':'\n');
for(var c=n.firstChild;c;c=c.nextSibling)w(c,o);
if(t==='A'){var u=n.href||'',x=n.textContent.trim();if(/^https?:/.test(u)&&x.indexOf('http')!==0&&!n.closest('.stp')||/^https?:/.test(u)&&x.indexOf('http')!==0)o.push(' ('+u+')')}
if(blk)o.push('\n')}
function build(){var o=[],p=['header','main','footer .fine'],i,e;
for(i=0;i<p.length;i++){var l=document.querySelectorAll(p[i]);for(var j=0;j<l.length;j++)w(l[j],o)}
var s=o.join('').replace(/[ \t]+\n/g,'\n').replace(/\n[ \t]+/g,'\n').replace(/[ \t]{2,}/g,' ').replace(/\n{3,}/g,'\n\n').trim();
return 'ساعدني أنفذ الخطوات اللي بالنص تحت خطوة خطوة، وانتظر مني بعد كل خطوة. اشرح لي بالعربي بشكل بسيط، وإذا علقت أرسل لك سكرين.\nHelp me follow the steps below one at a time and wait for me after each step. Explain in simple Arabic; if I get stuck I will send a screenshot.\n\n===== نص الصفحة · Page text =====\n'+s+'\n===== نهاية النص · End =====\n\nالصفحة الأصلية للرجوع · Original page: '+location.href.split('#')[0].split('?')[0]}
function up(){try{var t=build();if(t.length>400)b.dataset.t=t}catch(e){}}
up();b.addEventListener('click',up,true)})();
