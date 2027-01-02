# Bangun ~/alih-aksara-ogan/index.html dari halaman Jawa (mengikuti buat-incung.py)
# Aksara Ogan belum ada di Unicode: ditulis di Area Penggunaan Pribadi U+E300–U+E376 dan ditampilkan dengan font Baturaja
import json, re, subprocess, html, os

SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-jawa', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'index.html')
MESIN = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'transliterasi.js'))
s = open(SUMBER).read()
s = re.sub(r'((?:fonts/[\w.-]+\.woff2|transliterasi\.js))\?v=[0-9a-f]+', r'\1', s)   # buang penanda versi halaman Jawa (versi.py menambahkan milik sendiri)
# Buang bagian khusus Jawa (pangrangkep, tanda hiasan) yang ditandai JAWA-SAJA
s = re.sub(r'(?m)^[ \t]*(?:<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/)\n|<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/', '', s, flags=re.S)

def ogan(*teks, spasi=True):
    js = 'const B=require(%s);console.log(JSON.stringify(%s.map(t=>B.alihAksara(t,{spasi:%s}))))' % (
        json.dumps(MESIN), json.dumps(list(teks)), 'true' if spasi else 'false')
    return json.loads(subprocess.check_output(['node', '-e', js]))

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:120])
    s = s.replace(a, b)

def potong(awal, akhir, baru, ikut_akhir=True):
    """Ganti dari awal sampai akhir (akhir ikut diganti bila ikut_akhir)."""
    global s
    i = s.index(awal); j = s.index(akhir, i)
    if ikut_akhir: j += len(akhir)
    s = s[:i] + baru + s[j:]

(SALAM, JUDUL, TERIMA, SEMBOYAN, HURUF_A, SANDANG_A, MATI_A, TANYA_A, GAMBAR_A) = ogan(
    'Aksare Ugan', 'Aksara Ogan', 'Terima kasih', 'Ogan', 'Huruf induk', 'Sandangan', 'Tanda mati', 'Tanya jawab', 'Gambar')
C_BATURAJA, C_BINDU, C_KUWANG, C_KEDATON, C_ANAK, C_MAKAN, C_ORANG, C_PANTAI, C_AMBIL, C_OGAN, C_SATE = ogan(
    'baturajê', 'bindu', 'muwara kuwang', 'kêdaton', 'anak', 'makan', 'orang', 'pantai', 'ambil', 'Ogan', 'saté')
KA = '\uE300'   # huruf ke, ikon merek
LANG = 'pse-Qaaa'

# ---------------- Kepala dokumen ----------------
DESK = 'Ubah tulisan Latin ke aksara Ogan (surat ulu Ogan, aksare Ugan) dari Sumatera Selatan secara langsung, lengkap dengan sandangan, tanda mati, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
DESK_LAMA = 'Ubah tulisan Latin ke aksara Jawa (hanacaraka) secara langsung, lengkap dengan pasangan, sandhangan, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
s = s.replace(DESK_LAMA, DESK)
s = s.replace('Alih aksara Jawa · © 2026', 'Alih aksara Ogan · © 2026')
rep('<title>Alih Aksara Jawa Online: Latin ke Aksara Jawa (Hanacaraka) dan Sebaliknya</title>',
    '<title>Alih Aksara Ogan Online: Latin ke Aksara Ogan (Surat Ulu Ogan) dan Sebaliknya</title>')
s = s.replace('Alih Aksara Jawa: Latin ⇄ aksara Jawa dengan pasangan', 'Alih Aksara Ogan: Latin ⇄ aksara Ogan (surat ulu)')
s = s.replace('https://aksara.terus.in/jawa', 'https://aksara.terus.in/ogan')
s = s.replace("'aksara.terus.in/jawa'", "'aksara.terus.in/ogan'")
s = s.replace('aksara-jawa.png', 'aksara-ogan.png')
rep('content="#efe5d6" media', 'content="#f4e7e2" media')
rep('content="#1e1712" media', 'content="#1c1110" media')
rep(f'content="Alih aksara Jawa: tulisan ꦲꦏ꧀ꦱꦫ ꦗꦮ dan gambar keris"', f'content="Alih aksara Ogan: tulisan aksara Ogan pada kaghas kulit kayu"')
rep('<link rel="preload" href="fonts/NotoSansJavanese-Regular.woff2"', '<link rel="preload" href="fonts/Baturaja-Regular.woff2"')
potong('<meta name="claude:search" content="', '">',
       '<meta name="claude:search" content="Alat alih aksara Latin ke aksara Ogan (surat ulu Ogan, aksare Ugan) dari Ogan Komering Ulu dan Ogan Ilir, Sumatera Selatan, dan sebaliknya. Aksara Ogan belum ada di Unicode, jadi ditulis di Area Penggunaan Pribadi dan ditampilkan dengan font Baturaja buatan sendiri, dijiplak dari tabel huruf di Wikimedia Commons. Ada 23 huruf induk berbunyi ê, sandangan -i, -u, -a, -an, -ang, -ak, -ai, tanda mati, uraian tiap suku kata, editor gambar, serta kata-kata Ogan. Tampilannya berwarna merah songket, dengan bilah bambu bertulis aksara Ogan yang bergoyang mengikuti tetikus.">')
potong("@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Regular.woff2')", "U+A980-A9DF}\n@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Bold.woff2') format('woff2');font-weight:551 700;font-display:swap;unicode-range:U+20,U+A0,U+200C,U+200D,U+25CC,U+A980-A9DF}",
       "@font-face{font-family:'Aksara Ogan';src:url('fonts/Baturaja-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;size-adjust:140%;unicode-range:U+E300-E37F}")
s = s.replace("'Aksara Jawa','Noto Sans Javanese'", "'Aksara Ogan'")
s = s.replace('"Aksara Jawa"', '"Aksara Ogan"')

# Palet merah songket dan emas, krem bambu
potong(' --hero:light-dark(#efe5d6,#1e1712);', ' --aks:light-dark(#3a2717,#f5ede3);',
       ' --hero:light-dark(#f4e7e2,#1c1110);--g1:light-dark(#d9a99c,#6b3a32);--g2:light-dark(#e4c0b5,#55302a);--g3:light-dark(#edd4cb,#422621);--g4:light-dark(#f4e3dd,#2f1c18);\n'
       ' --aksen:light-dark(#9b2c2c,#f2a3a0);\n'
       ' --lempeng-garis:light-dark(#3b1a17,#f0d6cf);--lempeng-isi:light-dark(#f0deb0,#3d301f);--kilau:light-dark(#ffffff,#f7e6cc);--bulan:light-dark(#f8ece8,#271614);--aksen-ink:light-dark(#ffffff,#200907);\n'
       ' --kayu:light-dark(#b8954c,#7f6533);--tali:light-dark(#b8862b,#e0bd6a);\n'
       ' --bg:light-dark(#fbf7f6,#130c0b);--card:light-dark(#fffdfc,#1d1312);--ink:light-dark(#2d1b19,#f2e7e4);\n'
       ' --soft:light-dark(#73605d,#bca8a4);--line:light-dark(#eddfdb,#3b2a27);--hover:light-dark(#f8ece8,#2a1b19);\n'
       ' --aks:light-dark(#2d1b19,#f6ece9);')
