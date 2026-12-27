#!/usr/bin/env python3
"""'1 günde' sayfalarının haritası, yürüyüş izi ve gravürü (Uğrak tasarım dili, 27 Ara 2026).
Girdi: birgunde-rota.json (defterlerin doğrulanmış durakları ve gerçek yaya yolu), OpenStreetMap.
Çıktı: sehirler/img/<şehir>-yuruyus.webp (harita) ve birgunde-cizim.json (iz çizgisi, harita ölçüsü).
Kullanım: python3 _gen/birgunde_harita.py [şehir ...]"""
import sys, os, json, math, time, urllib.request, urllib.error, xml.etree.ElementTree as ET
from PIL import Image, ImageDraw, ImageFont, ImageChops, ImageFilter
B = os.path.dirname(os.path.abspath(__file__)); IMG = os.path.join(B, '..', 'sehirler', 'img')
ONB = os.environ.get('OSM_ONBELLEK', '/tmp/w/osm'); YAZI = os.environ.get('YAZI', '/tmp/w/bg/')
ROTA = json.load(open(B + '/birgunde-rota.json'))
AYAR = json.load(open(B + '/birgunde-harita-ayar.json')) if os.path.exists(B + '/birgunde-harita-ayar.json') else {}
KREM, BORDO, MUR, CIZ, KEN, BINA, BKEN = '#F6EDDC', '#5E2318', '#231A16', '#C9BBA3', '#B9A98F', '#EADFCB', '#C9BBA3'
MY = 110540
KAL = {'motorway': 11, 'trunk': 11, 'primary': 10, 'secondary': 9, 'tertiary': 8, 'residential': 6, 'unclassified': 6, 'living_street': 5.5, 'pedestrian': 7, 'service': 3.6, 'footway': 2.6, 'path': 2.2, 'steps': 3, 'track': 3}

def oku(b, slug):
    N, Y, R = {}, {}, {}
    def dosya(f):
        r = ET.parse(f).getroot(); et = lambda e: {t.get('k'): t.get('v') for t in e.findall('tag')}
        for n in r.iter('node'): N[n.get('id')] = (float(n.get('lat')), float(n.get('lon')))
        for w in r.iter('way'): Y[w.get('id')] = (et(w), [d.get('ref') for d in w.findall('nd')])
        for l in r.iter('relation'): R[l.get('id')] = (et(l), [(k.get('ref'), k.get('role')) for k in l.findall('member') if k.get('type') == 'way'])
    def indir(b, der=0):
        f = f'{ONB}/bg-{slug}-' + '_'.join(f'{x:.4f}' for x in b) + '.osm'
        if os.path.exists(f + '.bol'): bol = True
        else:
            bol = False
            if not os.path.exists(f):
                try:
                    q = urllib.request.Request('https://api.openstreetmap.org/api/0.6/map?bbox=' + ','.join(f'{x:.6f}' for x in b), headers={'User-Agent': 'harita-cizim/1.0'})
                    open(f, 'wb').write(urllib.request.urlopen(q, timeout=120).read()); time.sleep(.5)
                except urllib.error.HTTPError as e:
                    if e.code != 400 or der > 4: raise
                    open(f + '.bol', 'w').close(); bol = True
        if bol:
            x, y = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
            for k in ((b[0], b[1], x, y), (x, b[1], b[2], y), (b[0], y, x, b[3]), (x, y, b[2], b[3])): indir(k, der + 1)
        else: dosya(f)
    indir(b)
    for rid in AYAR.get(slug, {}).get('iliski', []):          # karenin dışına taşan nehir: ilişkinin tamamı
        f = f'{ONB}/ek-{slug}-{rid}.osm'
        if not os.path.exists(f):
            q = urllib.request.Request(f'https://api.openstreetmap.org/api/0.6/relation/{rid}/full', headers={'User-Agent': 'harita-cizim/1.0'})
            open(f, 'wb').write(urllib.request.urlopen(q, timeout=120).read())
        dosya(f)
    return N, Y, R

def yazi(m, boy):                                             # Libre Franklin iki parça: Türkçe harfler ek dosyada
    F = [ImageFont.truetype(YAZI + n, boy) for n in ('fr.ttf', 'fr-ek.ttf')]; f = lambda c: F[c in 'İĞğŞş']
    k = Image.new('L', (round(sum(f(c).getlength(c) for c in m)) + 20, round(boy * 1.5)), 0); d = ImageDraw.Draw(k); x = 10
    for c in m: d.text((x, boy * 1.1), c, font=f(c), fill=255, anchor='ls'); x += f(c).getlength(c)
    return k

