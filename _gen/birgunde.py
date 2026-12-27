# "1 günde" rehber sayfaları üreticisi (19 Ara 2026).
# Kaynak metinler: /mnt/project-files/arama/<şehir>-bir-gunde/*-TR.md, *-EN.md (Aylin onaylı).
# Kabuk (head/header/footer) canlı Kapadokya sayfasından alınır; build.py ÇALIŞTIRILMAZ (canlıdan eski).
# Kullanım: python3 _gen/birgunde.py   (depo kökünden)
import re, json, html, os, sys

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARAMA = os.environ.get('ARAMA', '/mnt/project-files/arama')
SITE = 'https://ugrakjournal.com'
BUGUN = os.environ.get('BUGUN', '2026-12-19')
# İlk yayın ve son içerik değişikliği: sayfa yeniden üretilince tarihler kaymasın. Yazılmayan şehir BUGUN'ü alır.
ILK = {'amasra': '2026-12-20', 'safranbolu': '2026-12-21'}
SON = {'safranbolu': '2026-12-21', 'sinop': '2026-12-25', 'kapadokya': '2026-12-25', 'amasra': '2026-12-25', 'galata': '2026-12-25'}
# Satış yalnız App Store'dan (Aylin, 26 Ara): düğme metni /appstore.js içindeki LINK dolunca kendiliğinden değişir
APP = ('<a class="btn ghost" data-app data-acik="App Store\'dan indir" href="/uygulama/">Yakında App Store\'da</a>',
       '<a class="btn ghost" data-app data-acik="Download on the App Store" href="/en/app/">Coming soon to the App Store</a>')