for a, b in [('#3a2717', '#2d1b19'), ('%233a2717', '%232d1b19'), ('#8b5a2b', '#9b2c2c'), ('#e0b787', '#f2a3a0'),
             ('#6e4520', '#3b1a17'), ('#f8f1e6', '#faf1ee')]:
    s = s.replace(a, b)
rep("soga: ['#ecd7b8', '#cfa676']", "bambu: ['#efe0b8', '#d6bd84']")
rep("sogan: ['#5a3518', '#26140a']", "songket: ['#8e1f22', '#3d0b0d']")
s = s.replace("['#9b2c2c', 'soga']", "['#9b2c2c', 'merah songket']").replace("['#2d1b19', 'cokelat sogan']", "['#2d1b19', 'tinta gelap']")

# ---------------- Hero: kaghas kulit kayu bertulis aksara Ogan ----------------
BILAH = re.search(r'<path id="bilah" d="([^"]+)"', s).group(1)
s = s.replace('.keris-svg', '.lempeng-svg').replace('--keris-garis', '--lempeng-garis').replace('--keris-isi', '--lempeng-isi')
rep('#keris{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 570px}',
    '#lempeng{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 640px}\n'
    '.lempeng-svg text{font-family:\'Aksara Ogan\',sans-serif;fill:var(--lempeng-garis)}')
rep('.lempeng-svg{right:max(4vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:48vw}',
    '.lempeng-svg{right:max(3vw,8px);top:clamp(96px,10vw,124px);height:calc(100% - clamp(220px,21vw,250px));width:auto;max-width:50vw}')
rep('  .lempeng-svg{display:block;opacity:1;top:54px;right:-4px;height:196px;width:auto;max-width:none}',
    '  .lempeng-svg{display:block;opacity:1;top:56px;right:-24px;height:190px;width:auto;max-width:none}')

# Tulisan di kaghas (naskah kulit kayu berlipat): satu baris di tiap lipatan, dibaca dari atas ke bawah
BARIS = ogan('Allah subhanahu wa taala', 'Mahesa Muhammad Elba', 'Sebimbing Sekundang', 'Aksare Ugan')
TEPI = [(96, 150, 600), (176, 118, 640), (256, 150, 600), (336, 118, 640), (416, 150, 600)]   # (x, atas, bawah) tiap lipatan
def lipat(k):
    (x0, t0, b0), (x1, t1, b1) = TEPI[k], TEPI[k + 1]
    return f'M{x0},{t0} L{x1},{t1} L{x1},{b1} L{x0},{b0} Z'
def jalur_baris(k):
    (x0, t0, b0), (x1, t1, b1) = TEPI[k], TEPI[k + 1]
    xm = (x0 + x1) / 2 - 7
    return f'M{xm:.0f},{(t0 + t1) / 2 + 40:.0f} L{xm:.0f},{(b0 + b1) / 2 - 30:.0f}'
JALUR = ''.join(f'<path id="baris{k}" d="{jalur_baris(k)}"/>' for k in range(4))
TULISAN = ''.join(f'<text font-size="19" textLength="360" lengthAdjust="spacingAndGlyphs"><textPath href="#baris{k}">{BARIS[k]}</textPath></text>' for k in range(4))
LIPATAN = ''.join(f'<path d="{lipat(k)}" fill="var(--lempeng-isi)" stroke="var(--lempeng-garis)" stroke-width="2.4" stroke-linejoin="round"/>'
                  + (f'<path d="{lipat(k)}" fill="var(--lempeng-garis)" opacity=".07"/>' if k % 2 else '') for k in range(4))
SERAT = ''.join(f'<path d="M{x},{y} l{d},{l}" stroke="var(--kayu)" stroke-width="1.2" opacity=".35" stroke-linecap="round"/>'
                for x, y, l, d in ((110, 200, 60, 1), (160, 420, 70, -1), (196, 180, 50, 1), (240, 470, 60, 1), (272, 230, 56, -1),
                                   (318, 500, 50, 1), (352, 190, 64, 1), (400, 440, 60, -1)))
BENTUK = ''.join(f'<path d="{lipat(k)}"/>' for k in range(4))
PUSTAKA = f'''  <svg class="lempeng-svg" viewBox="0 0 520 780" aria-hidden="true">
    <defs>
      <linearGradient id="kilau" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="140" y2="70" gradientTransform="translate(230 80)">
        <stop offset="0" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".42" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".5" style="stop-color:var(--kilau)" stop-opacity=".7"/>
        <stop offset=".58" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset="1" style="stop-color:var(--kilau)" stop-opacity="0"/>
      </linearGradient>
      <clipPath id="bentuk-naskah">{BENTUK}</clipPath>
      {JALUR}
      <!-- Bilah keris, dipakai pola "Keris" di editor gambar -->
      <path id="bilah" d="{BILAH}"/>
    </defs>
    <g class="lapis" data-d=".25"><circle cx="262" cy="370" r="232" fill="var(--bulan)"/></g>
    <g class="lapis" data-d=".6" fill="none" stroke="var(--g1)" stroke-width="1.5" stroke-linecap="round" opacity=".8">
      <path d="M-40,180 C40,166 90,192 160,180 S280,166 340,180"/>
      <path d="M300,560 C360,546 410,574 470,560 S560,548 600,558"/>
    </g>
    <g class="lapis" data-d="1">
      <!-- Kaghas: naskah kulit kayu yang dilipat seperti akordeon, bersampul papan kayu di kedua ujung.
           Tulisan: nama Allah Subhanahu wa Ta'ala, nama pembuat "Mahesa Muhammad Elba", "Sebimbing Sekundang", dan "Aksare Ugan". -->
      <g id="lempeng" role="presentation">
        <!-- sampul papan kayu -->
        <path d="M58,170 L96,150 L96,600 L58,626 Z" fill="var(--kayu)" stroke="var(--lempeng-garis)" stroke-width="2.4" stroke-linejoin="round"/>
        <path d="M416,150 L456,170 L456,626 L416,600 Z" fill="var(--kayu)" stroke="var(--lempeng-garis)" stroke-width="2.4" stroke-linejoin="round"/>
        {LIPATAN}
        {SERAT}
        {TULISAN}
        <g clip-path="url(#bentuk-naskah)"><rect x="60" y="80" width="420" height="600" fill="url(#kilau)" opacity=".9"/></g>
        <!-- tali pengikat melilit sampul -->
        <path d="M40,380 C60,372 80,372 100,380" fill="none" stroke="var(--tali)" stroke-width="5" stroke-linecap="round"/>
        <path d="M40,380 C22,420 30,470 20,520" fill="none" stroke="var(--tali)" stroke-width="4" stroke-linecap="round"/>
        <circle cx="20" cy="526" r="6" fill="var(--tali)"/>
      </g>
    </g>
  </svg>
'''
potong('  <svg class="keris-svg" viewBox="0 0 520 820" aria-hidden="true">', '  <svg class="gunung"', PUSTAKA + '  <svg class="gunung"')

