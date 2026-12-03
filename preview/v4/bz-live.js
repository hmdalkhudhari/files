/* Business Status — live site settings. Reads overrides saved from /admin/ and applies them. */
(function(){
  var API=window.BZ_API||'https://script.google.com/macros/s/AKfycbxgLlvRxgslMOeqekLb_m0sS18musaKD--3n1zF3xiV1tcREM9frK85qpMXo_DazD_v/exec', CK='bz-cfg-v2', page=(document.currentScript&&document.currentScript.getAttribute('data-page'))||'';
  var cfg=null;try{cfg=JSON.parse(localStorage.getItem(CK)||'null')}catch(e){}
  cfg=cfg||{t:{},h:{},set:{}};
  var BZ=window.BZ={cfg:cfg,page:page,onSet:null};
  function set(sec,k,d){var s=(BZ.cfg.set||{})[sec];return s&&s[k]!=null&&s[k]!==''?s[k]:d}
  BZ.set=set;
  BZ.price=function(i,d){return set('kit','p'+i,d)};
  function apply(){
    var c=BZ.cfg||{},t=c.t||{},h=c.h||{};
    document.querySelectorAll('[data-k]').forEach(function(el){
      var k=el.getAttribute('data-k');
      if(el.__d===undefined)el.__d=el.innerHTML;
      if(k in t){var v=t[k];if(el.innerHTML!==v&&el.textContent!==v){if(el.tagName==='TITLE')document.title=v;else el.textContent=v}}
      else if(el.__d!==el.innerHTML&&el.__ov){el.innerHTML=el.__d}
      el.__ov=(k in t);
      var hid=!!h[k];
      if(hid)el.style.setProperty('display','none','important');else if(el.__hid)el.style.removeProperty('display');
      el.__hid=hid;
    });
    document.querySelectorAll('[data-b]').forEach(function(el){
      var hid=!!h[el.getAttribute('data-b')];
      if(hid)el.style.setProperty('display','none','important');else if(el.__hid)el.style.removeProperty('display');
      el.__hid=hid;
    });
    var cs=(c.set||{}).consult||{};
    document.querySelectorAll('[data-pr]').forEach(function(el){
      var v=el.getAttribute('data-pr')==='now'?cs.price:cs.was;
      if(v!=null&&v!=='')el.textContent='$'+v;
    });
    var ks=(c.set||{}).kit||{};
    document.querySelectorAll('[data-pk]').forEach(function(el){
      var v=ks[el.getAttribute('data-pk')];if(v!=null&&v!=='')el.textContent=v;
    });
    if(typeof BZ.onApply==='function')BZ.onApply(c);
  }
  BZ.apply=apply;
  function run(){apply()}
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',run);else run();
  var had=!!localStorage.getItem(CK);
  BZ.ready=new Promise(function(res){
    if(had)res();
    try{
      fetch(API+(API.indexOf('?')<0?'?':'&')+'a=cfg&_='+Date.now()).then(function(r){return r.json()}).then(function(j){
        if(!j||j.ok===false)return res();
        var n=j.data||j,old=JSON.stringify((BZ.cfg||{}).set||{});
        BZ.cfg=n;try{localStorage.setItem(CK,JSON.stringify(n))}catch(e){}
        apply();
        if(JSON.stringify(n.set||{})!==old&&typeof BZ.onSet==='function')BZ.onSet();
        res();
      }).catch(function(){res()});
    }catch(e){res()}
    setTimeout(res,1800);
  });
})();
