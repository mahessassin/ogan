# Gambar ulang huruf Ogan dengan goresan baru yang rata dan berujung runcing.
# Bahan: bitmap hasil _alat/jiplak.py (_alat/jiplak/<nama>.png), yang berasal dari tabel
# "Bentuk Huruf Lama Tulisan Ogan" (Wikimedia Commons, Ogantulin, CC BY-SA 4.0).
# Langkah: ambil garis tengah (penipisan Zhang-Suen) -> pecah jadi ruas goresan -> buang cabang pendek ->
# sambung ruas yang searah -> haluskan -> beri tebal yang rata (sedikit mengikuti tebal asli) dengan ujung
# meruncing -> tulis _alat/gores/<nama>.svg dan kotak.json (kotak tinta baru dalam piksel tabel).
# Jalankan: python3 _alat/gores.py   (lalu fontforge -lang=py -script _alat/buat-font.py)
import os, json, math, shutil, subprocess
import numpy as np
from PIL import Image, ImageDraw

AKAR = os.path.dirname(os.path.abspath(__file__))
JIPLAK = os.path.join(AKAR, 'jiplak')
KELUAR = os.path.join(AKAR, 'gores')
os.makedirs(KELUAR, exist_ok=True)

SUPER = 2             # kanvas goresan = SUPER kali bitmap 8x
PERKECIL = 2          # bitmap jiplak (8x) diperkecil 2x agar penipisan cepat; koordinat dikembalikan ke 8x
TEBAL_ASLI = 0.2      # seberapa jauh tebal goresan mengikuti tebal tinta asli (0 = rata penuh)
TEBAL_SKALA = 1.35    # pengali tebal rata-rata
RUNCING = 2.2         # panjang bagian meruncing, kali tebal goresan
UJUNG = 0.25          # tebal di ujung runcing, kali tebal goresan
HALUS = 10.0          # sigma penghalusan garis tengah (piksel bitmap kecil)
TET = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
LEWATI = {'99'}       # tanda 99 dibiarkan sebagai jiplakan (bentuknya titik berekor, bukan goresan)


def satu_komponen(m, y, x):
    """Apakah tetangga (y, x) tetap tersambung satu sama lain (8 arah) bila (y, x) dihapus."""
    q = [(y + dy, x + dx) for dy, dx in TET if m[y + dy, x + dx]]
    if len(q) < 2: return False
    lihat = {q[0]}; tumpuk = [q[0]]
    while tumpuk:
        a = tumpuk.pop()
        for b in q:
            if b not in lihat and max(abs(a[0] - b[0]), abs(a[1] - b[1])) == 1:
                lihat.add(b); tumpuk.append(b)
    return len(lihat) == len(q)


def tipiskan(m):
    """Penipisan Zhang-Suen (vektor numpy). m: bool, True = tinta."""
    m = np.pad(m.copy(), 1)
    while True:
        berubah = False
        for langkah in (0, 1):
            P = [np.roll(np.roll(m, -dy, 0), -dx, 1) for dy, dx in
                 ((-1, 0), (-1, 1), (0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1))]  # P2..P9
            B = sum(p.astype(int) for p in P)
            A = sum(((~P[i]) & P[(i + 1) % 8]).astype(int) for i in range(8))
            if langkah == 0:
                c = ~(P[0] & P[2] & P[4]) & ~(P[2] & P[4] & P[6])
            else:
                c = ~(P[0] & P[2] & P[6]) & ~(P[0] & P[4] & P[6])
            hapus = m & (B >= 2) & (B <= 6) & (A == 1) & c
            if hapus.any():
                m &= ~hapus; berubah = True
        if not berubah:
            break
    # buang piksel "tangga" (sudut 4-arah yang membuat garis setebal 2 piksel di diagonal)
    for y, x in zip(*np.where(m)):
        N, E, S_, W = m[y - 1, x], m[y, x + 1], m[y + 1, x], m[y, x - 1]
        NE, SE, SW, NW = m[y - 1, x + 1], m[y + 1, x + 1], m[y + 1, x - 1], m[y - 1, x - 1]
        if (N and E and not SW) or (E and S_ and not NW) or (S_ and W and not NE) or (W and N and not SE):
            # pastikan tidak memutus: tetangga tetap satu komponen tanpa p
            if satu_komponen(m, y, x):
                m[y, x] = False
    return m[1:-1, 1:-1]