# Interaksi hero
rep("  // Hero: keris memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)",
    "  // Hero: kaghas memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)")
rep("  const keris = document.getElementById('keris');", "  const keris = document.getElementById('lempeng');")
rep("  // Klik keris: kilau menyapu bilah dari pangkal ke ujung", "  // Klik kaghas: kilau menyapu lipatan")
rep("keris.style.transform = `rotate(${(cx * 6).toFixed(2)}deg)`;", "keris.style.transform = `rotate(${(cx * 3).toFixed(2)}deg)`;")
rep("sapu = (1 - (1 - p) ** 3) * 460;", "sapu = -60 + (1 - (1 - p) ** 3) * 620;")
rep("    l.value = 'Aksara Jawa';", "    l.value = 'Aksara Ogan';")

# Nav dan judul
rep('<li class="basa"><a href="../sunda/" title="Alih aksara Sunda">Aksara Sunda</a></li>',
    '<li class="basa"><a href="../rejang/" title="Alih aksara Rejang">Aksara Rejang</a></li>')
rep('<a class="merek" href="#alat"><span class="aks" aria-hidden="true">ꦗ</span>Alih aksara Jawa</a>',
    f'<a class="merek" href="#alat"><span class="aks" aria-hidden="true">{KA}</span>Alih aksara Ogan</a>')
rep('<li class="teks"><a href="#paribasan">Paribasan</a></li>', '<li class="teks"><a href="#semboyan">Ogan</a></li>')
rep('<p class="salam"><span class="aks" lang="jv-Java">ꦱꦸꦒꦼꦁ ꦫꦮꦸꦃ</span> Sugeng rawuh</p>',
    f'<p class="salam"><span class="aks" lang="{LANG}">{SALAM}</span> Aksare Ugan</p>')
rep('<h1>Alih aksara <i>Jawa</i></h1>', '<h1>Alih aksara <i>Ogan</i></h1>')
rep('<a href="#paribasan">Paribasan</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../sunda/">Aksara Sunda</a>',
    '<a href="#semboyan">Ogan</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../rejang/">Aksara Rejang</a>')
rep('<p class="lead">Ketik dalam huruf Latin, aksara Jawa langsung muncul, lengkap dengan pasangan dan sandhangan. Bisa juga sebaliknya, dari aksara ke Latin.</p>',
    '<p class="lead">Surat ulu dari tepi Sungai Ogan, Sumatera Selatan. Ketik dalam huruf Latin, aksara Ogan langsung muncul, lengkap dengan sandangan dan tanda mati. <a href="#belum-unicode">Belum ada di Unicode</a>, jadi situs ini memakai font buatan sendiri.</p>')
seg = json.loads(subprocess.check_output(['node', '-e', 'const B=require(%s);console.log(JSON.stringify(B.analisis("Aksara Ogan").map(s=>[s.a,s.l])))' % json.dumps(MESIN)]))
spans = ''.join(f'<span data-l="{l}">{a}</span>' if l.strip() else ' ' for a, l in seg)
potong('<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Jawa di kotak Latin">', '</button>',
       f'<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Ogan di kotak Latin">{spans}</button>')

# ---------------- Alat ----------------
potong('<button type="button" id="tik-swara-hp"', '</button>', '')
potong('        <button type="button" id="tik-swara"', '</button>\n', '')
rep('''<textarea id="latin" spellcheck="false" autocomplete="off">Sugeng rawuh ing tanah Jawa.
Alon-alon waton kelakon.</textarea>''',
    '''<textarea id="latin" spellcheck="false" autocomplete="off">Selamat datang di Bumi Sebimbing Sekundang.
Aksara Ogan dari tepi Sungai Ogan.</textarea>''')
rep('<button type="button" id="pb-acak" class="hanya-maju">Paribasan acak</button>', '<button type="button" id="pb-acak" class="hanya-maju">Kata acak</button>')
potong('      <p class="cat hanya-balik">Tempel tulisan aksara Jawa di sini.', '</p>\n      <p class="cat hanya-maju">',
       '      <p class="cat hanya-balik">Tempel tulisan aksara Ogan yang disalin dari situs ini. Huruf tanpa sandangan dibaca ê (ditulis e); titik kiri atas dibaca i dan titik kiri bawah dibaca u, betulkan sendiri bila sebenarnya é atau o.</p>\n      <p class="cat hanya-maju">')
potong('<p class="cat hanya-maju">e = pepet', '</p>',
       f'<p class="cat hanya-maju">Setiap huruf induk berbunyi <b>ê</b> (pepet): <b>kêdaton</b> → <span class="aks">{C_KEDATON}</span>. Bunyi <b>a</b> ditulis dengan tanda 99 di kanan, dan <b>-an</b>, <b>-ang</b>, <b>-ak</b>, <b>-ai</b> punya tanda sendiri: <b>makan</b> → <span class="aks">{C_MAKAN}</span>, <b>anak</b> → <span class="aks">{C_ANAK}</span>. '
       f'<b>i</b> dan <b>é</b> sama-sama titik kiri atas, <b>u</b> dan <b>o</b> sama-sama titik kiri bawah: <b>Ogan</b> → <span class="aks">{C_OGAN}</span>. Konsonan akhir lain diberi <b>tanda mati</b>. <b>mp nd nc mb</b> di depan vokal memakai huruf sendiri: <b>ambil</b> → <span class="aks">{C_AMBIL}</span>. f dan v ditulis p, z ditulis j. Angka tetap 0–9.</p>')
rep(f'<span id="lbl-kanan">Aksara Jawa</span> <span class="aks hanya-maju" aria-hidden="true">ꦲꦏ꧀ꦱꦫ ꦗꦮ</span>',
    f'<span id="lbl-kanan">Aksara Ogan</span> <span class="aks hanya-maju" aria-hidden="true">{JUDUL}</span>')
