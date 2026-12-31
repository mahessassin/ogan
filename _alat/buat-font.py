# Membuat font "Baturaja" untuk aksara Ogan (surat ulu Ogan, aksare Ugan) dari Sumatera Selatan.
# Aksara ini belum ada di Unicode. Hurufnya disimpan di Area Penggunaan Pribadi U+E300–U+E376
# (tidak bertabrakan dengan Tambo Alam U+E000, Adil Talino U+E100–U+E12F, Lut Tawar U+E140–U+E15F,
# Nunusaku U+E180–U+E1AA, Batang Ai U+E1C0–U+E1FA, Pesagi U+E200–U+E234, Pinawetengan U+E240–U+E2AF,
# dan Lombongo U+E2B0–U+E2CF).
#
# Bentuk huruf berasal dari tabel "Bentuk Huruf Lama Tulisan Ogan" di Wikimedia Commons
# (berkas Aksara_Ogan_Mgs._Aminullah.jpg, karya Ogantulin, CC BY-SA 4.0): dijiplak dengan _alat/jiplak.py,
# lalu digambar ulang dengan goresan rata berujung runcing oleh _alat/gores.py (garis tengah tiap huruf
# diberi goresan baru). Tanda 99 tetap jiplakan. Karena itu font ini juga berlisensi CC BY-SA 4.0.
# Urutan: python3 _alat/jiplak.py; python3 _alat/gores.py; fontforge -lang=py -script _alat/buat-font.py
#
# Susunan kode:
#   U+E300–E316  23 huruf induk, bunyi bawaan ê (pepet): ke ge nge te de ne pe be me ce je nye se re le we he ye e mpe nde nce mbe
#   U+E317       tanda mati (garis miring di kanan)
#   U+E318–E31B  sandangan di kanan huruf: -a (99 di tengah), -an (99 tinggi), -ak (99 rendah), -ai (titik)
#   U+E320–E336  huruf + -i/-é (titik di kiri atas)     U+E340–E356  huruf + -u/-o (titik di kiri bawah)
#   U+E360–E376  huruf + -ang (titik di atas)
# Sandangan kiri dan atas dibuat sebagai glif jadi agar tampil sama di semua browser tanpa fitur OpenType.
# Nama font dari Baturaja, ibu kota Ogan Komering Ulu di tepi Sungai Ogan.
# Jalankan: fontforge -lang=py -script _alat/buat-font.py
import fontforge, psMat, os, json, statistics, math

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
JIPLAK = os.path.join(AKAR, '_alat', 'gores')   # hasil _alat/gores.py (bentuk svg dan kotak tinta)
K = 6.4           # satuan font per piksel gambar tabel
SISI = 40         # jarak kiri dan kanan tiap huruf
TENGAH = 300      # pusat tegak tiap baris tabel
R = 40            # jari-jari titik sandangan
JARAK = 34        # jarak titik ke huruf

HURUF = ['ke', 'ge', 'nge', 'te', 'de', 'ne', 'pe', 'be', 'me', 'ce', 'je', 'nye',
         'se', 're', 'le', 'we', 'he', 'ye', 'e', 'mpe', 'nde', 'nce', 'mbe']

f = fontforge.font()
f.encoding = 'UnicodeFull'
f.fontname, f.familyname, f.fullname = 'Baturaja-Regular', 'Baturaja', 'Baturaja Regular'
f.copyright = ('Copyright 2026 Mahesa Muhammad Elba. Glyph shapes traced from "Bentuk Huruf Lama Tulisan Ogan" '
               '(Wikimedia Commons, Aksara_Ogan_Mgs._Aminullah.jpg, by Ogantulin, CC BY-SA 4.0) and redrawn as even, tapered strokes. '
               'Licensed under CC BY-SA 4.0.')
f.version = '0.2'
f.em = 1000
f.ascent, f.descent = 800, 200
f.os2_winascent, f.os2_windescent = 960, 300
f.hhea_ascent, f.hhea_descent = 960, -300
f.os2_typoascent, f.os2_typodescent, f.os2_typolinegap = 800, -200, 0

kotak = json.load(open(os.path.join(JIPLAK, 'kotak.json')))['glif']
baris = {}
for n, v in kotak.items():
    if v['baris']: baris.setdefault(tuple(v['baris']), []).append((v['tinta'][1] + v['tinta'][3]) / 2)
pusat = {b: statistics.median(c) for b, c in baris.items()}


def jiplakan(g, berkas, x0, y0, x1, y1, skala=K, cy=None):
    """Impor svg hasil jiplak lalu tempatkan tepat di kotak tinta (piksel tabel) dengan skala satuan font."""
    g.importOutlines(os.path.join(JIPLAK, berkas + '.svg'))
    g.removeOverlap(); g.correctDirection()
    bx0, by0, bx1, by1 = g.boundingBox()
    tx0, tx1 = 0, (x1 - x0) * skala
    ty0, ty1 = cy - (y1 - y0) * skala / 2, cy + (y1 - y0) * skala / 2
    g.transform((( tx1 - tx0) / (bx1 - bx0), 0, 0, (ty1 - ty0) / (by1 - by0), tx0 - bx0 * (tx1 - tx0) / (bx1 - bx0), ty0 - by0 * (ty1 - ty0) / (by1 - by0)))