SEHIR = {
 'galata': dict(ad=('Galata', 'Galata'), tr='/sehirler/galata/bir-gunde/', en='/en/cities/galata/one-day/',
   ugs='istanbul', sehir_sayfa=None, harita='galata-bir-gunde-harita.webp', hw=(1400, 1415),
   kardes=('sultanahmet', "Sultanahmet'te 1 gün", 'One day in Sultanahmet')),
 'kapadokya': dict(ad=('Kapadokya', 'Cappadocia'), tr='/sehirler/kapadokya/bir-gunde/', en='/en/cities/cappadocia/one-day/',
   ugs='kapadokya', sehir_sayfa=('/sehirler/kapadokya/', '/en/cities/cappadocia/'),
   harita=('kapadokya-bir-gunde-harita.webp', 'kapadokya-bir-gunde-harita-en.webp'), hw=(1400, 739), kardes=None),
 'sultanahmet': dict(ad=('Sultanahmet', 'Sultanahmet'), tr='/sehirler/sultanahmet/bir-gunde/', en='/en/cities/sultanahmet/one-day/',
   ugs=None, sehir_sayfa=None, harita='sultanahmet-bir-gunde-harita.webp', hw=(1000, 1325),
   kardes=('galata', "Galata'da 1 gün", 'One day in Galata')),
 'saraybosna': dict(ad=('Saraybosna', 'Sarajevo'), tr='/sehirler/saraybosna/bir-gunde/', en='/en/cities/sarajevo/one-day/',
   ugs=None, sehir_sayfa=None, harita='saraybosna-bir-gunde-harita.webp', hw=(1109, 781), kardes=None),
 'efes': dict(ad=('Efes', 'Ephesus'), tr='/sehirler/efes/bir-gunde/', en='/en/cities/ephesus/one-day/',
   ugs=None, sehir_sayfa=None, harita='efes-bir-gunde-harita.webp', hw=(1400, 933), kardes=None),
 'antalya': dict(ad=('Antalya', 'Antalya'), tr='/sehirler/antalya/bir-gunde/', en='/en/cities/antalya/one-day/',
   ugs=None, sehir_sayfa=None, harita='antalya-bir-gunde-harita.webp', hw=(1400, 1576), kardes=None),
 'pamukkale': dict(ad=('Pamukkale', 'Pamukkale'), tr='/sehirler/pamukkale/bir-gunde/', en='/en/cities/pamukkale/one-day/',
   ugs=None, sehir_sayfa=None, harita='pamukkale-bir-gunde-harita.webp', hw=(1400, 1915), kardes=None),
 'mardin': dict(ad=('Mardin', 'Mardin'), tr='/sehirler/mardin/bir-gunde/', en='/en/cities/mardin/one-day/',
   ugs=None, sehir_sayfa=None, harita='mardin-bir-gunde-harita.webp', hw=(1400, 480), kardes=None),
 'bursa': dict(ad=('Bursa', 'Bursa'), tr='/sehirler/bursa/bir-gunde/', en='/en/cities/bursa/one-day/',
   ugs=None, sehir_sayfa=None, harita='bursa-bir-gunde-harita.webp', hw=(1400, 617), kardes=None),
 'gaziantep': dict(ad=('Gaziantep', 'Gaziantep'), tr='/sehirler/gaziantep/bir-gunde/', en='/en/cities/gaziantep/one-day/',
   ugs=None, sehir_sayfa=None, harita='gaziantep-bir-gunde-harita.webp', hw=(1400, 950), kardes=None),
 'amasya': dict(ad=('Amasya', 'Amasya'), tr='/sehirler/amasya/bir-gunde/', en='/en/cities/amasya/one-day/',
   ugs=None, sehir_sayfa=None, harita='amasya-bir-gunde-harita.webp', hw=(1400, 1054), kardes=None),
 'bodrum': dict(ad=('Bodrum', 'Bodrum'), tr='/sehirler/bodrum/bir-gunde/', en='/en/cities/bodrum/one-day/',
   ugs=None, sehir_sayfa=None, harita='bodrum-bir-gunde-harita.webp', hw=(1400, 1107), kardes=None),
 'kas': dict(ad=('Kaş', 'Kaş'), tr='/sehirler/kas/bir-gunde/', en='/en/cities/kas/one-day/',
   ugs=None, sehir_sayfa=None, harita='kas-bir-gunde-harita.webp', hw=(1400, 1241), kardes=None),
 'alacati': dict(ad=('Alaçatı', 'Alaçatı'), tr='/sehirler/alacati/bir-gunde/', en='/en/cities/alacati/one-day/',
   ugs=None, sehir_sayfa=None, harita='alacati-bir-gunde-harita.webp', hw=(1400, 3383), kardes=None),
 'prag': dict(ad=('Prag', 'Prague'), tr='/sehirler/prag/bir-gunde/', en='/en/cities/prague/one-day/',
   ugs=None, sehir_sayfa=None, harita='prag-bir-gunde-harita.webp', hw=(1400, 540), kardes=None),
 'tiflis': dict(ad=('Tiflis', 'Tbilisi'), tr='/sehirler/tiflis/bir-gunde/', en='/en/cities/tbilisi/one-day/',
   ugs=None, sehir_sayfa=None, harita='tiflis-bir-gunde-harita.webp', hw=(1400, 1662), kardes=None),
 'edirne': dict(ad=('Edirne', 'Edirne'), tr='/sehirler/edirne/bir-gunde/', en='/en/cities/edirne/one-day/',
  ugs=None, sehir_sayfa=None, harita='edirne-bir-gunde-harita.webp', hw=(1400, 3239), kardes=None),
 'sinop': dict(ad=('Sinop', 'Sinop'), tr='/sehirler/sinop/bir-gunde/', en='/en/cities/sinop/one-day/',
   ugs='sinop', sehir_sayfa=('/sehirler/sinop/', '/en/cities/sinop/'),
   harita='sinop-bir-gunde-harita-2.webp', hw=(1400, 473), kardes=None),
 'amasra': dict(ad=('Amasra', 'Amasra'), tr='/sehirler/amasra/bir-gunde/', en='/en/cities/amasra/one-day/',
   ugs='amasra', sehir_sayfa=('/sehirler/amasra/', '/en/cities/amasra/'),
   harita='amasra-bir-gunde-harita.webp', hw=(1400, 1592), kardes=None),
 'safranbolu': dict(ad=('Safranbolu', 'Safranbolu'), tr='/sehirler/safranbolu/bir-gunde/', en='/en/cities/safranbolu/one-day/',
   ugs='safranbolu', sehir_sayfa=('/sehirler/safranbolu/', '/en/cities/safranbolu/'),
   harita=('safranbolu-bir-gunde-harita.webp', 'safranbolu-bir-gunde-harita-en.webp'), hw=(1400, 1083), kardes=None),
}
# Duraktan bir sonrakine yürüme (m). Galata: uygulamanın rota/yol.json'u; Sultanahmet: rota çizgisinden, 3,74 km'ye ölçekli;
# Sinop: OSM yaya ağı (3,5 km); Saraybosna: OSM yaya ağı (rota-olc.py v2 sırası, 2,59 km). Kapadokya: mesafe verilmez (metin kuralı).
MESAFE = {}

