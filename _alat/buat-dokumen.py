# Bangun ~/alih-aksara-ogan/dokumen/index.html dari halaman Dokumen Kawi (mengikuti Dokumen Incung)
# Aksara Ogan ditulis di Area Penggunaan Pribadi U+E300–U+E376 dan ditampilkan dengan font Baturaja
import os, re
SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-kawi', 'dokumen', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'dokumen', 'index.html')
s = open(SUMBER, encoding='utf-8').read()
# Buang bagian khusus Kawi (pilihan ejaan dan koreksi ketikan) yang ditandai KAWI-EJAAN
s = re.sub(r'[ \t]*<!-- KAWI-EJAAN -->.*?<!-- /KAWI-EJAAN -->\n|[ \t]*/\* KAWI-EJAAN \*/.*?/\* /KAWI-EJAAN \*/\n', '', s, flags=re.S)

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

def potong(awal, akhir, baru):
    global s
    a = s.index(awal); z = s.index(akhir, a)
    s = s[:a] + baru + s[z:]

# ---------- Kepala ----------
rep('<title>Dokumen Aksara Kawi: Tulis dalam Latin, Jadi Aksara Kawi, Sisipkan Gambar, lalu Cetak</title>',
    '<title>Dokumen Aksara Ogan: Tulis dalam Latin, Jadi Aksara Ogan (Surat Ulu), Sisipkan Gambar, lalu Cetak</title>')
rep('<meta name="description" content="Buat dokumen dalam aksara Kawi (aksara Jawa Kuno) langsung di browser. Ketik huruf Latin dengan ejaan ilmiah atau ketikan mudah, aksaranya muncul otomatis lengkap dengan pasangan dan layar. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">',
    '<meta name="description" content="Buat dokumen dalam aksara Ogan (surat ulu Ogan) langsung di browser. Ketik huruf Latin, aksaranya muncul otomatis lengkap dengan sandangan dan tanda mati. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">')
rep('content="#ece4dc" media="(prefers-color-scheme: light)"', 'content="#f4e7e2" media="(prefers-color-scheme: light)"')
rep('content="#1b1513" media="(prefers-color-scheme: dark)"', 'content="#1c1110" media="(prefers-color-scheme: dark)"')
rep('<link rel="preload" href="../fonts/NotoSansKawi-VF.woff2" as="font" type="font/woff2" crossorigin>',
    '<link rel="preload" href="../fonts/Baturaja-Regular.woff2" as="font" type="font/woff2" crossorigin>')
rep("@font-face{font-family:'Aksara Kawi';src:url('../fonts/NotoSansKawi-VF.woff2') format('woff2');font-weight:100 900;font-display:swap;unicode-range:U+20,U+A0,U+200B-200D,U+25CC,U+11F00-11F5F}",
    "@font-face{font-family:'Aksara Ogan';src:url('../fonts/Baturaja-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;size-adjust:140%;unicode-range:U+20,U+A0,U+E300-E37F}")
# Palet merah songket dari halaman alih aksara Ogan
for a, b in [('--hero:light-dark(#ece4dc,#1b1513);--g1:light-dark(#cfa48a,#7d5444);', '--hero:light-dark(#f4e7e2,#1c1110);--g1:light-dark(#d9a99c,#6b3a32);'),
             ('--aksen:light-dark(#a24e2a,#eaa27c);--aksen-ink:light-dark(#ffffff,#1d110c);', '--aksen:light-dark(#9b2c2c,#f2a3a0);--aksen-ink:light-dark(#ffffff,#200907);'),
             ('--bg:light-dark(#f8f3ef,#15100e);--card:light-dark(#fffcf9,#1e1714);--ink:light-dark(#33231b,#f1e6df);', '--bg:light-dark(#fbf7f6,#130c0b);--card:light-dark(#fffdfc,#1d1312);--ink:light-dark(#2d1b19,#f2e7e4);'),
             ('--soft:light-dark(#7a6458,#bba297);--line:light-dark(#ead9cf,#3b2c25);--hover:light-dark(#f5e9e1,#2b201b);', '--soft:light-dark(#73605d,#bca8a4);--line:light-dark(#eddfdb,#3b2a27);--hover:light-dark(#f8ece8,#2a1b19);'),
             ('--aks:light-dark(#33231b,#f6ece6);', '--aks:light-dark(#2d1b19,#f6ece9);'),
             ('.hasil{overflow:auto;background:light-dark(#ebe3dc,#0d0907);', '.hasil{overflow:auto;background:light-dark(#efe3df,#0d0807);')]:
    rep(a, b)