def dik(L):                                                   # açık çizgileri uç uca ekle
    s = [list(w) for w in L if len(w) > 1]; o = []
    while s:
        c = s.pop(0); d = True
        while d and c[0] != c[-1]:
            d = False
            for i, x in enumerate(s):
                if x[0] == c[-1]: c += x[1:]
                elif x[-1] == c[-1]: c += x[::-1][1:]
                elif x[-1] == c[0]: c = x + c[1:]
                elif x[0] == c[0]: c = x[::-1] + c[1:]
                else: continue
                s.pop(i); d = True; break
        o.append(c)
    return o

def ciz(slug):
    A = AYAR.get(slug, {}); V = ROTA[slug]; D = [d for d in V['durak'] if d]
    P0 = D + [p for l in V['yol'] if l for p in l['p']]
    LA = sum(p[0] for p in P0) / len(P0); LO = sum(p[1] for p in P0) / len(P0); MX = math.cos(math.radians(LA)) * 111320
    th = math.radians(A.get('don', 0)); co, si = math.cos(th), math.sin(th)      # don: harita saat yönünün tersine kaç derece döner
    mt = lambda p: ((p[1] - LO) * MX * co - (p[0] - LA) * MY * si, (p[1] - LO) * MX * si + (p[0] - LA) * MY * co)
    q = [mt(p) for p in P0]; X, Y_ = [a for a, _ in q], [c for _, c in q]
    bw, bh = max(X) - min(X), max(Y_) - min(Y_); pay = max(90, .13 * max(bw, bh)); w, h = bw + 2 * pay, bh + 2 * pay
    w = max(w, h * .66); h = max(h, w / 1.6); x0, y1 = (max(X) + min(X)) / 2 - w / 2, (max(Y_) + min(Y_)) / 2 + h / 2
    ko = [(x0 + i * w, y1 - j * h) for i in (0, 1) for j in (0, 1)]; ge = [(LO + (x * co + y * si) / MX, LA + (y * co - x * si) / MY) for x, y in ko]
    b = (min(g[0] for g in ge), min(g[1] for g in ge), max(g[0] for g in ge), max(g[1] for g in ge))
    N, Y, R = oku(b, slug); W = 1500; S = 2; WS = W * S; HS = round(WS * h / w); olc = WS / w      # piksel / metre
    px = lambda p: (lambda q: ((q[0] - x0) * olc, (y1 - q[1]) * olc))(mt(p))
    P = lambda r: [px(N[i]) for i in r if i in N]
    im = Image.new('RGB', (WS, HS), KREM); d = ImageDraw.Draw(im); su = Image.new('L', (WS, HS), 0); sd = ImageDraw.Draw(su)
    # deniz: kıyı çizgisinin sağı
    kiy = [r for t, r in Y.values() if t.get('natural') == 'coastline']
    if kiy:
        k = 4; ys = Image.new('L', (WS // k, HS // k), 0); kd = ImageDraw.Draw(ys); kp = lambda r: [(x / k, y / k) for x, y in P(r)]
        for q in kiy:
            if len(kp(q)) > 1: kd.line(kp(q), fill=255, width=2)
        oy, no = {}, 1
        for q in kiy:
            p = kp(q)
            for a, c in zip(p, p[1:]):
                L = math.hypot(c[0] - a[0], c[1] - a[1])
                if L < 2: continue
                for yon in (1, -1):
                    x = int((a[0] + c[0]) / 2 - yon * (c[1] - a[1]) / L * 4); y = int((a[1] + c[1]) / 2 + yon * (c[0] - a[0]) / L * 4)
                    if not (0 <= x < WS // k and 0 <= y < HS // k) or ys.getpixel((x, y)) == 255: continue
                    if ys.getpixel((x, y)) == 0:
                        if no > 250: continue
                        ImageDraw.floodfill(ys, (x, y), no); no += 1
                    v = ys.getpixel((x, y)); oy[v] = oy.get(v, 0) + yon * L
        deniz = {v for v, s in oy.items() if s > 0}
        su.paste(ys.point(lambda v: 255 if v in deniz or v == 255 else 0).resize((WS, HS), Image.BILINEAR).point(lambda v: 255 if v > 127 else 0))
    kenarlar = [P(q) for q in dik(kiy)]
    buyuk = lambda q: abs(sum(a[0] * c[1] - c[0] * a[1] for a, c in zip(q, q[1:]))) / 2 > 700 * olc * olc      # süs havuzu ve şadırvan çizilmez
    def alan(tst):
        for t, r in Y.values():
            if tst(t) and len(P(r)) > 3 and r[0] == r[-1] and buyuk(P(r)): sd.polygon(P(r), fill=255)
        for t, u in R.values():
            if tst(t):
                for rol, rk in (('outer', 255), ('inner', 0)):
                    for q in dik([Y[i][1] for i, ro in u if ro == rol and i in Y]):
                        if q[0] == q[-1] and len(P(q)) > 2: sd.polygon(P(q), fill=rk)
    alan(lambda t: (t.get('natural') == 'water' or t.get('waterway') == 'riverbank') and t.get('intermittent') != 'yes')
    for t, r in Y.values():                                   # alanı çizilmemiş nehir: kendi genişliğinde bant
        if t.get('waterway') in ('river', 'canal') and t.get('tunnel') not in ('yes', 'culvert') and len(P(r)) > 1: sd.line(P(r), fill=255, width=max(10, round(A.get('nehir', 9) * olc)), joint='curve')
    ta = Image.new('L', (WS, HS), 0); td = ImageDraw.Draw(ta)
    for j, y in enumerate(range(0, HS, 24)):
        for x in range(0, WS, 92): td.line([(x, y), (x + 60, y)], fill=255, width=4)
    im.paste('#BBAA8E', (0, 0), ImageChops.multiply(ta, su))
    g = lambda k: max(2, round(k * min(olc, 5.2) * (1 if olc > 1.6 else 1.25)))
    yl = sorted([(t, P(r)) for t, r in Y.values() if t.get('highway') in KAL and t.get('tunnel') != 'yes' and t.get('area') != 'yes' and t.get('footway') not in ('sidewalk', 'crossing') and not (olc < 1.6 and t['highway'] in ('footway', 'path', 'steps', 'service', 'track'))], key=lambda q: KAL[q[0]['highway']])
    im.paste(MUR, (0, 0), ImageChops.subtract(su.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MaxFilter(3)), su) if not kiy else Image.new('L', (WS, HS), 0))
    if kiy:                                                   # kıyı çizgisi ayrıca çizilir; burada yalnız iç sular
        ic = Image.new('L', (WS, HS), 0); ic.paste(su); im.paste(MUR, (0, 0), ImageChops.subtract(ic.filter(ImageFilter.MaxFilter(5)), ic))
    for q in kenarlar:
        if len(q) > 1: d.line(q, fill=MUR, width=7, joint='curve')
    for ek, rk in ((5, KEN), (0, KREM)):
        for t, p in yl:
            if len(p) > 1: d.line(p, fill=rk, width=g(KAL[t['highway']]) + ek, joint='curve')
    for t, r in Y.values():
        if 'building' in t and r[0] == r[-1] and len(P(r)) > 3: d.polygon(P(r), fill=BINA); (olc > 1.6 and d.line(P(r), fill=BKEN, width=2))
    for t, u in R.values():
        if 'building' in t:
            for q in dik([Y[i][1] for i, ro in u if ro == 'outer' and i in Y]):
                if q[0] == q[-1] and len(P(q)) > 2: d.polygon(P(q), fill=BINA)
    for t, r in Y.values():
        if t.get('barrier') == 'city_wall' and len(P(r)) > 1: d.line(P(r), fill=MUR, width=max(8, round(3.4 * min(olc, 4))), joint='curve')
    # yürüyüş: kesintisiz bordo çizgi
    yol = [[px(p) for p in l['p']] for l in V['yol'] if l]
    for renk, kal in ((KREM, 50), (BORDO, 26)):
        for p in yol:
            d.line(p, fill=renk, width=kal, joint='curve')
            for x, y in (p[0], p[-1]): d.ellipse([x - kal / 2, y - kal / 2, x + kal / 2, y + kal / 2], fill=renk)
    r = A.get('r', 76); no = [(i + 1, list(px(q))) for i, q in enumerate(V['durak']) if q]; K = {n: list(p) for n, p in no}
    ARA = round(WS * 4.6 / 350)                              # telefonda numaralar arasında en az 4 px
    for _ in range(400):
        for i, (a, _p) in enumerate(no):
            for c, _q in no[i + 1:]:
                x, y = K[c][0] - K[a][0], K[c][1] - K[a][1]; u = math.hypot(x, y) or 1
                if u < 2 * r + ARA: q = (2 * r + ARA - u) / 2 / u + .001; K[a][0] -= x * q; K[a][1] -= y * q; K[c][0] += x * q; K[c][1] += y * q
    f = ImageFont.truetype(YAZI + 'fr.ttf', round(r * 1.32))
    for n, p in no:
        if math.hypot(K[n][0] - p[0], K[n][1] - p[1]) > 26: d.line([tuple(p), tuple(K[n])], fill=BORDO, width=7); d.ellipse([p[0] - 13, p[1] - 13, p[0] + 13, p[1] + 13], fill=BORDO)
    for n, p in no:
        x, y = K[n]; d.ellipse([x - r - 9, y - r - 9, x + r + 9, y + r + 9], fill=KREM); d.ellipse([x - r, y - r, x + r, y + r], fill=BORDO); d.text((x, y), str(n), font=f, fill=KREM, anchor='mm')
    ad = A.get('ad', [])                                      # su adları: [x, y, TR, EN, eğim] (x, y resmin oranı)
    for dil in (0, 1):
        o = im.copy()
        for x, y, *t, eg in ad:
            m = ' '.join(t[dil]) if len(t[dil]) < 14 else t[dil]; k = yazi(m, 74)
            k = k.rotate(eg, expand=True, resample=Image.BICUBIC); hal = k.filter(ImageFilter.MaxFilter(19)); yer = (round(x * WS - k.width / 2), round(y * HS - k.height / 2))
            o.paste(KREM, yer, hal); o.paste(MUR, yer, k)
        if th:                                                # kuzeyi yukarıda olmayan haritada yön
            d2 = ImageDraw.Draw(o); x, y = A['kuzey'][0] * WS, A['kuzey'][1] * HS; vx, vy = -si, -co; L = 120
            d2.line([(x - vx * L, y - vy * L), (x + vx * L, y + vy * L)], fill=MUR, width=9); d2.polygon([(x + vx * (L + 46), y + vy * (L + 46)), (x + vx * L - vy * 30, y + vy * L + vx * 30), (x + vx * L + vy * 30, y + vy * L - vx * 30)], fill=MUR)
            d2.text((x - vx * (L + 66), y - vy * (L + 66)), 'KN'[dil], font=ImageFont.truetype(YAZI + 'fr.ttf', 84), fill=MUR, anchor='mm')
        o.resize((W, HS // S), Image.LANCZOS).save(f"{IMG}/{slug}-yuruyus{'-en' if dil else ''}.webp", quality=84, method=5)
        if not ad and not th: break
    # iz: başlığın yanındaki işaret, aynı koordinatlar (Sinop'ta onaylı marka izi ayar dosyasında)
    IZ = V['yol'][:A.get('izson')]; q = [(p[1] * MX, -p[0] * MY) for l in IZ if l for p in l['p']]; x0, y0 = min(a for a, _ in q), min(c for _, c in q); gw, gh = max(a for a, _ in q) - x0, max(c for _, c in q) - y0; s = 1000 / max(gw, gh)
    dd = ''; son = None
    for l in IZ:
        if not l: son = None; continue
        for i, p in enumerate(l['p']):
            pt = (round((p[1] * MX - x0) * s), round((-p[0] * MY - y0) * s))
            if i == 0 and son is None: dd += 'M%d %d' % pt
            elif pt != son: dd += 'L%d %d' % pt
            son = pt
    bas = dd[1:].split('L')[0].split()
    return {'hw': [W, HS // S], 'en': bool(ad or th), 'iz': A.get('iz') or [round(gw * s), round(gh * s), dd, int(bas[0]), int(bas[1])]}

if __name__ == '__main__':
    cf = B + '/birgunde-cizim.json'
    for s in sys.argv[1:] or ROTA:
        t = time.time(); c = ciz(s); C = json.load(open(cf)) if os.path.exists(cf) else {}; C[s] = c
        json.dump(C, open(cf, 'w'), separators=(',', ':')); print(s, c['hw'], c['iz'][:2], f'{time.time() - t:.0f} sn', flush=True)