def esc(s): return html.escape(s, quote=True)

def satir_ici(s, dene=None):
    s = esc(s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'(?<![\w*])\*(?!\s)(.+?)\*(?!\w)', r'<em>\1</em>', s)
    def lnk(m):
        t, u = m.group(1), html.unescape(m.group(2))
        dis = u.startswith('http') and 'ugrakjournal.com' not in u
        return '<a href="%s"%s>%s</a>' % (esc(u), ' rel="noopener"' if dis else '', t)
    s = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', lnk, s)
    return s

def dene_url(u):
    u = html.unescape(u.strip())
    return u if u.startswith('http') else 'https://' + u

def oku(sehir, dil):
    yol = '%s/%s-bir-gunde/%s-bir-gunde-%s.md' % (ARAMA, sehir, sehir, 'TR' if dil == 'tr' else 'EN')
    return open(yol, encoding='utf-8').read()

def bas(md):
    m = re.match(r'\s*<!--(.*?)-->', md, re.S)
    meta = m.group(1) if m else ''
    title = re.search(r'^title:\s*(.+)$', meta, re.M).group(1).strip()
    desc = re.search(r'^meta description[^:]*:\s*(.+)$', meta, re.M).group(1).strip()
    md = md[m.end():] if m else md
    md = re.sub(r'<!--.*?-->', '', md, flags=re.S)
    return title, desc, md

def ayir(md):
    # bölümler: ('h1',..), ('h2',..), ('p',..), ('table',[..]), ('ul',[..]), ('blank')
    out = []; satirlar = md.split('\n'); i = 0
    while i < len(satirlar):
        L = satirlar[i].rstrip()
        if not L.strip(): i += 1; continue
        if L.startswith('# '): out.append(('h1', L[2:].strip())); i += 1; continue
        if L.startswith('## '): out.append(('h2', L[3:].strip())); i += 1; continue
        if L.startswith('|'):
            t = []
            while i < len(satirlar) and satirlar[i].startswith('|'):
                c = [x.strip() for x in satirlar[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r':?-{2,}:?', x) or x == '' for x in c): t.append(c)
                i += 1
            out.append(('table', t)); continue
        if L.startswith('- '):
            u = []
            while i < len(satirlar) and satirlar[i].startswith('- '):
                u.append(satirlar[i][2:].strip()); i += 1
            out.append(('ul', u)); continue
        p = [L]; i += 1
        while i < len(satirlar) and satirlar[i].strip() and not re.match(r'(#|\||- )', satirlar[i]):
            p.append(satirlar[i].rstrip()); i += 1
        out.append(('p', p))
    return out

