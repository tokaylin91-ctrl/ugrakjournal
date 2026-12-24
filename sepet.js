/* ug-denemuhur: denemede kazanılan mühür satın almaya taşınır */
var DM=function(){var v='';try{var q=new URLSearchParams(location.search).get('dm');if(q&&/^(sinop|kapadokya|amasra|safranbolu|istanbul)\.\d{1,3}\.\d{8}$/.test(q)){localStorage.setItem('ug_dm',q);v=q}else v=localStorage.getItem('ug_dm')||''}catch(e){}return v};DM();
/* Uğrak sepeti (site tarafı): "Sepete ekle" + alt çubuk + onay kartı → doğrudan Shopier ödemesi. 26 Kas 2026 */
(function(){
var ODEME='https://odeme.ugrakjournal.com/';
var EN=/^en/i.test(document.documentElement.lang||'');function L(a,b){return EN?b:a}
var F=(function(){var n=Date.now(),p=490;return{sinop:p,amasra:p,kapadokya:p,safranbolu:p,istanbul:p,marti56:199,marti78:199,marti910:249}})();
var AD2={sinop:'Sinop Journal · Dijital',amasra:'Amasra Journal · Dijital',kapadokya:'Kapadokya Journal · Dijital',safranbolu:'Safranbolu Journal · Dijital',istanbul:'Galata Journal · Dijital',marti56:'Merak Defteri · 5–6 yaş',marti78:'Merak Defteri · 7–8 yaş',marti910:'Merak Defteri · 9–10 yaş'};
var AD={sinop:'Sinop',amasra:'Amasra',kapadokya:'Kapadokya',safranbolu:'Safranbolu',istanbul:'Galata',marti56:'Merak 5–6',marti78:'Merak 7–8',marti910:'Merak 9–10'};
var S=[];try{S=JSON.parse(localStorage.getItem('ug_sepet')||'[]').filter(function(k){return F[k]})}catch(e){}
var Q={};try{Q=JSON.parse(localStorage.getItem('ug_adet')||'{}')||{}}catch(e){}
function adet(k){return 1}
function kaydet(){Object.keys(Q).forEach(function(k){if(S.indexOf(k)<0)delete Q[k]});try{localStorage.setItem('ug_sepet',JSON.stringify(S));localStorage.setItem('ug_adet',JSON.stringify(Q))}catch(e){}}
function anahtar(href){var m=/^https:\/\/(sinop|amasra|kapadokya|safranbolu|istanbul|marti56|marti78|marti910)\.ugrakjournal\.com\/satin-al/.exec(href||'');return m?m[1]:null}
function esc(x){return String(x).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function tl(n){return n.toLocaleString('tr-TR')+' TL'}
var st=document.createElement('style');st.textContent=
'.ugs-bar{position:fixed;left:12px;right:12px;bottom:calc(12px + env(safe-area-inset-bottom));z-index:80;display:flex;align-items:center;gap:12px;background:#47190F;color:#F7F2E8;border-radius:18px;padding:10px 10px 10px 18px;box-shadow:0 10px 30px rgba(40,15,8,.35);transform:translateY(140%);transition:transform .3s cubic-bezier(.2,.8,.2,1);max-width:560px;margin:0 auto}'+
'.ugs-bar.on{transform:none}.ugs-bar .t{flex:1;min-width:0;font:500 14px/1.25 "Hanken Grotesk",system-ui,sans-serif}.ugs-bar .t b{display:block;font-size:17px;font-weight:600}.ugs-bar .t small{display:block;opacity:.75;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}'+
'.ugs-bar a{flex:none;display:inline-flex;align-items:center;height:46px;padding:0 18px;border-radius:14px;background:#F7F2E8;color:#47190F;text-decoration:none;font:700 15px "Hanken Grotesk",system-ui,sans-serif}'+
'.ugs-bar.pul{animation:ugsp .45s}@keyframes ugsp{40%{transform:scale(1.03)}}'+
'.ugs-ekle{display:inline-flex;align-items:center;justify-content:center;gap:6px;min-height:42px;padding:0 16px;border-radius:21px;border:1.5px solid currentColor;background:transparent;font:600 14px "Hanken Grotesk",system-ui,sans-serif;cursor:pointer;white-space:nowrap;color:inherit}'+
'.ugs-ekle.on{background:#2f6b4f;border-color:#2f6b4f;color:#fff}'+
'a.city.ugs-on{outline:3px solid #2f6b4f;outline-offset:-3px}'+
'.btn.ugs-on{background:#2f6b4f!important;border-color:#2f6b4f!important;color:#fff!important}'+
'.ugs-ort{position:fixed;inset:0;z-index:90;background:rgba(35,20,15,.45);display:none;align-items:flex-end;justify-content:center}.ugs-ort.on{display:flex}'+
'.ugs-kart{background:#FFFCF6;color:#231A16;width:100%;max-width:560px;border-radius:22px 22px 0 0;padding:20px max(18px,env(safe-area-inset-left)) calc(18px + env(safe-area-inset-bottom));box-shadow:0 -10px 40px rgba(0,0,0,.25);font:400 16px/1.5 "Hanken Grotesk",system-ui,sans-serif;max-height:92vh;overflow:auto}'+
'.ugs-kart h3{margin:0 0 4px;font:400 26px/1.15 "Newsreader",Georgia,serif;color:#47190F}.ugs-kart .x{float:right;border:0;background:none;font-size:26px;line-height:1;color:#6b5a4c;cursor:pointer;padding:4px 6px}'+
'.ugs-kart ul{list-style:none;margin:12px 0;padding:0;border-top:1px solid #e3d6c3}.ugs-kart li{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:6px 0;border-bottom:1px solid #e3d6c3}.ugs-kart li span:first-child{flex:1}.ugs-kart .cik{flex:none;width:44px;height:44px;border:1.5px solid #e3d6c3;border-radius:12px;background:#fff;color:#6b5a4c;font-size:20px;line-height:1;cursor:pointer}.ugs-kart .ekle2{background:none;border:0;color:#5E2318;text-decoration:underline;font:600 14px "Hanken Grotesk",system-ui,sans-serif;cursor:pointer;padding:6px 0}'+
'.ugs-bar .t{cursor:pointer}.ugs-kart li.hasad{flex-wrap:wrap}.ugs-kart li.hasad span:first-child{flex:1 1 100%}.ugs-kart li.hasad .ad{margin-right:auto}.ugs-kart .ad{display:inline-flex;align-items:center;gap:0;border:1.5px solid #e3d6c3;border-radius:12px;overflow:hidden;flex:none}.ugs-kart .ad button{width:40px;height:42px;border:0;background:#fff;color:#5E2318;font:700 20px/1 "Hanken Grotesk",system-ui,sans-serif;cursor:pointer}.ugs-kart .ad b{min-width:30px;text-align:center;font:700 16px "Hanken Grotesk",system-ui,sans-serif}.ugs-kart .hd{font-size:14px;line-height:1.45;background:#F3F8F4;border:1.5px solid #9cc3ad;border-radius:12px;padding:10px 12px;margin:10px 0 0}.hd summary{cursor:pointer;font-weight:600;color:#2f6b4f;min-height:28px}.hd[open] summary{margin-bottom:6px}.ugs-kart .adim2{font-size:17px;line-height:1.5}.ugs-kart .adim2 b{color:#5E2318}.ugs-kart .buyuk{display:block;text-align:center;font:700 40px/1 "Hanken Grotesk",system-ui,sans-serif;color:#5E2318;border:2px dashed #CB410B;border-radius:14px;padding:14px;margin:12px 0}'+
'.ugs-bar .t{cursor:pointer}.ugs-kart li.top{font-weight:700;border:0}'+
'.ugs-kart label{display:flex;gap:10px;align-items:flex-start;margin:10px 0;font-size:15px;line-height:1.45}.ugs-kart input{width:22px;height:22px;flex:none;margin-top:1px;accent-color:#5E2318}.ugs-kart label a{color:#5E2318}'+
'.ugs-kart .ode{display:flex;width:100%;align-items:center;justify-content:center;min-height:54px;margin-top:12px;border:0;border-radius:14px;background:#5E2318;color:#fff;font:700 17px "Hanken Grotesk",system-ui,sans-serif;cursor:pointer}.ugs-kart .ode[disabled]{opacity:.6}'+
'.ugs-kart .hemen{display:block;margin-bottom:6px}.ugs-kart .hemen[hidden]{display:none}.ugs-kart .bil{font-size:14px;line-height:1.45;color:#2B1D17;background:#FBF4E6;border:1.5px solid #E9C27A;border-radius:12px;padding:10px 12px;margin:12px 0 0}.ugs-kart .not{font-size:13.5px;color:#6b5a4c;margin:10px 0 0;text-align:center}.ugs-kart .m{color:#b23808;font-size:14px;min-height:1em;margin-top:6px}';
document.head.appendChild(st);
var bar=document.createElement('div');bar.className='ugs-bar';bar.setAttribute('role','region');bar.setAttribute('aria-label',L('Sepet','Cart'));
bar.innerHTML='<div class="t" role="button" tabindex="0" aria-label="'+L('Sepeti düzenle','Edit cart')+'"><b></b><small></small></div><a href="#" role="button">'+L('Ödemeye geç →','Checkout →')+'</a>';document.body.appendChild(bar);
var ort=document.createElement('div');ort.className='ugs-ort';ort.setAttribute('role','dialog');ort.setAttribute('aria-modal','true');ort.setAttribute('aria-label',L('Ödeme','Checkout'));
ort.innerHTML='<div class="ugs-kart"><button class="x" type="button" aria-label="'+L('Kapat','Close')+'">×</button><h3>'+L('Sepetin','Your cart')+'</h3><ul></ul><button type="button" class="ekle2">'+L('+ Başka defter ekle','+ Add another journal')+'</button>'+
 '<label><input type="checkbox" id="ugs-c1"><span>'+L('<a target="_blank" rel="noopener" id="ugs-kl">Ön bilgilendirme ve satış koşullarını</a> okudum.','I have read the <a target="_blank" rel="noopener" id="ugs-kl">pre-contract information and terms of sale</a>.')+'</span></label>'+
 '<label><input type="checkbox" id="ugs-c2"><span>'+L('Kodlarımın ödemeden hemen sonra verilmesini istiyorum; dijital içerikte bu şekilde teslimle cayma hakkımın olmadığını biliyorum. Çalışmayan içerikle ilgili haklarım saklıdır.','I want my codes delivered right after payment, and I understand that with immediate delivery of digital content I have no right of withdrawal. My rights regarding content that does not work are reserved.')+'</span></label>'+
 '<p class="bil"><span class="hemen"></span>'+L('Kodunu ödemeden hemen sonra <b>ugrakjournal.com/kod</b> sayfasında görebilirsin. Ayrıca en geç 1 saat içinde e-postana gelir. (Shopier\'in onay e-postasında kod yer almaz.)','<b>Your code:</b> right after payment on <b>ugrakjournal.com/kod</b>, and in your email within 1 hour at the latest. (Shopier\'s confirmation email does not include the code.)')+'</p>'+
 '<button class="ode" type="button">'+L('Shopier\'de öde →','Checkout via Shopier →')+'</button><div class="m" role="status"></div>'+
 '<p class="not">🔒 '+L('Adını, e-postanı ve kart bilgini yalnız Shopier\'in güvenli sayfasında yazarsın.','You enter your name, email and card details only on Shopier\'s secure page.')+'</p></div>';
document.body.appendChild(ort);
function kapat(){ort.classList.remove('on')}
var _ol={};function olay(o){if(_ol[o])return;_ol[o]=1;try{navigator.sendBeacon('https://kapadokya.ugrakjournal.com/api/dene/olay',JSON.stringify({o:o,k:(new URLSearchParams(location.search).get('k')||'').toLowerCase()}))}catch(e){}}
ort.addEventListener('click',function(e){if(e.target===ort)kapat()});ort.querySelector('.x').onclick=kapat;
function ac(){olay('sepet-ac');
 var ul=ort.querySelector('ul');ul.innerHTML='';var t=0;
 if(!S.length){kapat();return}
 S.forEach(function(k){var n=adet(k);t+=F[k]*n;var li=document.createElement('li');li.innerHTML='<span></span><span></span><button type="button" class="cik">×</button>';
  li.children[0].textContent=AD2[k]||AD[k];li.lastElementChild.previousElementSibling.textContent=tl(F[k]*n);
  var c=li.querySelector('.cik');c.setAttribute('aria-label',(AD2[k]||AD[k])+L(' sepetten çıkar',': remove from cart'));c.onclick=function(){var i=S.indexOf(k);if(i>=0)S.splice(i,1);kaydet();ciz(false);ac()};ul.appendChild(li)});
 var hd=ort.querySelector('.hd');if(!hd){hd=document.createElement('details');hd.className='hd';ul.parentNode.insertBefore(hd,ul.nextSibling)}
 hd.hidden=false;hd.innerHTML=L('<summary>Hediye ya da toplu alım mı?</summary><b>Her defter tek kişiliktir.</b> Hediye etmek istediğin kişi için ayrı bir defter al, kodunu <b>açmadan</b> ona gönder.<br><b>Tur, gezi grubu, okul ya da kurum için toplu alım mı düşünüyorsun?</b> Bize yaz, sana özel paket hazırlayalım:','<summary>A gift or a group purchase?</summary><b>Each journal is for one person.</b> Buy a separate journal for the person you want to gift, and send them the code <b>without opening it</b>.<br><b>Buying for a tour, travel group, school or organisation?</b> Write to us and we will prepare a package for you:')+' <a href="https://wa.me/905468466288?text='+encodeURIComponent('Merhaba, toplu Uğrak defteri almak istiyoruz (tur / grup / kurum).')+'" target="_blank" rel="noopener">WhatsApp</a> · satis@ugrakjournal.com';
 var li=document.createElement('li');li.className='top';li.innerHTML='<span>'+L('Toplam','Total')+'</span><span></span><span style="width:44px"></span>';li.children[1].textContent=tl(t);ul.appendChild(li);
 ort.querySelector('#ugs-kl').href=ODEME+'?u='+S.join(',')+'#kosullar';ort.querySelector('.m').textContent='';
 var hm=ort.querySelector('.hemen');hm.hidden=S.length!==1;hm.innerHTML=L('Shopier\'de <b>“Hemen al”</b>a dokun. Ürünü tekrar sepete ekleme.','On Shopier, tap <b>“Hemen al”</b> (Buy now). Do not add the item to the cart again.');
 var b=ort.querySelector('.ode');b.disabled=false;b.textContent=L('Shopier\'de öde · ','Checkout via Shopier · ')+tl(t)+' →';
 ort.classList.add('on')}
bar.querySelector('a').addEventListener('click',function(e){e.preventDefault();if(S.length)ac()});
bar.querySelector('.t').addEventListener('click',function(){if(S.length)ac()});
['ugs-c1','ugs-c2'].forEach(function(i){document.getElementById(i).addEventListener('change',function(){if(document.getElementById('ugs-c1').checked&&document.getElementById('ugs-c2').checked)ort.querySelector('.m').textContent=''})});
ort.querySelector('.ekle2').onclick=function(){kapat();if(!/\/magaza\/?$/.test(location.pathname))location.href='/magaza/'};
ort.querySelector('.ode').addEventListener('click',function(){olay('shopier-gecis');
 var m=ort.querySelector('.m'),b=this;
 if(!document.getElementById('ugs-c1').checked||!document.getElementById('ugs-c2').checked){m.textContent=L('Devam etmek için iki kutuyu da işaretle.','Tick both boxes to continue.');return}
 b.disabled=true;b.textContent=L('Shopier açılıyor…','Opening Shopier…');
 fetch(ODEME+'api/sepet/baslat',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({k:(new URLSearchParams(location.search).get('k')||''),dm:DM(),u:S,adet:S.length===1?adet(S[0]):1,c1:true,c2:true,v:'2026-11-27'})}).then(function(r){return r.json()}).then(function(r){
  if(!r||!r.ok||!r.url)throw new Error(r&&r.err||'hata');
  var nA=r.adet||1,url=r.url,kA=S[0];try{localStorage.setItem('ug_son',JSON.stringify({t:r.t,z:Date.now(),u:S.slice()}))}catch(x){} // sepet ödeme alınınca boşalır (temizle)
  if(nA>1&&!/products=/.test(url)){var kr=ort.querySelector('.ugs-kart');kr.innerHTML='<button class="x" type="button" aria-label="Kapat">×</button><h3>Son bir adım: adedi kontrol et</h3><p class="adim2">Shopier sayfasında <b>Adet</b> kutusunda şu sayı yazmalı:</p><span class="buyuk">'+nA+'</span><p class="adim2">'+esc(AD2[kA]||'')+' · '+nA+' × '+tl(F[kA])+' = <b>'+tl(F[kA]*nA)+'</b></p><p class="adim2">Adet hazır gelir; ödemeden önce adedi ve toplamı kontrol et, sonra <b>Hemen al</b>\'a dokun. Adet 1 olursa yalnız 1 kod oluşur.</p><a class="ode" href="'+url+'" style="text-decoration:none">Shopier\'e geç · Adet '+nA+' →</a><p class="not">Ödemeden sonra ugrakjournal.com/kod adresine dön; '+nA+' kodun ve hediye kartların orada.</p>';kr.querySelector('.x').onclick=function(){location.reload()};ciz(false);return}
  location.href=url;
 }).catch(function(x){b.disabled=false;b.textContent=L('Shopier\'de öde →','Checkout via Shopier →');m.textContent=String(x&&x.message)==='kapali'?L('Sepet şu an kapalı; birazdan tekrar dene.','The cart is closed right now; try again shortly.'):L('Bir sorun oldu, tekrar dene. Sürerse satis@ugrakjournal.com','Something went wrong, please try again. If it continues: satis@ugrakjournal.com')})});
function ciz(pul){
 var t=S.reduce(function(a,k){return a+F[k]*adet(k)},0),n=S.reduce(function(a,k){return a+adet(k)},0);
 bar.querySelector('b').textContent=n+L(' defter · ',n>1?' journals · ':' journal · ')+tl(t);
 bar.querySelector('small').textContent=S.map(function(k){return AD[k]+(adet(k)>1?' ×'+adet(k):'')}).join(' · ')+L('  ·  düzenle','  ·  edit');
 bar.querySelector('a').href='#';
 bar.classList.toggle('on',S.length>0);if(typeof hepCiz==='function')hepCiz();if(pul){bar.classList.remove('pul');void bar.offsetWidth;bar.classList.add('pul')}
 document.querySelectorAll('[data-ugs]').forEach(function(e){var on=S.indexOf(e.getAttribute('data-ugs'))>=0;e.classList.toggle('ugs-on',on);
  var b=e.classList.contains('ugs-ekle')?e:e.querySelector('.ugs-ekle');if(b){b.classList.toggle('on',on);b.textContent=on?L('✓ Sepette','✓ In cart'):L('Sepete ekle','Add to cart')}
  if(e.tagName==='A'&&e.classList.contains('btn'))e.textContent=on?L('✓ Sepette','✓ In cart'):L('Sepete ekle','Add to cart')})}
/* ug-geri-2412: Shopier'den ödemeden dönülünce sepet durur; ödeme alınınca yalnız o siparişin defterleri çıkar */
function temizle(s){if(!s||!s.u)return;S=S.filter(function(k){return s.u.indexOf(k)<0});kaydet();delete s.u;try{localStorage.setItem('ug_son',JSON.stringify(s));localStorage.removeItem('ug_dm')}catch(e){}ciz(false);if(ort.classList.contains('on'))ac()}
function hepCiz(){document.querySelectorAll('button[data-ugs-hep]').forEach(function(b){var hep=b.getAttribute('data-ugs-hep').split(',').every(function(k){return S.indexOf(k)>=0});var n=b.getAttribute('data-ugs-hep').split(',').length;b.textContent=hep?'✓ '+n+' şehir defteri sepette':n+' şehir defterini birlikte seç'})}
function tog(k){var i=S.indexOf(k);if(i>=0)S.splice(i,1);else S.push(k);kaydet();ciz(i<0)}
// 1) Şehir kartları ve "Satın al" düğmeleri
document.querySelectorAll('a[href*=".ugrakjournal.com/satin-al"]').forEach(function(a){
 var k=anahtar(a.href);if(!k)return;
 if(a.classList.contains('nm')){a.href='#defterler';return}          // şehir atlası: kartlara götürsün
 a.setAttribute('data-ugs',k);
 if(a.classList.contains('city')){var go=a.querySelector('.go');if(go){var b=document.createElement('span');b.className='ugs-ekle';b.setAttribute('role','button');go.replaceWith(b)}}
 a.addEventListener('click',function(e){e.preventDefault();tog(k)})});
// 2) data-ugs-ekle düğmeleri (ör. ana sayfadaki Martı listesi)
document.querySelectorAll('button[data-ugs-hep]').forEach(function(b){b.addEventListener('click',function(e){e.preventDefault();var ek=0;b.getAttribute('data-ugs-hep').split(',').forEach(function(k){if(F[k]&&S.indexOf(k)<0){S.push(k);ek=1}});kaydet();ciz(ek)})});
document.querySelectorAll('button[data-ugs]').forEach(function(b){b.classList.add('ugs-ekle');b.addEventListener('click',function(e){e.preventDefault();tog(b.getAttribute('data-ugs'))})});
ciz(false);
function sonDurum(){var s=null;try{s=JSON.parse(localStorage.getItem('ug_son')||'null')}catch(e){}
 var don=/[?&]odeme=tamam\b/.test(location.search);
 if(don&&s&&s.t&&Date.now()-s.z<3*864e5){temizle(s);location.replace(ODEME+'tamam?t='+encodeURIComponent(s.t));return}
 if(don){var n=document.createElement('div');n.setAttribute('role','status');
  n.style.cssText='position:fixed;left:12px;right:12px;top:calc(10px + env(safe-area-inset-top));z-index:85;max-width:560px;margin:0 auto;background:#2f6b4f;color:#fff;border-radius:16px;padding:14px 44px 14px 18px;font:500 15.5px/1.45 "Hanken Grotesk",system-ui,sans-serif;box-shadow:0 10px 30px rgba(0,0,0,.25)';
  n.innerHTML='<b>✓ Siparişin için teşekkürler!</b><br>Kodun e-postana en geç 1 saat içinde gelir. Shopier\'in “ödemeniz onaylandı” e-postasında kod yazmaz; bu normal. Gelmezse satis@ugrakjournal.com\'a yaz.<button type="button" aria-label="Kapat" style="position:absolute;right:10px;top:8px;border:0;background:none;color:#fff;font-size:24px;cursor:pointer">×</button>';
  n.querySelector('button').onclick=function(){n.remove()};document.body.appendChild(n);return}
 if(!s||!s.t||Date.now()-s.z>3*864e5)return;
 fetch(ODEME+'api/sepet/durum?t='+encodeURIComponent(s.t)).then(function(r){return r.json()}).then(function(r){
  var kp=0;try{kp=sessionStorage.getItem('ug_bant')===s.t}catch(e){}
  if(!r||!r.ok||!r.paid)return;temizle(s);if(kp||document.getElementById('ugs-odendi'))return;function gor(){try{sessionStorage.setItem('ug_bant',s.t)}catch(e){}}
  var d=document.createElement('a');d.id='ugs-odendi';d.href=ODEME+'tamam?t='+encodeURIComponent(s.t);
  d.style.cssText='position:fixed;left:12px;right:12px;top:calc(10px + env(safe-area-inset-top));z-index:85;display:flex;align-items:center;justify-content:space-between;gap:10px;max-width:560px;margin:0 auto;background:#2f6b4f;color:#fff;border-radius:16px;padding:14px 48px 14px 18px;text-decoration:none;font:600 16px "Hanken Grotesk",system-ui,sans-serif;box-shadow:0 10px 30px rgba(0,0,0,.25)';
  d.innerHTML='<span>✓ Ödemen alındı, defterlerin hazır</span><b>Kodunu gör →</b><button type="button" aria-label="Kapat" style="position:absolute;right:6px;top:50%;transform:translateY(-50%);width:40px;height:40px;border:0;background:none;color:#fff;font-size:24px;cursor:pointer">×</button>';
  d.querySelector('button').onclick=function(e){e.preventDefault();e.stopPropagation();gor();d.remove()};
  document.body.appendChild(d)}).catch(function(){})}
sonDurum();
// Safari geri tuşu sayfayı dondurulmuş hâliyle açar: düğmeyi ve uyarıyı tazele, ödeme alındı mı bak
window.addEventListener('pageshow',function(e){var b=ort.querySelector('.ode');
 if(!b){if(e.persisted)location.reload();return}   // adet hatırlatması açıkken dönüldü: kartı baştan kur
 b.disabled=false;ort.querySelector('.m').textContent='';
 if(ort.classList.contains('on'))ac();if(e.persisted)sonDurum()});
/* ug-sepet-param-0212: ?sepet=<defter> ile gelen ziyaretçide o defter sepete eklenir ve sepet paneli açılır (ödeme yine kullanıcının onayıyla) */
try{var _sq=new URLSearchParams(location.search).get('sepet');if(_sq&&F[_sq]){if(S.indexOf(_sq)<0){S.push(_sq);kaydet()}ciz(false);setTimeout(ac,400)}}catch(e){}
fetch(ODEME+'api/sepet/urunler').then(function(r){return r.json()}).then(function(r){(r.urunler||[]).forEach(function(x){if(F[x.k]&&x.fiyat>0)F[x.k]=x.fiyat});ciz(false)}).catch(function(){});
})();
