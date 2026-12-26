/* Uğrak · App Store bağlantısı (26 Ara 2026).
   Uygulama yayımlanınca YALNIZ aşağıdaki LINK doldurulur; bütün sayfalarda "Yakında App Store'da" yerine
   "App Store'dan indir" çıkar ve düğmeler mağazaya gider. Boşken düğmeler /uygulama/ sayfasını açar.
   data-app: mağaza düğmesi · data-acik: yayımdan sonraki yazı · data-yakinda / data-yayinda: yalnız o dönemde görünen parça */
(function(){
var LINK='';
if(LINK){
 document.querySelectorAll('[data-acik]').forEach(function(e){e.textContent=e.getAttribute('data-acik')});
 document.querySelectorAll('a[data-app]').forEach(function(a){a.href=LINK});
 document.querySelectorAll('[data-yakinda]').forEach(function(e){e.hidden=true});
 document.querySelectorAll('[data-yayinda]').forEach(function(e){e.hidden=false});
}
/* Shopier satışı 26 Ara 2026'da durdu. O güne kadar ödeme yapanlar koduna buradan ulaşmaya devam eder. */
var ODEME='https://odeme.ugrakjournal.com/';
function sonDurum(){var s=null;try{s=JSON.parse(localStorage.getItem('ug_son')||'null')}catch(e){}
 var don=/[?&]odeme=tamam\b/.test(location.search);
 if(don&&s&&s.t&&Date.now()-s.z<3*864e5){location.replace(ODEME+'tamam?t='+encodeURIComponent(s.t));return}
 if(don){var n=document.createElement('div');n.setAttribute('role','status');
  n.style.cssText='position:fixed;left:12px;right:12px;top:calc(10px + env(safe-area-inset-top));z-index:85;max-width:560px;margin:0 auto;background:#2f6b4f;color:#fff;border-radius:16px;padding:14px 44px 14px 18px;font:500 15.5px/1.45 "Hanken Grotesk",system-ui,sans-serif;box-shadow:0 10px 30px rgba(0,0,0,.25)';
  n.innerHTML='<b>✓ Siparişin için teşekkürler!</b><br>Kodun e-postana en geç 1 saat içinde gelir. Shopier\'in “ödemeniz onaylandı” e-postasında kod yazmaz; bu normal. Gelmezse satis@ugrakjournal.com\'a yaz.<button type="button" aria-label="Kapat" style="position:absolute;right:10px;top:8px;border:0;background:none;color:#fff;font-size:24px;cursor:pointer">×</button>';
  n.querySelector('button').onclick=function(){n.remove()};document.body.appendChild(n);return}
 if(!s||!s.t||Date.now()-s.z>3*864e5)return;
 fetch(ODEME+'api/sepet/durum?t='+encodeURIComponent(s.t)).then(function(r){return r.json()}).then(function(r){
  var kp=0;try{kp=sessionStorage.getItem('ug_bant')===s.t}catch(e){}
  if(!r||!r.ok||!r.paid)return;if(kp||document.getElementById('ugs-odendi'))return;function gor(){try{sessionStorage.setItem('ug_bant',s.t)}catch(e){}}
  var d=document.createElement('a');d.id='ugs-odendi';d.href=ODEME+'tamam?t='+encodeURIComponent(s.t);
  d.style.cssText='position:fixed;left:12px;right:12px;top:calc(10px + env(safe-area-inset-top));z-index:85;display:flex;align-items:center;justify-content:space-between;gap:10px;max-width:560px;margin:0 auto;background:#2f6b4f;color:#fff;border-radius:16px;padding:14px 48px 14px 18px;text-decoration:none;font:600 16px "Hanken Grotesk",system-ui,sans-serif;box-shadow:0 10px 30px rgba(0,0,0,.25)';
  d.innerHTML='<span>✓ Ödemen alındı, defterlerin hazır</span><b>Kodunu gör →</b><button type="button" aria-label="Kapat" style="position:absolute;right:6px;top:50%;transform:translateY(-50%);width:40px;height:40px;border:0;background:none;color:#fff;font-size:24px;cursor:pointer">×</button>';
  d.querySelector('button').onclick=function(e){e.preventDefault();e.stopPropagation();gor();d.remove()};
  document.body.appendChild(d)}).catch(function(){})}
sonDurum();
})();