def sayfa(sehir, dil):
    C = SEHIR[sehir]; en = dil == 'en'
    title, desc, md = bas(oku(sehir, dil))
    B = ayir(md)
    yol = C['en'] if en else C['tr']; esyol = C['tr'] if en else C['en']
    ad = C['ad'][1 if en else 0]
    harita = C['harita'][1 if en else 0] if isinstance(C['harita'], tuple) else C['harita']
    # ilk deneme linki
    dene = None
    for t, v in B:
        if t == 'p':
            m = re.search(r'→\s*(defter\.ugrakjournal\.com/\S+?)\]', ' '.join(v))
            if m: dene = dene_url(m.group(1)); break
    govde = []; h1 = ''; alt = ''; lede = []; guncel = ''; ust_dene = ''
    duraklar = []; sss = []; bolum = None; gecti_h2 = False
    stopno = 0
    for t, v in B:
        if t == 'h1': h1 = v; continue
        if t == 'h2':
            gecti_h2 = True; bolum = v
            sid = slug(v)
            if re.match(r'^(\d+ durak|(The )?\d+ stops)', v): sid = 'duraklar' if not en else 'stops'
            if re.match(r'^(Sık sorulanlar|Frequently asked|FAQ$)', v): sid = 'sss' if not en else 'faq'; govde.append('<h2 id="%s">%s</h2><div class="faq">' % (sid, satir_ici(v))); continue
            if govde and govde[-1] == '__faq_acik': pass
            kapat_faq(govde)
            govde.append('<h2 id="%s">%s</h2>' % (sid, satir_ici(v))); continue
        if not gecti_h2:
            if t == 'p':
                s = ' '.join(v)
                if re.match(r'^\*\*[^*]+\*\*$', s) and not alt: alt = s.strip('*'); continue
                if s.startswith('Son kontrol') or s.startswith('Last checked'):
                    guncel = satir_ici(s); continue
                m = re.search(r'\[([^\]→]+)→\s*(\S+)\]', s)
                if m:
                    ek = (s[:m.start()] + ' ' + s[m.end():]).strip().strip('·').strip()
                    ust_dene = bant(m.group(1).strip(), dene_url(m.group(2)), en, ek=ek, anahtar=(sehir, dil))
                    continue
                lede.append(satir_ici(s)); continue
            continue
        if t == 'table':
            govde.append('<dl class="kb">' + ''.join('<dt>%s</dt><dd>%s</dd>' % (satir_ici(r[0]), satir_ici(r[1] if len(r) > 1 else '')) for r in v if r[0]) + '</dl>')
            continue
        if t == 'ul':
            tarih = all(re.match(r'^\*\*[^*]+\*\*', x) for x in v)
            if tarih:
                govde.append('<ol class="tl">' + ''.join('<li><b>%s</b>%s</li>' % (esc(re.match(r'^\*\*([^*]+)\*\*', x).group(1)), satir_ici(re.sub(r'^\*\*[^*]+\*\*\s*', '', x))) for x in v) + '</ol>')
            else:
                govde.append('<ul class="kaynaklar">' + ''.join('<li>%s</li>' % satir_ici(x) for x in v) + '</ul>')
            continue
        # paragraf
        s = ' '.join(v)
        if re.match(r'^\[(HARİTA|MAP)\b', s):
            not_ = re.sub(r'^\[[^\]]*\]\s*', '', s).strip()
            govde.append(harita_fig(harita, C['hw'], ad, en, sehir, not_)); continue
        m = re.match(r'^\*\*(\d+)\.\s+(.+?)\*\*\s*(.*)$', s, re.S)
        if m and bolum and re.match(r'^(\d+ durak|(The )?\d+ stops)', bolum):
            n = int(m.group(1)); ad_d = m.group(2).rstrip('.'); metin = m.group(3)
            duraklar.append((n, ad_d, metin))
            mes = MESAFE.get(sehir, [])
            alt_s = ''
            if n - 1 < len(mes) and mes[n - 1]:
                alt_s = '<p class="sonraki">%s</p>' % (('Sonraki durağa yaklaşık %s yürüyüş' if not en else 'About %s on foot to the next stop') % metre(mes[n - 1], en))
            govde.append('<section class="durak" id="durak-%d"><h3><span class="no">%d</span>%s</h3><p>%s</p>%s</section>' % (n, n, satir_ici(ad_d), satir_ici(metin), alt_s))
            continue
        m = re.match(r'^\*\*(.+?\?)\*\*\s*(.*)$', s, re.S)
        if m and bolum and re.match(r'^(Sık sorulanlar|Frequently asked|FAQ$)', bolum):
            sss.append((m.group(1), m.group(2)))
            govde.append('<details><summary>%s</summary><p>%s</p></details>' % (satir_ici(m.group(1)), satir_ici(m.group(2))))
            continue
        if re.match(r'^\[', s):
            govde.append(cta_satiri(s, dene, C, en)); continue
        govde.append('<p>%s</p>' % satir_ici(s))
    kapat_faq(govde)
    govde = [g for g in govde if g != '__faq_acik']
    return dict(title=title, desc=desc, h1=h1, alt=alt, lede=lede, guncel=guncel, ust_dene=ust_dene,
                govde=govde, duraklar=duraklar, sss=sss, yol=yol, esyol=esyol, ad=ad, harita=harita, dene=dene)