rep('<div id="hasil" class="aks" lang="jv-Java" aria-live="polite"></div>', f'<div id="hasil" class="aks" lang="{LANG}" aria-live="polite"></div>')
rep('<p><b>Mau menulis aksara Jawa di aplikasi lain?</b> Pasang font aksara Jawa, misalnya Noto Sans Javanese, agar pasangannya tampil seperti di sini. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Font Noto</a>',
    '<p><b>Mau menulis aksara Ogan di aplikasi lain?</b> Aksara Ogan belum ada di Unicode, jadi teks yang disalin hanya tampil di perangkat yang memasang font Baturaja; di tempat lain tampil sebagai kotak. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="fonts/Baturaja-Regular.ttf" download>Unduh font Baturaja</a>')
rep('title="Tulisan baku: kata disambung tanpa spasi, konsonan akhir kata disambung pasangan"', 'title="Seperti naskah lama: kata disambung tanpa spasi"')
rep('title="Kata dipisah spasi agar mudah dibaca, konsonan akhir kata diberi pangkon"', 'title="Kata dipisah spasi agar mudah dibaca"')
rep("#tik-swara .aks{font-size:18px;line-height:1;margin-left:2px;color:var(--aksen)}\n", '')
rep(".swara-cepat{font-family:'Aksara Ogan',sans-serif!important}\n", '')
rep('  #tik-e,#tik-swara,#hapus{display:none}\n  .swara-cepat{min-width:44px;padding:0 8px;font-size:18px}\n', '  #tik-e,#hapus{display:none}\n')

# Skrip alat
rep("  const { alihAksara, analisis, balik, NGLEGENA } = window.AksaraJawa;",
    "  const { alihAksara, analisis, balik, KONS, DENGAN_I, DENGAN_U, DENGAN_ANG, KANAN, MATI, URUT } = window.AksaraOgan;")
s = s.replace("'aksj-'", "'aksog-'")
rep("encodeURIComponent('Alih aksara Jawa')", "encodeURIComponent('Alih aksara Ogan')")
rep("$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Jawa';", "$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Ogan';")
rep("$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Jawa' : 'Tulisan Latin';", "$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Ogan' : 'Tulisan Latin';")
rep("    hasil.lang = a === 'maju' ? 'jv-Java' : 'jv';\n    latin.lang = a === 'maju' ? 'jv' : 'jv-Java';",
    "    hasil.lang = a === 'maju' ? 'pse-Qaaa' : 'pse';\n    latin.lang = a === 'maju' ? 'pse' : 'pse-Qaaa';")
rep("  const CONTOH = ['Sugeng énjing', 'Yogyakarta', 'Surakarta', 'Semarang', 'sastra', 'kraton', 'Indonésia', 'Ajining dhiri dumunung ana ing lathi'];",
    "  const CONTOH = ['Ogan', 'Baturaja', 'Sungai Ogan', 'Muara Kuang', 'Kedaton', 'Bindu', 'Sebimbing Sekundang', 'Caram Seguguk'];")
rep("  setSpasi(ambil('spasi') === 'ya');", "  setSpasi(ambil('spasi') !== 'tidak');")

HURUF_JS = r'''  const tile = (aks, lat, nama, sisipan = lat) =>
    `<button type="button" class="tile" data-s="${sisipan}"><span class="aks">${aks}</span><b>${lat}</b>${nama ? `<small>${nama}</small>` : ''}</button>`;
  $('g-wyanjana').innerHTML = URUT.slice(0, 19).map(k => tile(KONS[k], k ? k + 'e' : 'e', k ? '' : 'vokal tanpa konsonan', k ? k + 'ê' : 'ê')).join('');
  $('g-ngimbang').innerHTML = ['mp', 'nd', 'nc', 'mb'].map(k => tile(KONS[k], k + 'e', 'di depan vokal', k + 'ê')).join('');
  $('g-sandhangan').innerHTML = [
    [DENGAN_I.k, 'ki', 'titik kiri atas, juga ké'], [DENGAN_U.k, 'ku', 'titik kiri bawah, juga ko'], [DENGAN_ANG.k, 'kang', 'titik di atas'],
    [KONS.k + KANAN.a, 'ka', 'tanda 99 di kanan'], [KONS.k + KANAN.an, 'kan', '99 tinggi'], [KONS.k + KANAN.ak, 'kak', '99 rendah'], [KONS.k + KANAN.ai, 'kai', 'titik di kanan']
  ].map(([a, l, n]) => tile(a, l, n)).join('');
  $('g-akhir').innerHTML = tile(KONS.k + MATI, 'k', 'tanda mati');
  document.querySelector('.ref').addEventListener('click', e => {
    const b = e.target.closest('.tile'); if (!b || !b.dataset.s) return;
    sisip(b.dataset.s);
  });
'''
potong("  const SANDHANGAN = [['ꦏꦶ', 'ki', 'wulu']", "    sisip((b.closest('#g-swara, #g-murda') ? '^' : '') + b.dataset.s);\n  });\n", HURUF_JS)
rep("$('status').textContent = arah === 'maju' ? 'Tersalin. Pasang font aksara Jawa agar pasangan tampil, atau pakai Buat gambar.' : 'Tersalin';",
    "$('status').textContent = arah === 'maju' ? 'Tersalin. Pasang font Baturaja agar tampil sebagai aksara Ogan, atau pakai Buat gambar.' : 'Tersalin';")
potong("  // Aksara gedhé:", "  // Tombol é di atas kotak", "  // Tombol é di atas kotak")

# ---------------- Semboyan (pengganti paribasan) ----------------
SEMBOYAN_DATA = [
    {'l': 'Sebimbing Sekundang', 'a': 'Semboyan Kabupaten Ogan Komering Ulu.',
     's': 'Semboyan daerah'},
    {'l': 'Caram Seguguk', 'a': 'Semboyan Kabupaten Ogan Ilir.',
     's': 'Semboyan daerah'},
    {'l': 'Aksare Ugan', 'a': 'Nama aksara Ogan dalam bahasa Ogan.',
     's': 'Bahasa Ogan'},
    {'l': 'Sungai Ogan', 'a': 'Sungai yang mengalir dari Bukit Barisan melewati Baturaja hingga bermuara ke Sungai Musi; orang Ogan tinggal di sepanjang alirannya.',
     's': 'Alam Ogan'},
    {'l': 'Baturaja', 'a': 'Ibu kota Kabupaten Ogan Komering Ulu, di tepi Sungai Ogan. Kata ini juga ada di contoh tabel aksara Ogan: ba-tu-ra-jê.',
     's': 'Tanah Ogan'},
    {'l': 'Goa Putri', 'a': 'Gua kapur di Padang Bindu, Ogan Komering Ulu, yang dikaitkan dengan cerita rakyat Si Pahit Lidah.',
     's': 'Cerita rakyat'},
]
for k in SEMBOYAN_DATA:
    k['x'] = ogan(k['l'])[0]
