/* Uğrak · reklam kaynak etiketi (28 Kas 2026). Çerez ve depolama yok; yalnız ?k= etiketi site içi bağlantılara ve ödeme bağlantılarına taşınır. Kişisel veri yok. */
(function(){try{var k=(new URLSearchParams(location.search).get('k')||'').replace(/[^a-z0-9_-]/gi,'').slice(0,40);if(!k)return;
function f(a){var h=a.getAttribute('href');if(!h||h.charAt(0)==='#'||/^(mailto|tel|sms|javascript):/i.test(h))return;try{var u=new URL(h,location.href);if(!/(^|\.)ugrakjournal\.com$/.test(u.hostname))return;var ek=u.searchParams.get('k');if(ek){if(/\/dene\/?$/.test(u.pathname)&&ek.indexOf(k)!==0){u.searchParams.set('k',(k+'--'+ek).slice(0,40));a.setAttribute('href',u.toString())}return}u.searchParams.set('k',k);a.setAttribute('href',u.toString())}catch(e){}}
function t(){var L=document.querySelectorAll('a[href]');for(var i=0;i<L.length;i++)f(L[i])}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',t);else t();
new MutationObserver(function(){t()}).observe(document.documentElement,{childList:true,subtree:true});}catch(e){}})();
/* deneme bağlantısına tıklama sayacı (çerezsiz, kişisel veri yok) */
(function(){document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;try{var u=new URL(a.href);if(!/^(sinop|amasra|kapadokya|safranbolu)\.ugrakjournal\.com$/.test(u.hostname)||!/^\/dene\/?$/.test(u.pathname))return;navigator.sendBeacon('https://'+u.hostname+'/api/dene/olay',JSON.stringify({o:'dene-tikla',k:(u.searchParams.get('k')||'').toLowerCase()}))}catch(x){}},true)})();