def kapat_faq(g):
    # FAQ div'i bir sonraki h2'den önce kapatılır
    acik = 0
    for x in g:
        if x.startswith('<h2') and 'class="faq"' in x: acik += 1
        if x == '</div><!--faq-->': acik -= 1
    if acik > 0: g.append('</div><!--faq-->')

def metre(m, en):
    if m >= 1000:
        v = ('%.1f' % (m / 1000)); return (v.replace('.', ',') + ' km') if not en else v + ' km'
    r = int(round(m / 10.0) * 10) if m >= 100 else int(round(m / 5.0) * 5)
    return '%d m' % r

def slug(s):
    tr = str.maketrans('çğıöşüâîûÇĞİÖŞÜ', 'cgiosuaiuCGIOSU')
    return re.sub(r'[^a-z0-9]+', '-', s.translate(tr).lower()).strip('-')[:40]

BANT = {
 ('galata','tr'): ('Ücretsiz deneme', 'Galata defterini ücretsiz dene', ''),
 ('galata','en'): ('Free trial', 'Try the Galata journal free', ''),
 ('kapadokya','tr'): ('Ücretsiz deneme', 'Kapadokya defterini ücretsiz dene', ''),
 ('kapadokya','en'): ('Free trial', 'Try the Cappadocia journal free', ''),
 ('sultanahmet','tr'): ('Sultanahmet defteri yakında', 'Bu arada Galata defterini ücretsiz dene', None),
 ('sultanahmet','en'): ('Sultanahmet journal coming soon', 'Meanwhile, try the Galata journal free', None),
 ('saraybosna','tr'): ('Saraybosna defteri yakında', 'Bu arada bir Uğrak defterini ücretsiz dene: Galata, İstanbul', None),
 ('saraybosna','en'): ('Sarajevo journal coming soon', 'Meanwhile, try an Uğrak journal free: Galata, Istanbul', None),
 ('sinop','tr'): ('Ücretsiz deneme', 'Sinop defterini ücretsiz dene', ''),
 ('sinop','en'): ('Free trial', 'Try the Sinop journal free', ''),
}
def bant(metin, url, en, ek='', anahtar=None):
    if anahtar in BANT:
        u, g, e = BANT[anahtar]
        return ('<a class="dene-bant" href="%s"><span><span class="db-u">%s</span>%s</span><span aria-hidden="true" class="db-o">→</span></a>'
                % (esc(url), esc(u), esc(g)))
    return bant_eski(metin, url, en, ek)
def bant_eski(metin, url, en, ek=''):
    ust = 'Ücretsiz deneme' if not en else 'Free trial'
    m = re.match(r'^(Ücretsiz dene|Try it free)\s*:\s*(.*)$', metin)
    govde = m.group(2) if m else metin
    s = ('<a class="dene-bant" href="%s"><span><span class="db-u">%s</span>%s</span><span aria-hidden="true" class="db-o">→</span></a>'
         % (esc(url), ust, esc(govde)))
    if ek: s += '<p class="yakinda">%s</p>' % satir_ici(ek)
    return s

def cta_satiri(s, dene, C, en):
    parcalar = []
    for m in re.finditer(r'\[([^\]]+)\](\(([^)]+)\))?', s):
        t, u = m.group(1), m.group(3)
        if u:
            parcalar.append('<a class="btn ghost" href="%s">%s</a>' % (esc(u), esc(t))); continue
        mm = re.match(r'^(.+?)\s*→\s*(\S+)$', t)
        if mm:
            parcalar.append('<a class="btn" href="%s">%s</a>' % (esc(dene_url(mm.group(2))), esc(mm.group(1)))); continue
        if re.match(r'^(Sepete ekle|Add to basket|.+ defterini al\b|Get the .+ Journal\b)', t):
            if C['ugs']: parcalar.append(APP[1 if en else 0])
            continue
        parcalar.append('<a class="btn" href="%s">%s</a>' % (esc(dene), esc(t)))
    return '<div class="quick">%s</div>' % ''.join(parcalar)