kartu = '\n'.join(
    f'''    <figure class="kutip" data-i="{i}">
      <blockquote><p class="aks" lang="{LANG}">{html.escape(k['x'])}</p><p class="l" lang="pse">{html.escape(k['l'])}</p></blockquote>
      <p class="arti">{html.escape(k['a'])}</p>
      <figcaption>{html.escape(k['s'])}</figcaption>
      <div class="row"><button type="button" data-aksi="tulis">Tulis di alat</button><button type="button" data-aksi="gambar">Jadikan gambar</button></div>
    </figure>''' for i, k in enumerate(SEMBOYAN_DATA))
SEMBOYAN_HTML = f'''<section class="kt" id="semboyan"><div class="wrap">
  <div class="pb-kepala">
    <p class="kicker"><span class="aks" aria-hidden="true">{SEMBOYAN}</span> Tanah Ogan</p>
    <h2>Kata-kata Ogan</h2>
    <p class="isi">Semboyan, nama, dan tempat di tanah Ogan, ditulis dalam aksara Ogan. Klik <b>Tulis di alat</b> untuk melihat uraian tiap suku katanya.</p>
  </div>
  <div class="kutip-daftar">
{kartu}
  </div>
</div></section>'''
potong('<section class="pb" id="paribasan"><div class="wrap">', '</div></section>', SEMBOYAN_HTML)

SEMBOYAN_CSS = '''
/* Kata-kata Ogan */
.kt{padding:clamp(56px,8vw,96px) 0 clamp(24px,4vw,40px)}
.kutip-daftar{columns:3 300px;column-gap:16px;margin-top:28px}
.kutip{margin:0 0 16px;break-inside:avoid;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px 22px 18px;display:flex;flex-direction:column;gap:10px}
.kutip blockquote{margin:0}
.kutip .aks{font-size:30px;line-height:1.8;color:var(--aks);margin:0}
.kutip .l{font:italic 400 19px/1.45 var(--serif);color:var(--ink);margin:6px 0 0}
.kutip .arti{margin:0;color:var(--soft);font-size:15px}
.kutip figcaption{font-size:13px;color:var(--aksen);font-weight:600}
.kutip .row{margin-top:auto;padding-top:6px}
'''
rep('/* Arah & uraian */', SEMBOYAN_CSS + '\n/* Arah & uraian */')

SEMBOYAN_JS = '''<script>
{
  // Kata-kata Ogan: tulis ke alat atau jadikan gambar
  const { alihAksara } = window.AksaraOgan;
  const $ = id => document.getElementById(id);
  const DATA = %s;
  const isi = t => { const l = $('latin'); if ($('arah-balik').getAttribute('aria-pressed') === 'true') $('arah-maju').click(); l.value = t; l.dispatchEvent(new Event('input', { bubbles: true })); };
  const segarkan = () => {
    const spasi = $('m-spasi').getAttribute('aria-pressed') === 'true';
    document.querySelectorAll('.kutip').forEach(f => { f.querySelector('.aks').textContent = alihAksara(DATA[f.dataset.i], { spasi }); });
  };
  ['m-spasi', 'm-rapat'].forEach(id => $(id).addEventListener('click', segarkan));
  segarkan();
  document.querySelector('.kutip-daftar').addEventListener('click', e => {
    const b = e.target.closest('button[data-aksi]'); if (!b) return;
    const t = DATA[b.closest('.kutip').dataset.i];
    if (b.dataset.aksi === 'tulis') { isi(t); $('alat').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
    else { window.editorAksara?.muat(t, { pasangan: true, spasi: $('m-spasi').getAttribute('aria-pressed') === 'true' }); $('gambar').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  });
  // Tombol "Kata acak" di alat alih aksara
  $('pb-acak').addEventListener('click', () => isi(DATA[Math.floor(Math.random() * DATA.length)]));
}
</script>''' % json.dumps([k['l'] for k in SEMBOYAN_DATA], ensure_ascii=False)
potong('<script>\n{\n  // Lorem ipsum paribasan Jawa', '</script>', SEMBOYAN_JS)

# ---------------- Huruf ----------------
HURUF_HTML = f'''<section class="ref" id="huruf"><div class="wrap">
  <div class="judul">
    <h2>Huruf dan sandangan aksara Ogan</h2>
    <span class="aks" aria-hidden="true">{JUDUL}</span>
    <p class="cat">Klik huruf untuk menambahkannya ke kotak Latin.</p>
    <p class="cat">Bentuk huruf dijiplak dari tabel <a href="https://commons.wikimedia.org/wiki/File:Aksara_Ogan_Mgs._Aminullah.jpg">Bentuk Huruf Lama Tulisan Ogan</a> (Wikimedia Commons, CC BY-SA 4.0).</p>
  </div>
  <h3>Huruf induk <span class="aks" aria-hidden="true">{HURUF_A}</span><small>berbunyi ê (pepet); huruf e untuk vokal tanpa konsonan</small></h3>
  <div class="grid" id="g-wyanjana"></div>
  <h3>Huruf sengau <span class="aks" aria-hidden="true">{HURUF_A}</span><small>mpe, nde, nce, mbe di depan vokal</small></h3>
  <div class="grid" id="g-ngimbang"></div>
  <h3>Sandangan <span class="aks" aria-hidden="true">{SANDANG_A}</span><small>titik di kiri dan atas, tanda 99 dan titik di kanan</small></h3>
  <div class="grid" id="g-sandhangan"></div>
  <h3>Tanda mati <span class="aks" aria-hidden="true">{MATI_A}</span><small>mematikan bunyi ê pada konsonan akhir</small></h3>
  <div class="grid" id="g-akhir"></div>
</div></section>'''
potong('<section class="ref" id="huruf"><div class="wrap">', '</div></section>', HURUF_HTML)

# ---------------- Tanya jawab ----------------
A_ = lambda t: f'<span class="aks" lang="{LANG}">{t}</span>'
SUMBER_HTML = ('Sumber: tabel <a href="https://commons.wikimedia.org/wiki/File:Aksara_Ogan_Mgs._Aminullah.jpg">Bentuk Huruf Lama Tulisan Ogan</a> (Wikimedia Commons, Ogantulin, CC BY-SA 4.0); '
               '<a href="https://id.wikipedia.org/wiki/Aksara_Ogan">Aksara Ogan</a> (Wikipedia); <a href="https://www.omniglot.com/writing/oganscript.htm">Omniglot</a>; '
               '<a href="https://www.endangeredalphabets.net/ogan/">Atlas of Endangered Alphabets</a>.')