s = s.replace('#2a1d16', '#2d1b19').replace('#c98a66', '#c9706a').replace('#d9bba8', '#e3bdb5').replace('#f6ede6', '#f8ece8').replace('#55443a', '#5a3f3b')
# Baris kertas sedikit lebih rapat daripada Kawi
for a, b in [('.kertas p.aks-teks{font-size:var(--ukuran);line-height:2.25;', '.kertas p.aks-teks{font-size:var(--ukuran);line-height:2;'),
             ('.kertas .aks-daftar{font-size:var(--ukuran);line-height:2.25;', '.kertas .aks-daftar{font-size:var(--ukuran);line-height:2;')]:
    rep(a, b)

# ---------- Bilah dan alat tulis ----------
rep('<span class="aks" aria-hidden="true">𑼒</span><h1>Dokumen aksara Kawi</h1>', '<span class="aks" aria-hidden="true">\uE300</span><h1>Dokumen aksara Ogan</h1>')
rep('title="Tulisan baku seperti di prasasti: kata disambung tanpa spasi"', 'title="Seperti naskah lama: kata disambung tanpa spasi"')
potong('      <div class="papan" id="papan"', '      <p class="catat">',
       '      <div class="papan" id="papan" role="group" aria-label="Sisipkan huruf"><button type="button" data-h="é" title="é (tanda e)" aria-label="Sisipkan é">é</button>'
       '</div>\n')
potong('      <p class="catat">', '</p>',
       '      <p class="catat"><b>e</b> = ê bawaan huruf, <b>i</b>/<b>é</b> dan <b>u</b>/<b>o</b> memakai titik yang sama. <b>mp nd nc mb</b> di depan vokal memakai huruf sendiri. Pilih kata lalu klik <b>B</b>, <i>I</i>, atau 🔗.')
rep('.papan button:hover{border-color:var(--aksen)}', '.papan button:hover{border-color:var(--aksen)}\n.papan button.tanda{font:500 13px var(--sans);padding:0 10px}')
rep('placeholder="Misalnya: Prasasti Canggal"', 'placeholder="Misalnya: Sebimbing Sekundang"')

# ---------- Bantuan ----------
potong('    <h3>Menulis</h3>', '    <h3>Tebal, miring, ukuran, dan tautan</h3>', '''    <h3>Menulis</h3>
    <p>Ketik dalam huruf Latin di kolom <b>Tulis</b>. Hasilnya langsung tampil dalam aksara Ogan di kertas. Klik bagian mana pun di kertas untuk menyuntingnya.</p>
    <ul>
      <li>Setiap huruf berbunyi ê (pepet). Bunyi <b>a</b> memakai tanda 99 di kanan, <b>-an</b>, <b>-ak</b>, <b>-ai</b>, dan <b>-ang</b> punya tanda sendiri: <i>makan</i> → <span class="aks" data-aks="makan"></span>.</li>
      <li><b>i</b> dan <b>é</b> sama-sama titik kiri atas, <b>u</b> dan <b>o</b> sama-sama titik kiri bawah: <i>Ogan</i> → <span class="aks" data-aks="Ogan"></span>. Konsonan akhir lain diberi <b>tanda mati</b>.</li>
      <li><b>mp, nd, nc, mb</b> di depan vokal memakai huruf sendiri: <i>bindu</i> → <span class="aks" data-aks="bindu"></span>. Beri petik untuk memisahkan, misalnya <i>an'dai</i>. Angka tetap 0–9.</li>
      <li>Bawaannya ditulis <b>berspasi</b> agar mudah dibaca. Pilih <b>Tanpa spasi</b> di atas kolom Tulis bila ingin kata disambung seperti naskah lama.</li>
    </ul>
''')
potong('    <h3>Menempel ke Word atau aplikasi lain</h3>', '  </div>\n</dialog>', '''    <h3>Menempel ke Word atau aplikasi lain</h3>
    <p><b>Dokumen → Salin teks aksara</b> menyalin teksnya dengan kode Area Penggunaan Pribadi, karena aksara Ogan belum ada di Unicode. Di Word, pasang font <a href="../fonts/Baturaja-Regular.ttf" download>Baturaja</a> agar tampil; dengan font lain, teksnya tampil sebagai kotak. Untuk dikirim ke orang lain, PDF lebih aman.</p>
''')
rep('Nomornya otomatis ditulis dengan angka Kawi, misalnya <span class="aks" data-aks="1"></span>, <span class="aks" data-aks="2"></span>.',
    'Nomornya ditulis dengan angka biasa (1, 2, 3) karena aksara Ogan tidak punya angka.')