def harita_fig(img, hw, ad, en, sehir, not_=''):
    alt = ('%s yürüyüş rotası haritası, numaralı duraklarla' % ad) if not en else ('Map of the %s walking route with numbered stops' % ad)
    if sehir == 'kapadokya':
        alt = 'Göreme ve Uçhisar arasındaki gezi planı haritası, numaralı duraklarla' if not en else 'Map of the Göreme–Uçhisar day plan with numbered stops'
    if sehir == 'sinop':
        alt = 'Sinop merkezi haritası, 9 numaralı durakla; Hamsilos ve İnceburun batıda' if not en else 'Map of central Sinop with 9 numbered stops; Hamsilos and İnceburun lie to the west'
    if sehir == 'amasra':
        alt = 'Amasra merkezi haritası, 9 numaralı durakla; Kuşkayası ve Bakacak merkezin dışında' if not en else 'Map of central Amasra with 9 numbered stops; Kuşkayası and Bakacak lie outside the centre'
    if sehir == 'safranbolu':
        alt = 'Safranbolu Çarşı haritası, 9 numaralı durakla; İncekaya Su Kemeri kuzeyde' if not en else 'Map of the Safranbolu Çarşı with 9 numbered stops; the İncekaya Aqueduct lies to the north'
    atif = '© OpenStreetMap katkıda bulunanlar (ODbL)' if not en else '© OpenStreetMap contributors (ODbL)'
    if sehir == 'kapadokya':
        atif = ('geoBoundaries (CC BY 4.0) · ' if True else '') + atif
    if not_:
        atif = satir_ici(not_.rstrip('.'))
    return ('<figure class="rota-harita%s"><img src="/sehirler/img/%s" alt="%s" width="%d" height="%d" loading="lazy">'
            '<figcaption>%s · <a href="#%s">%s</a></figcaption></figure>'
            % (' uzun' if hw[1] > 2 * hw[0] else '', img, esc(alt), hw[0], hw[1], atif, 'duraklar' if not en else 'stops', 'Duraklara geç' if not en else 'Jump to the stops'))

CSS = '''<style>
.bg-ust{max-width:760px}
.bg-ust h1{margin-top:10px}
.bg-alt{font:italic 400 clamp(19px,2vw,23px)/1.4 var(--serif);color:var(--deri);margin:10px 0 0}
.dene-bant{display:flex;align-items:center;justify-content:space-between;gap:12px;background:var(--deri);color:var(--krem);border-radius:14px;padding:14px 18px;margin:20px 0 6px;text-decoration:none;font:600 16px/1.35 var(--sans)}
.dene-bant .db-u{display:block;font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:#E9C27A}
.dene-bant .db-o{font-size:22px}
.yakinda{font-size:14.5px;color:var(--mut);margin:4px 0 0}
.bg{max-width:760px}
.bg h2{margin-top:46px}
.kb{display:grid;grid-template-columns:minmax(120px,190px) 1fr;gap:0;background:var(--kagit);border:1px solid var(--cizgi);border-radius:18px;padding:6px 20px;margin:0}
.kb dt{font:600 12px/1.3 var(--sans);letter-spacing:.1em;text-transform:uppercase;color:var(--kiremit);padding:13px 12px 13px 0;border-top:1px solid var(--cizgi)}
.kb dd{margin:0;padding:11px 0;border-top:1px solid var(--cizgi);font-size:15.5px;line-height:1.5}
.kb dt:first-of-type,.kb dd:first-of-type{border-top:0}
@media(max-width:620px){.kb{grid-template-columns:1fr}.kb dd{border-top:0;padding-top:0}}
.rota-harita{margin:26px 0 0;background:var(--kagit);border:1px solid var(--cizgi);border-radius:20px;overflow:hidden}
.rota-harita.uzun{max-width:460px;margin-left:auto;margin-right:auto}
.rota-harita img{width:100%;height:auto;display:block}
.rota-harita figcaption{font-size:13px;color:var(--mut);padding:8px 14px}
.durak{padding:18px 0;border-top:1px solid var(--cizgi);scroll-margin-top:90px}
.durak:first-of-type{border-top:0}
.durak h3{display:flex;align-items:center;gap:12px;margin:0 0 6px;font:500 22px/1.3 var(--serif);color:var(--grav)}
.durak .no{flex:none;display:inline-grid;place-items:center;width:32px;height:32px;border-radius:50%;background:var(--kiremit);color:var(--krem);font:700 15px/1 var(--sans)}
.durak p{margin:0;font-size:16.5px}
.durak .sonraki{margin-top:8px;font-size:14px;color:var(--mut)}
.bg .kaynaklar{font-size:15px;padding-left:18px}
.bg .quick{margin-top:18px}
.bg .faq{margin-top:4px}
.kardes{margin-top:46px;padding:20px 22px;background:var(--kagit);border:1px solid var(--cizgi);border-radius:18px}
.kardes a{font:500 20px/1.3 var(--serif);color:var(--deri)}
</style>'''