FAQ = [
    ('Apa itu aksara Ogan?',
     'Aksara Ogan, disebut juga surat ulu Ogan atau dalam bahasa Ogan aksare Ugan, adalah aksara orang Ogan di sepanjang Sungai Ogan, terutama di Kabupaten Ogan Komering Ulu dan Ogan Ilir, Sumatera Selatan. Aksara ini termasuk keluarga surat ulu (ka-ga-nga) bersama aksara Rejang, Incung, Lampung, dan Komering, yang semuanya berakar dari aksara Pallawa dan Kawi. Dulu ditulis pada bambu dan kulit kayu. Kini hanya sedikit orang tua yang masih bisa menulisnya, dan pemerintah Ogan Komering Ulu mulai menghidupkan lagi pelajaran surat ulu di sekolah.',
     'Aksara Ogan, disebut juga <b>surat ulu Ogan</b> atau dalam bahasa Ogan <b>aksare Ugan</b>, adalah aksara orang Ogan di sepanjang Sungai Ogan, terutama di Kabupaten Ogan Komering Ulu dan Ogan Ilir, Sumatera Selatan. Aksara ini termasuk keluarga surat ulu (ka-ga-nga) bersama aksara <a href="../rejang/">Rejang</a>, <a href="../incung/">Incung</a>, <a href="../lampung/">Lampung</a>, dan Komering, yang semuanya berakar dari aksara <a href="../pallawa/">Pallawa</a> dan <a href="../kawi/">Kawi</a>. Dulu ditulis pada bambu dan kulit kayu. Kini hanya sedikit orang tua yang masih bisa menulisnya, dan pemerintah Ogan Komering Ulu mulai menghidupkan lagi pelajaran surat ulu di sekolah.'),
    ('Kenapa aksara Ogan belum ada di Unicode?',
     'Unicode adalah standar huruf komputer, dan aksara Ogan belum pernah diajukan ke sana. Font Ogan yang beredar biasanya menumpang kode aksara Rejang. Situs ini memakai Area Penggunaan Pribadi Unicode dan font Baturaja buatan sendiri, agar semua sandangan Ogan (termasuk -a, -an, -ak, -ai yang tidak ada di Rejang) bisa ditulis. Akibatnya teks yang disalin hanya tampil di perangkat yang memasang font Baturaja. Untuk dibagikan, jadikan gambar dengan editor gambar.',
     'Unicode adalah standar huruf komputer, dan aksara Ogan belum pernah diajukan ke sana. Font Ogan yang beredar biasanya menumpang kode aksara Rejang. Situs ini memakai <b>Area Penggunaan Pribadi</b> Unicode dan font <b>Baturaja</b> buatan sendiri, agar semua sandangan Ogan (termasuk -a, -an, -ak, -ai yang tidak ada di Rejang) bisa ditulis. Akibatnya teks yang disalin hanya tampil di perangkat yang memasang font Baturaja. Untuk dibagikan, jadikan gambar dengan <a href="#gambar">editor gambar</a>, atau <a href="fonts/Baturaja-Regular.ttf" download>unduh font Baturaja</a>.<br><small>' + SUMBER_HTML + '</small>'),
    ('Bagaimana cara mengubah tulisan Latin ke aksara Ogan?',
     'Ketik atau tempel tulisan Latin di kotak alih aksara. Aksara Ogan langsung muncul di sebelahnya. Sorot atau sentuh suku kata untuk melihat uraiannya, misalnya kan pada makan = huruf ke + tanda 99 tinggi. Untuk arah sebaliknya, pilih Aksara → Latin.',
     f'Ketik atau tempel tulisan Latin di <a href="#alat">kotak alih aksara</a>. Aksara Ogan langsung muncul di sebelahnya. Sorot atau sentuh suku kata untuk melihat uraiannya, misalnya <i>kan</i> pada <i>makan</i> {A_(C_MAKAN)} = huruf ke + tanda 99 tinggi. Untuk arah sebaliknya, pilih <b>Aksara → Latin</b>.'),
    ('Bagaimana sandangan aksara Ogan ditulis?',
     'Setiap huruf induk berbunyi ê (pepet), misalnya kêdaton. Bunyi i dan é ditulis dengan titik di kiri atas huruf, u dan o dengan titik di kiri bawah, jadi Ogan ditulis seperti Ugan. Bunyi a ditulis dengan tanda 99 di kanan huruf. Akhiran -an memakai tanda 99 yang lebih tinggi, -ak tanda 99 yang lebih rendah, -ai titik di kanan, dan -ang titik di atas huruf. Konsonan akhir lain ditulis dengan hurufnya ditambah tanda mati, garis miring di kanan. Vokal tanpa konsonan memakai huruf e, misalnya anak. Bunyi mp, nd, nc, dan mb di depan vokal punya huruf sendiri, misalnya ambil dan bindu.',
     f'Setiap huruf induk berbunyi <b>ê</b> (pepet): <i>kêdaton</i> {A_(C_KEDATON)}. Bunyi <b>i</b> dan <b>é</b> ditulis dengan titik di kiri atas huruf, <b>u</b> dan <b>o</b> dengan titik di kiri bawah, jadi <i>Ogan</i> ditulis seperti <i>Ugan</i> {A_(C_OGAN)}. Bunyi <b>a</b> ditulis dengan tanda 99 di kanan huruf: <i>baturajê</i> {A_(C_BATURAJA)}. Akhiran <b>-an</b> memakai tanda 99 yang lebih tinggi, <b>-ak</b> tanda 99 yang lebih rendah, <b>-ai</b> titik di kanan, dan <b>-ang</b> titik di atas huruf: <i>muwara kuwang</i> {A_(C_KUWANG)}, <i>pantai</i> {A_(C_PANTAI)}. Konsonan akhir lain ditulis dengan hurufnya ditambah <b>tanda mati</b>, garis miring di kanan. Vokal tanpa konsonan memakai huruf e: <i>anak</i> {A_(C_ANAK)}. Bunyi <b>mp, nd, nc, mb</b> di depan vokal punya huruf sendiri: <i>ambil</i> {A_(C_AMBIL)}, <i>bindu</i> {A_(C_BINDU)}.'),
    ('Dari mana bentuk huruf di situs ini?',
     'Bentuk hurufnya dijiplak dari tabel Bentuk Huruf Lama Tulisan Ogan yang diunggah Ogantulin ke Wikimedia Commons dengan lisensi CC BY-SA 4.0. Tiap huruf dipotong dari foto tabel, dijiplak menjadi garis vektor tanpa digambar ulang, lalu disusun menjadi font Baturaja. Karena itu font Baturaja juga berlisensi CC BY-SA 4.0. Letak sandangan mengikuti tabel yang sama. Aksara Ogan masih dikaji: dokumen sejarahnya sedikit, dan ada yang menganggapnya ragam tulisan surat ulu daerah lain, jadi bentuk di sini adalah salah satu versi.',
     'Bentuk hurufnya dijiplak dari tabel <a href="https://commons.wikimedia.org/wiki/File:Aksara_Ogan_Mgs._Aminullah.jpg">Bentuk Huruf Lama Tulisan Ogan</a> yang diunggah Ogantulin ke Wikimedia Commons dengan lisensi CC BY-SA 4.0. Tiap huruf dipotong dari foto tabel, dijiplak menjadi garis vektor tanpa digambar ulang, lalu disusun menjadi font <b>Baturaja</b>. Karena itu font Baturaja juga berlisensi <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.id">CC BY-SA 4.0</a>. Letak sandangan mengikuti tabel yang sama. Aksara Ogan masih dikaji: dokumen sejarahnya sedikit, dan ada yang menganggapnya ragam tulisan surat ulu daerah lain, jadi bentuk di sini adalah salah satu versi.'),
    ('Apakah aksara Ogan punya angka dan tanda baca?',
     'Angka khusus aksara Ogan tidak dikenal, jadi angka di alat ini tetap 0–9. Koma, titik, dan tanda baca lain juga ditulis seperti biasa.',
     'Angka khusus aksara Ogan tidak dikenal, jadi angka di alat ini tetap 0–9. Koma, titik, dan tanda baca lain juga ditulis seperti biasa.'),
    ('Apakah alih aksara Ogan ini gratis dan aman?',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.'),
]
PEMBUAT_TANYA = 'Siapa yang membuat alih aksara Ogan ini?'
PEMBUAT_TEKS = 'Situs ini dibuat oleh Mahesa Muhammad Elba, yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di aksara.terus.in.'

daftar = []
for i, (q, _, h) in enumerate(FAQ):
    idnya = ' id="belum-unicode"' if i == 1 else ''
    daftar.append(f"""    <details{idnya}{' open' if i in (0, 1) else ''}>
      <summary><h3>{q}</h3></summary>
      <p>{h}</p>
    </details>""")
lama_pembuat = re.search(r'    <details>\n      <summary><h3>Siapa yang membuat alih aksara Jawa ini\?</h3></summary>.*?</details>', s, re.S).group(0)
baru_pembuat = lama_pembuat.replace('Siapa yang membuat alih aksara Jawa ini?', PEMBUAT_TANYA)
assert baru_pembuat != lama_pembuat
TANYA_HTML = f"""<section class="tanya" id="tanya"><div class="wrap">
  <div class="judul">
    <h2>Tanya jawab seputar aksara Ogan</h2>
    <span class="aks" aria-hidden="true">{TANYA_A}</span>
  </div>
  <div class="daftar-tanya">
{chr(10).join(daftar)}
{baru_pembuat}
  </div>
</div></section>"""
potong('<section class="tanya" id="tanya"><div class="wrap">', '</div></section>', TANYA_HTML)
rep('</body>', """<script>
{
  const buka = () => { if (location.hash === '#belum-unicode') document.getElementById('belum-unicode').open = true; };
  addEventListener('hashchange', buka); buka();
  document.addEventListener('click', e => { if (e.target.closest('a[href="#belum-unicode"]')) document.getElementById('belum-unicode').open = true; });
}
</script>
</body>""")

# JSON-LD
ld_awal = s.index('<script type="application/ld+json">') + len('<script type="application/ld+json">')
ld_akhir = s.index('</script>', ld_awal)
ld = json.loads(s[ld_awal:ld_akhir])
for node in ld['@graph']:
    if node['@type'] == 'Person':
        node['url'] = 'https://aksara.terus.in/ogan/'; node['image'] = 'https://aksara.terus.in/ogan/ikon/mahesa.jpg'
    if node['@type'] == 'WebApplication':
        node['@id'] = 'https://aksara.terus.in/ogan/#aplikasi'; node['name'] = 'Alih Aksara Ogan'
        node['url'] = 'https://aksara.terus.in/ogan/'; node['description'] = DESK; node['image'] = 'https://aksara.terus.in/ogan/og.png'
        node['featureList'] = ['Alih aksara Latin ke aksara Ogan (surat ulu Ogan)', 'Alih aksara aksara Ogan ke Latin', 'Sandangan -i, -u, -a, -an, -ang, -ak, -ai dan tanda mati',
                               'Huruf sengau mpe, nde, nce, mbe', 'Uraian tiap suku kata', 'Editor gambar aksara Ogan', 'Kata-kata Ogan', 'Font Baturaja (CC BY-SA 4.0)']
    if node['@type'] == 'FAQPage':
        node['@id'] = 'https://aksara.terus.in/ogan/#tanya'
        node['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': t}} for q, t, _ in FAQ] + [
            {'@type': 'Question', 'name': PEMBUAT_TANYA, 'acceptedAnswer': {'@type': 'Answer', 'text': PEMBUAT_TEKS}}]