def bulat(pen, cx, cy, r):
    k = 0.5523 * r
    pen.moveTo((cx, cy + r)); pen.curveTo((cx + k, cy + r), (cx + r, cy + k), (cx + r, cy)); pen.curveTo((cx + r, cy - k), (cx + k, cy - r), (cx, cy - r))
    pen.curveTo((cx - k, cy - r), (cx - r, cy - k), (cx - r, cy)); pen.curveTo((cx - r, cy + k), (cx - k, cy + r), (cx, cy + r)); pen.closePath()


def rapikan(g, lebar):
    g.removeOverlap(); g.correctDirection(); g.round(); g.addExtrema(); g.round()
    g.width = int(round(lebar))


# ---------- Huruf induk ----------
induk = {}
for i, n in enumerate(HURUF + ['mati']):
    v = kotak[n]; x0, y0, x1, y1 = v['tinta']; c = pusat[tuple(v['baris'])]
    g = f.createChar(0xE300 + i, 'og.' + n)
    g.importOutlines(os.path.join(JIPLAK, n + '.svg'))
    g.removeOverlap(); g.correctDirection()
    bx0, by0, bx1, by1 = g.boundingBox()
    tx0, tx1 = SISI, SISI + (x1 - x0) * K
    ty0, ty1 = TENGAH - (y1 - c) * K, TENGAH - (y0 - c) * K
    sx, sy = (tx1 - tx0) / (bx1 - bx0), (ty1 - ty0) / (by1 - by0)
    g.transform((sx, 0, 0, sy, tx0 - bx0 * sx, ty0 - by0 * sy))
    rapikan(g, tx1 + SISI)
    induk[n] = g

# Pita tinggi huruf (median puncak dan dasar tinta) untuk menaruh sandangan kanan
atas = statistics.median(induk[n].boundingBox()[3] for n in HURUF)
bawah = statistics.median(induk[n].boundingBox()[1] for n in HURUF)

# ---------- Sandangan kanan (berlebar sendiri, ditulis sesudah huruf) ----------
v99 = kotak['99']; w99 = (v99['tinta'][2] - v99['tinta'][0]); h99 = (v99['tinta'][3] - v99['tinta'][1])
S99 = K * 1.3
KANAN = [('a', atas - 80), ('an', atas + 50), ('ak', bawah + 120)]
for i, (n, cy) in enumerate(KANAN):
    g = f.createChar(0xE318 + i, 'og.' + n)
    jiplakan(g, '99', 0, 0, w99, h99, S99, cy)
    g.transform(psMat.translate(10, 0))
    rapikan(g, w99 * S99 + 10 + SISI)
g = f.createChar(0xE31B, 'og.ai')
pen = g.glyphPen(); bulat(pen, 10 + R, bawah + (atas - bawah) * 0.38, R); pen = None
rapikan(g, 10 + 2 * R + SISI)

# ---------- Huruf + sandangan kiri/atas (glif jadi) ----------
def dengan_titik(n, kode, letak):
    g0 = induk[n]
    x0, y0, x1, y1 = g0.boundingBox(); W, H = x1 - x0, y1 - y0
    g = f.createChar(kode, 'og.' + n + '.' + letak)
    g.addReference(g0.glyphname)
    g.unlinkRef()
    if letak == 'i':
        cx, cy = x0 - JARAK - R, y1 - 0.2 * H
    elif letak == 'u':
        cx, cy = x0 - JARAK - R, y0 + 0.2 * H
    else:   # ang: titik di atas, agak ke kiri dari tengah
        cx, cy = x0 + 0.42 * W, y1 + JARAK + R
    pen = g.glyphPen(replace=False); bulat(pen, cx, cy, R); pen = None
    geser = max(0, SISI - (cx - R))   # sisakan jarak kiri bila titik keluar dari huruf
    g.transform(psMat.translate(geser, 0))
    rapikan(g, g0.width + geser)

for i, n in enumerate(HURUF):
    dengan_titik(n, 0xE320 + i, 'i')
    dengan_titik(n, 0xE340 + i, 'u')
    dengan_titik(n, 0xE360 + i, 'ang')

sp = f.createChar(0x20, 'space'); sp.width = 320
nb = f.createChar(0xA0, 'nbspace'); nb.width = 320

f.sfnt_names = (
    ('English (US)', 'Copyright', f.copyright),
    ('English (US)', 'Family', 'Baturaja'), ('English (US)', 'SubFamily', 'Regular'),
    ('English (US)', 'Fullname', 'Baturaja Regular'), ('English (US)', 'PostScriptName', 'Baturaja-Regular'),
    ('English (US)', 'Version', 'Version 0.2'),
    ('English (US)', 'Designer', 'Mahesa Muhammad Elba (redrawing and encoding); glyph shapes from Ogantulin (Wikimedia Commons)'),
    ('English (US)', 'Vendor URL', 'https://aksara.terus.in/ogan/'),
    ('English (US)', 'License', 'This font is licensed under the Creative Commons Attribution-ShareAlike 4.0 International License.'),
    ('English (US)', 'License URL', 'https://creativecommons.org/licenses/by-sa/4.0/'),
)

json.dump({'%04X' % g.unicode: g.width for g in f.glyphs() if g.unicode > 0}, open(os.path.join(AKAR, '_alat', 'lebar.json'), 'w'))
os.makedirs(os.path.join(AKAR, 'fonts'), exist_ok=True)
f.generate(os.path.join(AKAR, 'fonts', 'Baturaja-Regular.ttf'))
f.generate(os.path.join(AKAR, 'fonts', 'Baturaja-Regular.woff2'))
print('selesai', len([g for g in f.glyphs() if g.isWorthOutputting()]), 'glif', 'atas', atas, 'bawah', bawah)