def jarak(m):
    """Jarak tiap piksel tinta ke tepi (erosi berulang, 8 arah)."""
    d = np.zeros(m.shape, float); k = m.copy(); n = 0
    while k.any():
        n += 1; d[k] = n
        p = np.pad(k, 1)
        k = p[1:-1, 1:-1] & p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:] & p[:-2, :-2] & p[:-2, 2:] & p[2:, :-2] & p[2:, 2:]
    return d


def tetangga(S, p):
    y, x = p
    return [(y + dy, x + dx) for dy, dx in TET if (y + dy, x + dx) in S]


def ruas(S):
    """Pecah piksel garis tengah menjadi ruas antara simpul (ujung / percabangan)."""
    der = {p: len(tetangga(S, p)) for p in S}
    simpul = {p for p in S if der[p] != 2}
    # gabungkan piksel percabangan yang bersebelahan menjadi satu simpul
    grup = {}; gid = 0
    for p in simpul:
        if p in grup: continue
        tumpuk = [p]; grup[p] = gid
        while tumpuk:
            q = tumpuk.pop()
            for r in tetangga(S, q):
                if r in simpul and r not in grup and der[r] >= 3 and der[q] >= 3:
                    grup[r] = gid; tumpuk.append(r)
        gid += 1
    hasil = []; dipakai = set()
    for p in simpul:
        for r in tetangga(S, p):
            if r in simpul and grup[r] == grup[p]: continue
            if (p, r) in dipakai: continue
            jalur = [p, r]; seb, kini = p, r
            while kini not in simpul:
                lanjut = [q for q in tetangga(S, kini) if q != seb and q not in jalur[-3:]]
                if not lanjut: break
                seb, kini = kini, lanjut[0]; jalur.append(kini)
            dipakai.add((jalur[0], jalur[1])); dipakai.add((jalur[-1], jalur[-2]))
            hasil.append(dict(titik=jalur, a=grup[jalur[0]], b=grup.get(jalur[-1], -1),
                              bebas_a=der[jalur[0]] == 1, bebas_b=der[jalur[-1]] == 1))
    # lingkaran tanpa simpul (mis. lubang huruf we yang tidak bercabang)
    sisa = set(S) - {q for h in hasil for q in h['titik']} - simpul
    while sisa:
        p = sisa.pop(); jalur = [p]; seb, kini = None, p
        while True:
            lanjut = [q for q in tetangga(S, kini) if q != seb and q in sisa]
            if not lanjut: break
            seb, kini = kini, lanjut[0]; sisa.discard(kini); jalur.append(kini)
        if len(jalur) > 10:
            hasil.append(dict(titik=jalur + [jalur[0]], a=-2, b=-2, bebas_a=False, bebas_b=False, cincin=True))
    return hasil


def pangkas(S, batas):
    """Buang cabang pendek (ujung bebas ke percabangan) berulang kali."""
    for _ in range(4):
        R = ruas(S); buang = False
        for r in R:
            if r.get('cincin'): continue
            panjang = len(r['titik'])
            if (r['bebas_a'] != r['bebas_b']) and panjang < batas:
                for q in (r['titik'][:-1] if r['bebas_a'] else r['titik'][1:]):   # simpul percabangan tetap
                    S.discard(q)
                buang = True
        if not buang: break
    return S