s = s[:ld_awal] + '\n' + json.dumps(ld, ensure_ascii=False, indent=1) + '\n' + s[ld_akhir:]

# ---------------- Footer ----------------
rep('<div class="pamit aks" lang="jv-Java">ꦩꦠꦸꦂ ꦤꦸꦮꦸꦤ꧀<small>Matur nuwun</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>',
    f'<div class="pamit aks" lang="{LANG}">{TERIMA}<small>Terima kasih</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>')
rep('Aksara Jawa di halaman ini ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Noto Sans Javanese</a> (SIL Open Font License 1.1).\n    Ingin menulis aksara lain? Buka <a href="../sunda/">alih aksara Sunda</a>, <a href="../kawi/">alih aksara Kawi</a>, <a href="../bali/">alih aksara Bali</a>, <a href="../batak/">alih aksara Batak</a>, <a href="../rejang/">alih aksara Rejang</a>, <a href="../lontara/">alih aksara Lontara</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.',
    'Aksara Ogan di halaman ini ditampilkan dengan font <a href="fonts/Baturaja-Regular.ttf" download>Baturaja</a> (CC BY-SA 4.0), dijiplak dari tabel huruf karya Ogantulin di Wikimedia Commons.\n    Ingin menulis aksara lain? Buka alih aksara <a href="../rejang/">Rejang</a>, <a href="../incung/">Incung</a>, <a href="../lampung/">Lampung</a>, <a href="../jawa/">Jawa</a>, <a href="../sunda/">Sunda</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.')