# ---------- Skrip ----------
rep("  const { alihAksara, latinRapi } = window.AksaraKawi;", "  const { alihAksara, latinRapi } = window.AksaraOgan;")
rep("""  // tanpa memisahkan pasangan (sesudah penyambung U+11F42) atau layar (U+11F02) dari konsonannya
  const putus = t => t.replace(/(?<=[^\\s\\u{11F42}\\u{11F02}\\p{Nd}])(?=[\\p{Lo}\\p{Nd}])/gu, '\\u200B');""",
    """  // tanpa memisahkan tanda kanan (99, titik, tanda mati) dari hurufnya
  const putus = t => t.replace(/(?<=[^\\s])(?=[\\uE300-\\uE316\\uE320-\\uE376])/gu, '\\u200B');""")
rep("  const SETELAN = { spasi: false, ukuran: 18, rata: 'kiri', latin: false };", "  const SETELAN = { spasi: true, ukuran: 18, rata: 'kiri', latin: false };")
rep("  const aks = t => { const h = alihAksara(t, { pasangan: true, spasi: !!dok.setelan.spasi }); return garis(dok.setelan.spasi ? h : putus(h)); };",
    "  const aks = t => { const h = alihAksara(t, { spasi: !!dok.setelan.spasi }); return garis(dok.setelan.spasi ? h : putus(h)); };")
rep("""      { id: idBaru(), jenis: 'judul', teks: 'Swasti śrī' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Bhinnêka tunggal ika tan hana dharma mangrwa.' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam aksara Kawi. Tulis dengan huruf Latin, aksaranya langsung muncul. Angka juga otomatis, misalnya tahun 1948 Śaka.' },""",
    """      { id: idBaru(), jenis: 'judul', teks: 'Sebimbing Sekundang' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Aksare Ugan dari tepi Sungai Ogan.' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam aksara Ogan. Tulis dengan huruf Latin, aksaranya langsung muncul.' },""")
rep("pesan('Teks aksara disalin. Di Word, pakai font Noto Sans Kawi agar tampil benar.');", "pesan('Teks aksara disalin. Di Word, pakai font Baturaja agar tampil sebagai aksara Ogan.');")
rep("const A = window.AksaraKawi;", "const A = window.AksaraOgan;")
rep("el.textContent = A.alihAksara(el.dataset.aks, { pasangan: true, spasi: false }); el.lang = 'kaw-Kawi';",
    "el.textContent = A.alihAksara(el.dataset.aks); el.lang = 'pse-Qaaa';")

rep("    const A = x => alihAksara(x, { pasangan: true, spasi: !!dok.setelan.spasi });", "    const A = x => alihAksara(x, { spasi: !!dok.setelan.spasi });")

# ---------- Penggantian umum ----------
s = s.replace("'Aksara Kawi','Noto Sans Kawi'", "'Aksara Ogan'")
s = s.replace(' (aksara Jawa Kuno)', '')
s = s.replace('beraksara Kawi', 'beraksara Ogan')
s = s.replace('Alih aksara Kawi', 'Alih aksara Ogan').replace('aksara Kawi', 'aksara Ogan').replace('Aksara Kawi', 'Aksara Ogan')
s = s.replace('/kawi/', '/ogan/').replace('aksara-kawi', 'aksara-ogan').replace('dokumen-kawi', 'dokumen-ogan')
s = s.replace('kaw-Kawi', 'pse-Qaaa').replace('kaw-Latn', 'pse-Latn').replace('"inLanguage": ["id", "kaw"]', '"inLanguage": ["id", "pse"]')

sisa = re.findall(r'.{0,50}(?:Kawi|kawi|[\U00011F00-\U00011F5F]|prasasti|Śaka|ejaan ilmiah|pasangan).{0,30}', s)
assert not sisa, sisa
os.makedirs(os.path.dirname(TUJUAN), exist_ok=True)
open(TUJUAN, 'w', encoding='utf-8').write(s)
print('selesai', len(s))

# Fitur bersama (urungkan, pengaturan halaman, seret blok, cari, tanpa internet): berkas yang sama dengan Dokumen Kawi
import shutil
for nama in ('fitur.js', 'sw.js'):
    shutil.copy(os.path.join(os.path.dirname(SUMBER), nama), os.path.join(os.path.dirname(TUJUAN), nama))
import versi
versi.pasang()