def sambung(R):
    """Di tiap percabangan, sambung dua ruas yang paling lurus agar menjadi satu goresan."""
    def arah(r, ujung):
        t = r['titik']; k = min(len(t) - 1, 12)
        p0, p1 = (t[0], t[k]) if ujung == 'a' else (t[-1], t[-1 - k])
        v = np.array(p1, float) - np.array(p0, float); n = np.hypot(*v) or 1
        return v / n   # arah menjauhi simpul
    berubah = True
    while berubah:
        berubah = False
        simpul = {}
        for i, r in enumerate(R):
            if r.get('cincin'): continue
            if not r['bebas_a'] and r['a'] >= 0: simpul.setdefault(r['a'], []).append((i, 'a'))
            if not r['bebas_b'] and r['b'] >= 0: simpul.setdefault(r['b'], []).append((i, 'b'))
        for s, ujung in simpul.items():
            terbaik = None
            for x in range(len(ujung)):
                for y in range(x + 1, len(ujung)):
                    (i, ui), (j, uj) = ujung[x], ujung[y]
                    if i == j: continue
                    c = float(arah(R[i], ui) @ arah(R[j], uj))   # -1 = lurus berlawanan
                    if c < -0.35 and (terbaik is None or c < terbaik[0]): terbaik = (c, i, ui, j, uj)
            if terbaik:
                _, i, ui, j, uj = terbaik
                ti = R[i]['titik'] if ui == 'b' else R[i]['titik'][::-1]
                tj = R[j]['titik'] if uj == 'a' else R[j]['titik'][::-1]
                ba = R[i]['bebas_b'] if ui == 'a' else R[i]['bebas_a']
                aa = R[i]['b'] if ui == 'a' else R[i]['a']
                bb = R[j]['bebas_b'] if uj == 'a' else R[j]['bebas_a']
                ab = R[j]['b'] if uj == 'a' else R[j]['a']
                baru = dict(titik=ti + tj[1:], a=aa, b=ab, bebas_a=ba, bebas_b=bb, gabung=True)
                R = [r for k, r in enumerate(R) if k not in (i, j)] + [baru]
                berubah = True; break
    return R


def halus(t, sigma, tutup=False):
    t = np.asarray(t, float)
    # sampel ulang tiap 1 piksel
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(t, axis=0).T))]
    if d[-1] < 2: return t
    s = np.arange(0, d[-1], 1.0)
    t = np.c_[np.interp(s, d, t[:, 0]), np.interp(s, d, t[:, 1])]
    r = int(3 * sigma); k = np.exp(-0.5 * (np.arange(-r, r + 1) / sigma) ** 2); k /= k.sum()
    if tutup:
        p = np.r_[t[-r:], t, t[:r]]
    else:
        # cermin titik terhadap ujung agar ujung tidak memendek
        p = np.r_[2 * t[0] - t[r:0:-1], t, 2 * t[-1] - t[-2:-r - 2:-1]]
    return np.c_[np.convolve(p[:, 0], k, 'valid'), np.convolve(p[:, 1], k, 'valid')]


def halus1(v, sigma):
    """Penghalusan Gauss satu dimensi (ujung dicerminkan)."""
    r = min(int(3 * sigma), len(v) - 1)
    if r < 1: return v
    k = np.exp(-0.5 * (np.arange(-r, r + 1) / sigma) ** 2); k /= k.sum()
    return np.convolve(np.r_[v[r:0:-1], v, v[-2:-r - 2:-1]], k, 'valid')


def tepi(t, w, tutup=False):
    """Garis tengah t (N×2, y-x) dan tebal w (N) -> kontur kiri dan kanan."""
    g = np.gradient(t, axis=0); n = np.c_[-g[:, 1], g[:, 0]]
    n /= np.maximum(np.hypot(*n.T), 1e-9)[:, None]
    return t + n * w[:, None] / 2, t - n * w[:, None] / 2


