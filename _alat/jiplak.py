# Potong tiap huruf dari tabel "Bentuk Huruf Lama Tulisan Ogan" (Wikimedia Commons, Ogantulin, CC BY-SA 4.0)
# lalu jiplak menjadi vektor dengan potrace. Hasil: _alat/jiplak/<nama>.svg dan kotak.json (kotak tinta tiap huruf).
# Jalankan: python3 _alat/jiplak.py
import os, json, subprocess, numpy as np
from collections import deque
from PIL import Image, ImageFilter

AKAR = os.path.dirname(os.path.abspath(__file__))
SUMBER = os.path.join(AKAR, 'sumber', 'Aksara_Ogan_Mgs._Aminullah.jpg')
KELUAR = os.path.join(AKAR, 'jiplak')
os.makedirs(KELUAR, exist_ok=True)
a = np.asarray(Image.open(SUMBER).convert('L')).astype(float)

KOLOM = [126, 260, 390, 523, 654, 786, 917]
BARIS = [197, 338, 483, 624, 766]
NAMA = [['ke', 'ge', 'nge', 'te', 'de', 'ne'],
        ['pe', 'be', 'me', 'ce', 'je', 'nye'],
        ['se', 're', 'le', 'we', 'he', 'ye'],
        ['e', 'mpe', 'nde', 'nce', 'mbe', 'mati']]
AMBANG = 120     # piksel lebih gelap dari ini = tinta
F = 8            # perbesaran sebelum dijiplak
# Sumbernya foto kecil (tiap huruf 60-100 px), jadi derau JPEG dan tekstur tinta dihaluskan dulu:
# blur kuat, ambang 175 agar tebal goresan tetap, lalu potrace dengan sudut dan kurva yang lebih longgar.

def komponen(m):
    """Label komponen terhubung (8 arah) → daftar (piksel ys, xs)."""
    h, w = m.shape; lihat = np.zeros_like(m, bool); hasil = []
    for y0, x0 in zip(*np.where(m)):
        if lihat[y0, x0]: continue
        q = deque([(y0, x0)]); lihat[y0, x0] = True; ys = []; xs = []
        while q:
            y, x = q.popleft(); ys.append(y); xs.append(x)
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    yy, xx = y + dy, x + dx
                    if 0 <= yy < h and 0 <= xx < w and m[yy, xx] and not lihat[yy, xx]:
                        lihat[yy, xx] = True; q.append((yy, xx))
        hasil.append((np.array(ys), np.array(xs)))
    return hasil

def isi_lubang(b):
    """Tutup lubang putih kecil di dalam tinta (pantulan cahaya pada foto)."""
    h = np.asarray(b.convert('L')) >= 128
    for ys, xs in komponen(h):
        if len(ys) < 2500 and ys.min() > 0 and xs.min() > 0 and ys.max() < h.shape[0] - 1 and xs.max() < h.shape[1] - 1:
            h[ys, xs] = False
    return Image.fromarray(np.where(h, 255, 0).astype('uint8')).convert('1')

info = {}
# Potongan tambahan: tanda "99" (sandangan -a) dari kotak sandangan di kiri bawah tabel
TAMBAHAN = {'99': (279, 864, 321, 891)}
SEL = [(nama, KOLOM[c] + 7, KOLOM[c + 1] - 6, BARIS[r] + 7, BARIS[r + 1] - 6, [BARIS[r], BARIS[r + 1]])
       for r, baris in enumerate(NAMA) for c, nama in enumerate(baris)]
SEL += [(n, x0, x1, y0, y1, None) for n, (x0, y0, x1, y1) in TAMBAHAN.items()]
for nama, x0, x1, y0, y1, brs in SEL:
    if True:
        sel = a[y0:y1, x0:x1]; m = sel < AMBANG
        h, w = m.shape
        simpan = np.zeros_like(m)
        for ys, xs in komponen(m):
            if len(ys) < 25: continue                                   # bintik
            if brs and ys.min() > h - 30 and xs.min() > w * 0.45: continue      # label huruf di pojok kanan bawah
            if brs and ys.min() > h - 30 and len(ys) < 120: continue
            simpan[ys, xs] = True
        ys, xs = np.where(simpan)
        by0, by1, bx0, bx1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        M = 4
        crop = np.where(simpan, sel, 255)[max(0, by0 - M):by1 + M, max(0, bx0 - M):bx1 + M]
        g = Image.fromarray(np.clip(crop, 0, 255).astype('uint8'))
        g = g.resize((g.width * F, g.height * F), Image.BICUBIC).filter(ImageFilter.GaussianBlur(F * 1.8))
        b = isi_lubang(g.point(lambda v: 0 if v < 175 else 255).convert('1'))
        bmp = os.path.join(KELUAR, nama + '.bmp'); b.save(bmp)
        b.convert('L').save(os.path.join(KELUAR, nama + '.png'), optimize=True)   # bahan _alat/gores.py
        subprocess.run(['potrace', bmp, '-s', '-o', os.path.join(KELUAR, nama + '.svg'), '-t', '60', '-a', '1.33', '-O', '2.0'], check=True)
        os.remove(bmp)
        hitam = np.asarray(b.convert('L')) < 128; yy = np.where(hitam.any(1))[0]; xx = np.where(hitam.any(0))[0]
        ox, oy = x0 + max(0, bx0 - M), y0 + max(0, by0 - M)
        info[nama] = dict(tinta=[ox + xx[0] / F, oy + yy[0] / F, ox + (xx[-1] + 1) / F, oy + (yy[-1] + 1) / F], baris=brs, asal=[int(ox), int(oy)], skala=F)
json.dump(dict(glif=info), open(os.path.join(KELUAR, 'kotak.json'), 'w'), indent=1)
print(len(info), 'huruf')
