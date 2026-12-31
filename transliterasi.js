/*!
 * Alih aksara Ogan: mesin alih aksara Latin ⇄ aksara Ogan (surat ulu Ogan)
 * © 2026 Mahesa Muhammad Elba
 * https://aksara.terus.in/ogan
 */
// Aksara Ogan (aksare Ugan, surat ulu Ogan) dari Ogan Komering Ulu dan Ogan Ilir, Sumatera Selatan, termasuk keluarga
// surat ulu (ka-ga-nga) seperti Rejang dan Incung. Aksara ini BELUM ada di Unicode: hurufnya ditaruh di Area
// Penggunaan Pribadi U+E300–U+E376 dan hanya tampil dengan font Baturaja.
// Aturan mengikuti tabel aksara Ogan yang beredar (huruf induk + sandangan):
//  - 23 huruf induk berbunyi ê (pepet): ke ge nge te de ne pe be me ce je nye se re le we he ye e mpe nde nce mbe.
//    Huruf e dipakai untuk vokal tanpa konsonan di depannya. mpe, nde, nce, mbe hanya di depan vokal.
//  - Sandangan: -i/-é titik di kiri atas, -u/-o titik di kiri bawah (u dan o tidak dibedakan, begitu juga i dan é),
//    -a tanda 99 di kanan, -an 99 tinggi, -ak 99 rendah, -ai titik di kanan, -ang titik di atas.
//  - Konsonan akhir lain ditulis dengan huruf induknya + tanda mati.
//  - f dan v ditulis p, q ditulis k, x ditulis ks, z ditulis j. Angka dan tanda baca tetap Latin.
(function (root) {
  const U = n => String.fromCharCode(n);
  const URUT = ['k', 'g', 'ng', 't', 'd', 'n', 'p', 'b', 'm', 'c', 'j', 'ny', 's', 'r', 'l', 'w', 'h', 'y', '', 'mp', 'nd', 'nc', 'mb'];
  const KONS = {}, DENGAN_I = {}, DENGAN_U = {}, DENGAN_ANG = {};
  URUT.forEach((k, i) => {
    KONS[k] = U(0xE300 + i); DENGAN_I[k] = U(0xE320 + i); DENGAN_U[k] = U(0xE340 + i); DENGAN_ANG[k] = U(0xE360 + i);
  });
  const MATI = U(0xE317);
  const KANAN = { a: U(0xE318), an: U(0xE319), ak: U(0xE31A), ai: U(0xE31B) };
  const namaHuruf = k => (k === '' ? 'huruf e' : `huruf ${k}e`);
  const NAMA = {
    i: 'titik kiri atas (-i/-é)', u: 'titik kiri bawah (-u/-o)', ang: 'titik di atas (-ang)',
    a: 'tanda 99 di kanan (-a)', an: 'tanda 99 tinggi (-an)', ak: 'tanda 99 rendah (-ak)', ai: 'titik di kanan (-ai)'
  };

  const TOKEN = /\^|ng|ny|mp|mb|nd|nc|[aiueéo]|[bcdghjklmnprstwy]|[0-9]+|[\s\S]/g;
  const PRENASAL = new Set(['mp', 'mb', 'nd', 'nc']);
  const VOK = new Set(['a', 'i', 'u', 'e', 'é', 'o']);
  const isV = x => VOK.has(x);
  const isK = x => x in KONS && x !== '';

  function siapkan(teks) {
    return String(teks).normalize('NFC').toLowerCase()
      .replace(/(?<=^|[\s\p{L}'^])\.e/gu, 'é')
      .replace(/[èē]/g, 'é').replace(/[êëĕə]/g, 'e').replace(/[ôōòó]/g, 'o').replace(/[āàâá]/g, 'a')
      .replace(/[īìîí]/g, 'i').replace(/[ūùûú]/g, 'u').replace(/ŋ/g, 'ng').replace(/ñ/g, 'ny')
      .replace(/[’‘`]/g, "'")
      .replace(/x/g, 'ks').replace(/q/g, 'k').replace(/f/g, 'p').replace(/v/g, 'p').replace(/z/g, 'j')
      .replace(/kh/g, 'k').replace(/sy/g, 's');
  }
  const latinRapi = t => t.replace(/\^/g, '');

  // Gugus prenasal hanya di depan vokal; selain itu dipecah (n + d, ...)
  function rapikan(t) {
    const out = [];
    for (let i = 0; i < t.length; i++) {
      const x = t[i];
      if (PRENASAL.has(x) && !isV(t[i + 1])) out.push(x[0], x[1]);
      else out.push(x);
    }
    return out;
  }

  // Memecah teks menjadi suku kata aksara: [{a: aksara, l: bacaan Latin, k: keterangan}]
  function analisisInti(teks, { spasi = true } = {}) {
    let t = rapikan(siapkan(teks).match(TOKEN) || []);
    if (!spasi) t = t.filter(x => !(x === ' ' || x === '\t' || x === '\u00a0' || x === '-'));
    const seg = [];
    const konsAkhir = i => isK(t[i]) && !isV(t[i + 1]);    // konsonan penutup suku kata
    let i = 0;
    while (i < t.length) {
      const x = t[i];
      if (x === '^') { i++; continue; }
      if (isK(x) || isV(x)) {
        // awal suku kata: konsonan (boleh tanpa vokal = konsonan mati) atau vokal saja (huruf e)
        let k = '', l = '';
        if (isK(x)) { k = x; l = x; i++; }
        const v = isV(t[i]) ? t[i] : null;
        if (v === null) {        // konsonan tanpa vokal: huruf + tanda mati
          seg.push({ a: KONS[k] + MATI, l, k: `${namaHuruf(k)} + tanda mati` });
          continue;
        }
        i++; l += v;
        const dasar = namaHuruf(k);
        if (v === 'e') { seg.push({ a: KONS[k], l, k: dasar + (k ? ' (bunyi ê bawaan)' : ' (vokal ê)') }); continue; }
        if (v === 'i' || v === 'é') { seg.push({ a: DENGAN_I[k], l, k: `${dasar} + ${NAMA.i}` }); continue; }
        if (v === 'u' || v === 'o') { seg.push({ a: DENGAN_U[k], l, k: `${dasar} + ${NAMA.u}` }); continue; }
        // vokal a: gabung dengan penutup n, ng, k, atau i (diftong ai) bila ada
        let jenis = 'a';
        if (konsAkhir(i) && t[i] === 'ng') jenis = 'ang';
        else if (konsAkhir(i) && t[i] === 'n') jenis = 'an';
        else if (konsAkhir(i) && t[i] === 'k') jenis = 'ak';
        // ai hanya bila i tidak memulai suku kata baru (bukan "ma-in", "ra-ib")
        else if (t[i] === 'i' && !isV(t[i + 1]) && !(isK(t[i + 1]) && !isV(t[i + 2]))) jenis = 'ai';
        if (jenis === 'ang') { seg.push({ a: DENGAN_ANG[k], l: l + 'ng', k: `${dasar} + ${NAMA.ang}` }); i++; continue; }
        if (jenis === 'a') { seg.push({ a: KONS[k] + KANAN.a, l, k: `${dasar} + ${NAMA.a}` }); continue; }
        seg.push({ a: KONS[k] + KANAN[jenis], l: l + jenis.slice(1), k: `${dasar} + ${NAMA[jenis]}` }); i++;
        continue;
      }
      if (x !== "'") seg.push({ a: x, l: x, k: /^[0-9]+$/.test(x) ? 'angka (aksara Ogan tidak punya angka sendiri)' : '' });
      i++;
    }
    return seg;
  }

  // Tulis sesuai ucapan (pilihan): dua vokal yang bertemu disambung bunyi peluncur y atau w
  let ucapanAktif = false;
  const aturUcapan = v => (ucapanAktif = !!v);
  function sesuaiUcapan(teks) {
    return String(teks).normalize('NFC')
      .replace(/([iīIĪ])(?=[aeouéèêĕāōAEOUÉÈÊĔĀŌ])/gu, '$1y')
      .replace(/([éèÉÈ])(?=[aouāōAOU])/gu, '$1y')
      .replace(/([uūUŪ])(?=[aeioéèêĕāīōAEIOÉÈÊĔ])/gu, '$1w')
      .replace(/([oōOŌ])(?=[aeéèAEÉÈ])/gu, '$1w');
  }
  function analisis(teks, opsi = {}) {
    const ucapan = opsi && typeof opsi.ucapan === 'boolean' ? opsi.ucapan : ucapanAktif;
    return analisisInti(ucapan ? sesuaiUcapan(teks) : teks, opsi);
  }
  function alihAksara(teks, opsi) {
    return analisis(teks, opsi).map(s => s.a).join('');
  }

  // Aksara → Latin. Bunyi bawaan ditulis e (pepet); i/é ditulis i, u/o ditulis u (tabel tidak membedakannya).
  const BALIK = {};
  URUT.forEach((k, i) => { BALIK[KONS[k]] = [k, 'e']; BALIK[DENGAN_I[k]] = [k, 'i']; BALIK[DENGAN_U[k]] = [k, 'u']; BALIK[DENGAN_ANG[k]] = [k, 'ang']; });
  const BALIK_KANAN = { [KANAN.a]: 'a', [KANAN.an]: 'an', [KANAN.ak]: 'ak', [KANAN.ai]: 'ai' };
  function balik(teks) {
    let out = '', suku = null;
    const tutup = () => { if (suku) { out += suku[0] + suku[1]; suku = null; } };
    for (const c of String(teks).normalize('NFC')) {
      if (c in BALIK) { tutup(); suku = [...BALIK[c]]; }
      else if (c in BALIK_KANAN && suku && suku[1] === 'e') suku[1] = BALIK_KANAN[c];
      else if (c === MATI && suku) { suku[1] = ''; tutup(); }
      else { tutup(); out += c; }
    }
    tutup();
    return out.replace(/(^|[.!?]\s*|\n\s*)(\p{Ll})/gu, (m, a, b) => a + b.toUpperCase());
  }

  const TENTANG = Object.freeze({
    nama: 'Alih aksara Ogan',
    pembuat: 'Mahesa Muhammad Elba',
    situs: 'https://aksara.terus.in/ogan',
    hakCipta: '© 2026 Mahesa Muhammad Elba'
  });

  root.AksaraOgan = { aturUcapan, sesuaiUcapan, get ucapan() { return ucapanAktif; }, alihAksara, analisis, balik, siapkan, latinRapi, KONS, DENGAN_I, DENGAN_U, DENGAN_ANG, KANAN, MATI, NAMA, URUT, TENTANG };
  if (typeof module !== 'undefined') module.exports = root.AksaraOgan;
})(typeof window !== 'undefined' ? window : globalThis);