kotak = json.load(open(os.path.join(JIPLAK, 'kotak.json')))['glif']
data = {}
for nama, v in kotak.items():
    if nama in LEWATI: continue
    b = np.asarray(Image.open(os.path.join(JIPLAK, nama + '.png')).convert('L'))
    im = Image.fromarray(b).resize((b.shape[1] // PERKECIL, b.shape[0] // PERKECIL), Image.LANCZOS)
    m = np.asarray(im) < 128
    data[nama] = (m, jarak(m))
# tebal rata-rata semua huruf (dua kali jarak ke tepi di garis tengah)
semua = []
for nama, (m, d) in data.items():
    sk = tipiskan(m); semua += list(2 * d[sk])
W0 = float(np.median(semua)) * TEBAL_SKALA
print('tebal rata', round(W0, 1), 'px')

hasil_kotak = {}
for nama, (m, d) in data.items():
    sk = tipiskan(m)
    S = {(int(y), int(x)) for y, x in zip(*np.where(sk))}
    S = pangkas(S, batas=W0 * 1.1)
    R = sambung(ruas(S))
    kontur = []; bulatan = []
    for r in R:
        cincin = r.get('cincin', False)
        if len(r['titik']) < 4: continue
        t = halus(r['titik'], HALUS, cincin)
        if len(t) < 3: continue
        yy = np.clip(np.round(t[:, 0]).astype(int), 0, d.shape[0] - 1); xx = np.clip(np.round(t[:, 1]).astype(int), 0, d.shape[1] - 1)
        asli = halus1(2 * d[yy, xx].astype(float), HALUS * 4)   # tebal tinta asli, dihaluskan kuat
        w = W0 * (1 - TEBAL_ASLI) + np.clip(asli, W0 * 0.6, W0 * 1.6) * TEBAL_ASLI
        s = np.r_[0, np.cumsum(np.hypot(*np.diff(t, axis=0).T))]; L = s[-1]; lr = RUNCING * W0
        def ramp(x):
            x = np.clip(x / lr, 0, 1); return UJUNG + (1 - UJUNG) * (x * x * (3 - 2 * x))
        if r['bebas_a']: w = w * ramp(s)
        if r['bebas_b']: w = w * ramp(L - s)
        kiri, kanan = tepi(t, w, cincin)
        # goresan disimpan sebagai pasangan tepi kiri-kanan; dilukis sebagai segi empat kecil yang disatukan
        kontur.append((kiri, kanan, cincin))
        # tiap ujung ditutup lingkaran: ujung bebas jadi runcing membulat, ujung sambungan jadi rapat
        if not cincin:
            for i in (0, -1):
                bulatan.append((t[i], w[i] / 2))
    # Gambar goresan sebagai bitmap halus (SUPER kali bitmap 8x) lalu jiplak dengan potrace:
    # tumpukan goresan menyatu dengan rapi dan hasilnya kurva licin.
    k = PERKECIL * SUPER
    H, Wd = m.shape[0] * k, m.shape[1] * k
    kanvas = Image.new('L', (Wd, H), 255); dr = ImageDraw.Draw(kanvas)
    xy = lambda kk: [(x * k, y * k) for y, x in kk]
    for kiri, kanan, cincin in kontur:
        n = len(kiri)
        for i in range(n if cincin else n - 1):
            i2 = (i + 1) % n
            dr.polygon(xy([kiri[i], kiri[i2], kanan[i2], kanan[i]]), fill=0)
    for (y, x), r in bulatan:
        dr.ellipse([(x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k], fill=0)
    bmp = os.path.join(KELUAR, nama + '.bmp'); kanvas.convert('1').save(bmp)
    subprocess.run(['potrace', bmp, '-s', '-o', os.path.join(KELUAR, nama + '.svg'), '-t', '10', '-a', '1.0', '-O', '0.6'], check=True)
    os.remove(bmp)
    hitam = np.asarray(kanvas) < 128; yy = np.where(hitam.any(1))[0]; xx = np.where(hitam.any(0))[0]
    ys = [yy[0] / SUPER, (yy[-1] + 1) / SUPER]; xs = [xx[0] / SUPER, (xx[-1] + 1) / SUPER]
    v = kotak[nama]; F = v['skala']; ox, oy = v['asal']
    hasil_kotak[nama] = dict(v, tinta=[ox + min(xs) / F, oy + min(ys) / F, ox + max(xs) / F, oy + max(ys) / F])
    print(nama, len(R), 'goresan')
for nama in LEWATI:
    shutil.copy(os.path.join(JIPLAK, nama + '.svg'), os.path.join(KELUAR, nama + '.svg'))
    hasil_kotak[nama] = kotak[nama]
json.dump(dict(glif=hasil_kotak), open(os.path.join(KELUAR, 'kotak.json'), 'w'), indent=1)