def kabuk(dil):
    yol = 'en/cities/cappadocia/index.html' if dil == 'en' else 'sehirler/kapadokya/index.html'
    s = open(os.path.join(KOK, yol), encoding='utf-8').read()
    i = s.find('</head>'); j = s.find('<main'); k = s.find('</main>')
    ust = s[i + len('</head>'):j]
    ust = re.sub(r'<a class="tstrip[^>]*>.*?</a>', '', ust, flags=re.S)  # eski kampanya şeridi
    alt = s[k + len('</main>'):]
    f = alt.find('</footer>') + len('</footer>')
    footer = alt[:f]
    if dil == 'en':
        footer = footer.replace('Interactive city journals for Turkey, made in Sinop.', 'Interactive city journals, made in Sinop.')
    return ust, footer

def jsonld(P, sehir, dil):
    C = SEHIR[sehir]; en = dil == 'en'; url = SITE + P['yol']
    org = {"@type": "Organization", "@id": SITE + "/#org", "name": "Uğrak Journal", "alternateName": "Uğrak", "url": SITE + "/",
           "logo": SITE + "/logo-kiremit.png", "email": "info@ugrakjournal.com",
           "sameAs": ["https://instagram.com/ugrakjournal", "https://www.youtube.com/@ugrakjournal"]}
    def ilk_cumle(t):
        t = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', t); t = re.sub(r'\*+', '', t)
        return t[:300]
    dest = {"@type": "TouristDestination", "name": P['ad'],
            "includesAttraction": [{"@type": "TouristAttraction", "name": re.sub(r'\*+', '', a), "description": ilk_cumle(m),
                                    "url": url + '#durak-%d' % n} for n, a, m in P['duraklar']]}
    art = {"@type": "Article", "@id": url + "#article", "headline": P['title'].replace(' · Uğrak', ''), "description": P['desc'],
           "inLanguage": dil, "datePublished": ILK.get(sehir, BUGUN), "dateModified": SON.get(sehir, BUGUN), "url": url,
           "image": SITE + "/sehirler/img/" + P['harita'],
           "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"}, "about": dest}
    faq = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', a).replace('**', '')}} for q, a in P['sss']]}
    br = [("Uğrak", SITE + ("/en/" if en else "/")), ("Cities" if en else "Şehirler", SITE + ("/en/" if en else "/sehirler/"))]
    if C['sehir_sayfa']: br.append((P['ad'], SITE + C['sehir_sayfa'][1 if en else 0]))
    else: br.append((P['ad'], None))
    br.append(("One day" if en else "1 günde", url))
    bl = {"@type": "BreadcrumbList", "itemListElement": [dict({"@type": "ListItem", "position": i + 1, "name": n}, **({"item": u} if u else {})) for i, (n, u) in enumerate(br)]}
    g = [org, art] + ([faq] if P['sss'] else []) + [bl]
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False) + '</script>'