rep('<small class="kredit">Font Noto Sans Javanese © The Noto Project Authors, SIL Open Font License 1.1.</small>',
    '<small class="kredit">Font Baturaja © 2026 Mahesa Muhammad Elba, bentuk huruf dari tabel "Bentuk Huruf Lama Tulisan Ogan" oleh Ogantulin (Wikimedia Commons); keduanya CC BY-SA 4.0.</small>')
s = s.replace('Tulis%20aksara%20Jawa%20lengkap%20dengan%20pasangannya', 'Tulis%20aksara%20Ogan%2C%20surat%20ulu%20Sumatera%20Selatan')
s = s.replace('aksara.terus.in%2Fjawa%2F', 'aksara.terus.in%2Fogan%2F')

# ---------------- Editor gambar ----------------
s = s.replace('AksaraJawa', 'AksaraOgan')
rep('<p class="isi">Teks yang disalin ke WhatsApp atau Instagram biasanya kehilangan pasangannya.', '<p class="isi">Di WhatsApp atau Instagram, teks aksara Ogan yang disalin tampil sebagai kotak-kotak. Agar tetap berbentuk aksara Ogan,')
rep('Agar tetap berbentuk aksara Ogan, Jadikan gambar saja:', 'Agar tetap berbentuk aksara Ogan, jadikan gambar:')
rep("garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: r.t.replace(/\\^/g, ''), font: huruf(r) })),",
    "garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: AksaraOgan.latinRapi(r.t), font: huruf(r) })),")
rep("src: 'Sugeng rawuh', jenis: 'aksara'", "src: 'Ogan', jenis: 'aksara'")
rep("st.lapis.push(lapisBaru({ src: 'Sugeng rawuh',", "st.lapis.push(lapisBaru({ src: 'Baturaja',")
rep("lapisBaru({ src: 'Alon-alon\\nwaton kelakon.', jenis: 'dua', ukuran: 96, ukuranLatin: 34, y: .46 })",
    "lapisBaru({ src: 'Sebimbing\\nSekundang', jenis: 'dua', ukuran: 96, ukuranLatin: 32, y: .46 })")
rep("pasangan: true, spasi: false, manual: false", "pasangan: true, spasi: true, manual: false")
rep("  const HURUF_POLA = 'ꦲꦤꦕꦫꦏꦢꦠꦱꦮꦭꦥꦝꦗꦪꦚꦩꦒꦧꦛꦔ';", "  const HURUF_POLA = '" + ''.join(chr(0xE300 + i) for i in range(23)) + "';")
s = s.replace("measureText('ꦗ')", f"measureText('{KA}')").replace("ctx.fillText('ꦗ',", f"ctx.fillText('{KA}',")
rep("const KETERANGAN = 'Ditulis dengan aksara Jawa di aksara.terus.in/jawa';", "const KETERANGAN = 'Ditulis dengan aksara Ogan di aksara.terus.in/ogan';")
rep("document.fonts.load('400 100px \"Aksara Ogan\"', 'ꦗꦮ'),", f"document.fonts.load('400 100px \"Aksara Ogan\"', '{KA}'),")
rep("document.fonts.load('700 100px \"Aksara Ogan\"', 'ꦗ'),", f"document.fonts.load('700 100px \"Aksara Ogan\"', '{KA}'),")
rep('<button type="button" id="g-tik-swara" class="aks" title="Aksara murda/swara untuk kata ini" aria-label="Tulis kata ini dengan aksara murda atau swara">ꦄ</button>', '')
potong("  $('g-tik-swara').addEventListener('click',", "\n", '')

# Sisa: judul, teks umum
s = s.replace('Alih aksara Jawa', 'Alih aksara Ogan').replace('alih aksara Jawa ini', 'alih aksara Ogan ini')
s = s.replace('* https://aksara.terus.in/jawa', '* https://aksara.terus.in/ogan')
s = s.replace('aksara Jawa', 'aksara Ogan').replace('Aksara Jawa', 'Aksara Ogan')
s = s.replace('aksara <a href="../jawa/">Ogan</a>', 'aksara <a href="../jawa/">Jawa</a>')
s = s.replace('alih aksara <a href="../jawa/">Ogan</a>', 'alih aksara <a href="../jawa/">Jawa</a>')
s = s.replace('lang="jv-Java"', f'lang="{LANG}"')

# Pemenggalan baris di editor: suku kata bertanda mati menempel ke suku kata sebelumnya
rep('const LEKAT = /[\\uA9C0\\u{11F42}\\u{11F02}]/u;', 'const LEKAT = /\\uE317/u;')
rep('&& !LEKAT.test(akhir)) kata.push(', '&& !LEKAT.test(g)) kata.push(')

rep('<span class="aks" aria-hidden="true">ꦒꦩ꧀ꦧꦂ</span> Bagikan ke media sosial', f'<span class="aks" aria-hidden="true">{GAMBAR_A}</span> Bagikan ke media sosial')
rep("'%cꦲꦏ꧀ꦱꦫ ꦗꦮ%c", f"'%c{JUDUL}%c")
rep('/* Paribasan */', '/* Kepala bagian semboyan */')
sisa = re.findall('[ꦀ-꧟]+', s)
assert not sisa, ('masih ada aksara Jawa', sisa[:10])
for kata in ('Kerinci', 'TanjungTanah', 'Tanjung Tanah', 'aksara Incung', 'Aksara Incung', 'AksaraIncung', 'Rjng'):
    assert kata not in s.replace('../incung/', ''), ('sisa Incung', kata, s[s.find(kata) - 80:s.find(kata) + 40])
import motif
rep('h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}',
    'h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}\nh3 .aks{flex-shrink:0}\n@media (max-width:640px){h3:has(small){flex-wrap:wrap;row-gap:4px}h3 small{flex-basis:100%;margin-left:0}}')
s = motif.pasang(s, 'ogan', '#2d1b19')
rep('.lead{', '.lead a{color:var(--aksen)}\n.lead{')
# Kalimat pembuat diseragamkan
def _seragam_pembuat(s):
    return re.sub(r'yang juga membuat .*?\.(?=[\s"<])', lambda m: ('yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di <a href="/">aksara.terus.in</a>.' if '<' in m.group(0) else 'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di aksara.terus.in.'), s)
s = _seragam_pembuat(s)
open(TUJUAN, 'w').write(s)
import versi
versi.pasang()
print('selesai', len(s))
