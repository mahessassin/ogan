# Alih Aksara Ogan

Kode sumber situs **[aksara.terus.in/ogan](https://aksara.terus.in/ogan/)**: alat gratis untuk menulis aksara Ogan (surat ulu Ogan, *aksare Ugan*), aksara dari tepi Sungai Ogan, Sumatera Selatan.

Aksara Ogan **belum ada di Unicode**. Situs ini memakai Area Penggunaan Pribadi (PUA) U+E300–U+E37F dan font **Baturaja** buatan sendiri. Teks yang disalin ke tempat lain hanya tampil benar bila font Baturaja terpasang.

- **Alih aksara**: ubah tulisan Latin ke aksara Ogan dan sebaliknya. Sandangan i/é, u/o, -ang, -a, -an, -ak, -ai; tanda mati untuk konsonan akhir; huruf sengau mpe, nde, nce, mbe di depan vokal.
- **Gambar**: jadikan tulisan aksara gambar untuk media sosial.
- **Dokumen**: tulis dokumen beraksara Ogan, sisipkan gambar, lalu cetak atau simpan PDF.
- **Kata-kata Ogan**: semboyan dan nama tempat di daerah Ogan.

## Font Baturaja

| Kode PUA | Isi |
|---|---|
| U+E300–U+E316 | 23 huruf induk (ke ge nge te de ne pe be me ce je nye se re le we he ye e mpe nde nce mbe), bunyi bawaan ê |
| U+E317 | tanda mati |
| U+E318–U+E31B | sandangan kanan: -a, -an, -ak, -ai |
| U+E320–U+E336 | huruf induk + sandangan i/é (titik kiri atas) |
| U+E340–U+E356 | huruf induk + sandangan u/o (titik kiri bawah) |
| U+E360–U+E376 | huruf induk + sandangan -ang (titik atas) |

Semua bentuk sudah jadi di dalam font, jadi tidak perlu fitur OpenType.

Bentuk hurufnya berasal dari tabel **Bentuk Huruf Lama Tulisan Ogan** di Wikimedia Commons (berkas `Aksara_Ogan_Mgs._Aminullah.jpg`, karya Ogantulin, CC BY-SA 4.0); salinannya ada di `_alat/sumber/`. Fotonya kecil, jadi jiplakan langsung tampak bergerigi. Karena itu hurufnya digambar ulang: `_alat/jiplak.py` memotong tiap huruf dari foto, `_alat/gores.py` mengambil garis tengahnya, meringkasnya menjadi kurva licin tanpa goyangan, lalu memberi goresan bergaya kuas (menebal di tengah, meruncing di ujung) (tanda 99 tetap jiplakan), dan `_alat/buat-font.py` menyusun fontnya dengan FontForge.

```
python3 _alat/jiplak.py
python3 _alat/gores.py
fontforge -lang=py -script _alat/buat-font.py
``` Karena berasal dari karya CC BY-SA, font Baturaja juga berlisensi CC BY-SA 4.0.

Aturan penulisan (letak sandangan, tanda 99, tanda mati) mengikuti bagan aksara Ogan yang beredar luas. Tidak ada glif dari font lain yang dipakai.

## Cara kerja

Situs ini hanya berisi HTML, CSS, dan JavaScript biasa. Mesin alih aksara ada di `transliterasi.js` (`AksaraOgan.alihAksara(teks)`, `AksaraOgan.analisis(teks)`, `AksaraOgan.balik(aksara)`). `index.html` dibangun oleh `_alat/buat-ogan.py` dari halaman [Alih Aksara Jawa](https://github.com/mahessassin/jawa), dan `dokumen/index.html` oleh `_alat/buat-dokumen.py` dari halaman Dokumen [Alih Aksara Kawi](https://github.com/mahessassin/kawi). Ubah skrip itu, jangan berkas HTML-nya langsung. Semua pengolahan teks terjadi di browser pengguna.

## Lisensi

- **Kode program**: MIT
- **Materi dan tulisan**: CC BY-NC-SA 4.0
- **Font Baturaja** (digambar ulang dari tabel Commons karya Ogantulin): CC BY-SA 4.0

Rinciannya ada di [LICENSE](LICENSE).

Dibuat oleh **Mahesa Muhammad Elba**.