def yaz(sehir, dil):
    C = SEHIR[sehir]; en = dil == 'en'
    P = sayfa(sehir, dil)
    ust, footer = kabuk(dil)
    # dil düğmesi
    ust = re.sub(r'<a class="lang" href="[^"]*"', '<a class="lang" href="%s"' % P['esyol'], ust)
    trurl = SITE + C['tr']; enurl = SITE + C['en']; url = SITE + P['yol']
    og = SITE + '/sehirler/img/' + P['harita']
    head = ('<!doctype html>\n<html lang="%s">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            '<title>%s</title>\n<meta name="description" content="%s">\n'
            '<link rel="canonical" href="%s"><link rel="alternate" hreflang="tr" href="%s"><link rel="alternate" hreflang="en" href="%s"><link rel="alternate" hreflang="x-default" href="%s">\n'
            '<meta property="og:type" content="article"><meta property="og:url" content="%s"><meta property="og:title" content="%s">\n'
            '<meta property="og:description" content="%s"><meta property="og:image" content="%s"><meta property="og:locale" content="%s">\n'
            '<meta name="theme-color" content="#5E2318">\n<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,300..600;1,6..72,300..500&family=Hanken+Grotesk:wght@400;500;600;700&display=swap">\n'
            '<link rel="stylesheet" href="/site.css?v=7">\n%s\n%s\n</head>'
            % (dil, esc(P['title']), esc(P['desc']), url, trurl, enurl, trurl, url, esc(P['title']), esc(P['desc']), og,
               'en_GB' if en else 'tr_TR', CSS, jsonld(P, sehir, dil)))
    if en:
        crumb = '<a href="/en/">Uğrak</a> / <a href="/en/">Cities</a> / '
        crumb += ('<a href="%s">%s</a>' % (C['sehir_sayfa'][1], esc(P['ad']))) if C['sehir_sayfa'] else esc(P['ad'])
        crumb += ' / One day'
    else:
        crumb = '<a href="/">Uğrak</a> / <a href="/sehirler/">Şehirler</a> / '
        crumb += ('<a href="%s">%s</a>' % (C['sehir_sayfa'][0], esc(P['ad']))) if C['sehir_sayfa'] else esc(P['ad'])
        crumb += ' / 1 günde'
    kardes = ''
    if C['kardes']:
        k = SEHIR[C['kardes'][0]]
        kardes = ('<div class="kardes"><span class="eyebrow">%s</span><a href="%s">%s →</a></div>'
                  % ('İki günlük İstanbul' if not en else 'Two days in Istanbul', k['en'] if en else k['tr'], C['kardes'][2 if en else 1]))
    sehir_l = ''
    if C['sehir_sayfa']:
        sehir_l = '<div class="kardes"><span class="eyebrow">%s</span><a href="%s">%s →</a></div>' % (
            'Daha fazlası' if not en else 'More', C['sehir_sayfa'][1 if en else 0],
            ('%s gezi rehberi' % P['ad']) if not en else ('%s travel guide' % P['ad']))
    main = ('<main><div class="wrap">\n<p class="crumb">%s</p>\n<div class="bg-ust"><span class="eyebrow">%s</span><h1>%s</h1>'
            '<p class="bg-alt">%s</p>%s%s<p class="updated">%s</p></div>\n<div class="bg">\n%s\n%s%s\n</div></div></main>'
            % (crumb, 'Gezi planı · 1 günde' if not en else 'Day plan · one day', satir_ici(P['h1']), satir_ici(P['alt']),
               P['ust_dene'], ''.join('<p class="lede">%s</p>' % l for l in P['lede']), P['guncel'],
               '\n'.join(P['govde']), kardes, sehir_l))
    scripts = '\n<script src="/appstore.js?v=1" defer></script>\n<script src="/k.js?v=3" defer></script>\n</body>\n</html>\n'
    out = head + ust + main + '\n' + footer + scripts
    hedef = os.path.join(KOK, P['yol'].strip('/'), 'index.html')
    os.makedirs(os.path.dirname(hedef), exist_ok=True)
    open(hedef, 'w', encoding='utf-8').write(out)
    return hedef, P

if __name__ == '__main__':
    mf = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'birgunde-mesafe.json')
    if os.path.exists(mf): MESAFE.update(json.load(open(mf)))
    for s in (sys.argv[1:] or SEHIR):
        for d in ('tr', 'en'):
            h, P = yaz(s, d)
            print(h, len(P['duraklar']), 'durak', len(P['sss']), 'soru')
