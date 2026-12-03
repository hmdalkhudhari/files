// يطلب تسجيل الدخول بالمنصة قبل أي صفحة من صفحات الدورة
(function(){try{
  var ok=localStorage.getItem('live-name')&&localStorage.getItem('kse-email')&&localStorage.getItem('live-pid');
  if(!ok){location.replace('../kse/?next='+encodeURIComponent(location.pathname+location.search+location.hash));}
}catch(e){}})();
