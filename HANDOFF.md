# HANDOFF — Redesign ralies.biz.id (lanjutan sesi baru)

Terakhir diupdate: 28 Nov 2026
Repo: `C:/Users/raman/LYID-BOTS/web-dev-portfolio/`
Production: https://www.ralies.biz.id (Vercel `agenthubavax/lyid-web-dev-portfolio`)

---

## Status: 13 halaman utama selesai + 12 demo `sites/` selesai + copy fix 5 template (28 Nov 2026)

| Halaman | Palet | Status | Audit |
|---|---|---|---|
| `index.html` | Tanah Liat | ✅ LIVE | 7 lebar, 0 overflow, 0 kontras gagal, motion |
| `pricing-card.html` | Tanah Liat | ✅ LIVE | 7 lebar, 0 overflow, 0 kontras gagal, motion |
| `lyid-scripts.html` | Tanah Liat | ✅ LIVE | 7 lebar, 0 overflow, 0 kontras gagal, 0 tap <44px, motion |
| `lyid-academic.html` | Tanah Liat | ✅ LIVE | 7 lebar, 0 overflow, 0 kontras gagal, motion, testimoni palsu dibuang |
| `order.html` | Tanah Liat | ✅ LIVE | 7 lebar, 0 overflow, 0 kontras gagal, 0 tap <44px, 8 state form, motion |
| `order-academic.html` | Tanah Liat | ✅ LIVE | 7 lebar, 0 overflow, 0 kontras gagal, 0 tap <44px, 4 langkah + error per langkah |
| `blog.html` | Tanah Liat | ✅ LIVE | 7 lebar, 0 overflow, 0 kontras gagal, 10 artikel verbatim, newsletter palsu dibuang |
| `case-studies.html` | Tanah Liat | ✅ LIVE | 7 lebar, 0 overflow, 0 kontras gagal, 3 kutipan palsu dibuang, angka dari log |
| `community.html` | Tanah Liat | ✅ LIVE | 7 lebar, 0 overflow, 0 kontras gagal, 0 tap <44px, angka bersumber |
| `company.html` | Tanah Liat | ✅ LIVE | 7 lebar, 0 overflow, 0 kontras gagal, CDN dicabut, motion |
| `setup-guide.html` | Tanah Liat | ✅ LIVE | 7 lebar, 0 overflow, 0 kontras gagal, 0 tap <44px, motion (tanpa lift) |
| `waitlist.html` | Tanah Liat | ✅ LIVE | 7 lebar, 0 overflow, 0 kontras gagal, 0 tap <44px, **muat 1 layar di 6 viewport** |
| `mini-app.html` | Tanah Liat | ✅ LIVE | 7 lebar (280-1440), 0 overflow, 0 kontras gagal, 0 tap <44px, **0 media query** |
| `04-toko-online.html` | setengah warm | ✅ LIVE, copy bersih, 0 emoji/gradient/`transition:all`, 0 tap <44px |
| 12 demo `sites/` | lihat bagian bawah | ✅ LIVE, 0 fails di 4 lebar + live |

---

## Design system yang WAJIB dipakai (jangan bikin token baru)

Palet **Tanah Liat** — OKLCH, satu aksen saja:

```css
--paper:#fcf5ef;      /* oklch(.974 .011 68) */
--paper-2:#f7ece1;
--surface:#fefaf7;
--line:#e4d8cb;  --line-2:#d3c2b1;
--ink:#251c16;        /* 15.5:1 di paper */
--ink-2:#5a4f48;      /* 7.35:1 */
--muted:#6c635d;      /* 5.43:1 */
--accent:#a35433;     /* 5.02:1 — terakota */
--accent-d:#863f25;
--accent-wash:#f6e7dc;
```

Font: **Newsreader** 500 (display, `letter-spacing:-.018em`) + **Instrument Sans** 400/500/600 (body).
Skala 4pt: `--s1:4 --s2:8 --s3:12 --s4:16 --s5:24 --s6:32 --s7:48 --s8:64`.
`--ease:cubic-bezier(.16,1,.3,1)`.

Ambil token langsung dari `<style>` di `index.html` (paling lengkap) atau `pricing-card.html`.

---

## Aturan anti-slop (semua TERVERIFIKASI 0 di 2 halaman selesai)

| Gate | Target |
|---|---|
| `background-clip:text` | 0 |
| `linear-gradient` / `radial-gradient` / `conic-gradient` | 0 |
| Glow shadow biru/ungu | 0 |
| Emoji sebagai ikon | 0 |
| `text-align:center` untuk section | 0 |
| `transition:all` | 0 |
| Hex `#3b82f6` / `#8b5cf6` / `#22c55e` / `#06b6d4` | 0 |
| Font < 13px untuk body | hindari |
| Tap target | ≥44px |

---

## Maskot — temuan penting

10 maskot PNG transparan di `Mascot-Images/` (semua `colortype=6`, alpha asli).
Semua sudah punya `.webp` — **`MASCOT-WAVING.webp` baru dibuat sesi ini** (sebelumnya hanya PNG 279KB).

Biru neon `#006CFF`–`#18CFFF` + ungu `#7B20FF` + pink `#E329FF`. **Sudah diuji di atas kertas Tanah Liat**: tidak bentrok — kebetulan biru komplementer dengan terakota, dan outline hitam tebal menjaga bentuk. Yang paling "berat": `HOLDING-SHIELD` dan `HOLDING-PACKAGE` (prop gelap besar).

**Cara pakai yang benar** (bukan `opacity:.12` seperti versi lama):
- Di header gelap: ukuran 118–172px, `position:absolute` bottom-right, teks diberi `max-width:calc(100% - 104px)` supaya tidak tabrakan
- Di section terang: tampil penuh 88–112px sebagai elemen nyata (lihat `.persona` di pricing-card)

Aset lain di `C:/Users/raman/Downloads/_IMAGES/LYID/`: banner OG (`lyid og v2.jpg`, `lyid og github2.png`), logo grup, foto profil berlogo. Banner OG-nya **cool-toned / synthwave** — tidak cocok untuk palet Tanah Liat tanpa recolour; jangan dipakai sebagai visual halaman.

---

## Catatan halaman selesai — `lyid-scripts.html` (28 Nov 2026)

Produk utama: 19 bot, tabel 5 kolom yang tadinya `min-width:780px` dengan scroll horizontal tersembunyi.

**Yang diubah:**
- Token Tanah Liat disalin dari `index.html` (tidak ada token baru). Hex biru/ungu/cyan/green hilang semua.
- Tabel: `min-width` dihapus. Di bawah 760px tiap baris jadi kartu bertumpuk (nama + chain sebaris, fungsi, harga, lalu dua tombol selebar kartu). Tidak ada lagi scroll horizontal tanpa affordance.
- Tombol `Kode`/`Beli`: 44px min (desktop) → 46px penuh di mobile. Sebelumnya `Beli` cuma 22×20px.
- Maskot: `MASCOT-HOLDING-PACKAGE` tampil nyata di atas plat kertas 132–196px di hero gelap, plus `MASCOT-HOLDING-CODE-SCREEN` 112px di section terang. Bukan lagi `opacity:.08`.
- FAQ: 7 `div` → `<details>/<summary>` native dengan indikator `+`/`−` dari pseudo-element (bukan emoji).
- Emoji `●` di badge diganti titik CSS. `·` di footer diganti layout.

**Jebakan yang kena sesi ini (catat biar tidak terulang):**
- `.btn--line` yang dibuat untuk permukaan gelap dipakai ulang di section terang → kontras 1.06:1. Solusi: varian `.btn--outline` terpisah. Jangan pakai token `--on-dark` di atas `--paper`.
- `thead th{position:sticky}` bikin sampler kontras membaca background `--paper-2` milik header, bukan tombol accent di bawahnya → laporan palsu 1.16:1. Sticky header di tengah halaman juga tidak ada gunanya untuk tabel 19 baris. Dihapus.
- `<details>` yang tertutup tetap punya layout box, jadi teks jawaban ikut tersampling sebagai "teks tak terlihat". Perlu `.qa:not([open]) > *:not(summary){display:none}`.
- `align-items:start` di grid paket bikin kartu VIP lebih tinggi dan tombolnya tidak sebaris. Pakai `stretch` + `flex:1` di `ul`.

**Hasil audit:** 320/375/390/414/768/1024/1440 → `overflow=0 fails=0`. `smallTap=0` (semua target ≥44px), `hScrollers=0`, `tableMinW=0`. Audit yang sama diulang di production: identik.
**Verifikasi konten:** 24 harga (multiset identik), 19 nama bot, 19 pasang link `Kode`+`Beli`, dan seluruh kalimat copy cocok verbatim vs `_backup-2026-11-28-p0/lyid-scripts.pre-redesign.html`.
**Deploy:** `vercel --prod --yes`, md5 production `aebf33cf98f33bbcf7a375c0295106d5` == local.

---

## Catatan halaman selesai — `setup-guide.html` + `company.html` (28 Nov 2026)

### `setup-guide.html`
Panduan 5 langkah, sebelumnya 7 emoji + 2 `background-clip:text`.

- Token Tanah Liat dari `index.html`. Hex biru/ungu/`#7db3fb`/`#22c55e` hilang semua.
- Emoji jadi label teks: `💡` → blok `.note` berlabel **TIP**, `⚠️` → **PERINGATAN** (border kiri hitam, bukan kuning), `☐` ×5 → kotak CSS `border:1.5px solid accent`.
- Ditambah **step index rail** (5 chip lompat ke langkah) karena halaman ini panjang dan linier — pola sama seperti `.filters` di index.
- `pre` pakai `white-space:pre-wrap` + `overflow-wrap:anywhere` supaya URL proxy panjang tidak memaksa scroll horizontal.
- Link inline di dalam prosa (`nodejs.org`) dapat hitbox 44px lewat `padding`+`margin` negatif, jadi ritme baris tidak berubah.
- Copy + **6 blok kode verbatim** vs backup (dicek satu per satu, bukan cuma kata).

### `company.html`
Halaman paling biru (12× `#3b82f6`) dan satu-satunya yang masih memuat **Tailwind CDN**.

- **Tailwind CDN dicabut total.** Utility class (`container mx-auto px-6`, `grid grid-cols-*`, `text-center`) diganti CSS sendiri. Ini menghapus satu request render-blocking ~300KB dan membuat halaman tidak lagi bergantung pada layanan luar.
- 7 emoji: 4 ikon lini bisnis → rail bernomor **01–04**; 3 avatar tim → monogram `M`/`A`/`C` di kotak bergaris.
- Hero `linear-gradient(135deg,…)` + logo overlay `opacity:.06` → plat ink rata + maskot nyata 186px di atas plat kertas.
- 6 section `text-align:center` → rata kiri dengan `.sec-head` (max-width 62ch).
- `transition:all` ×2 → properti eksplisit.
- Link anggota tim (GitHub/X/Telegram) awalnya cuma teks kecil; hitbox 44px sudah ada tapi **tidak terlihat**, jadi vision benar melaporkannya sebagai target kecil. Diperbaiki jadi chip berbingkai.
- `.line-foot` pakai grid `1fr auto` supaya tombol CTA keempat lini duduk di satu sumbu vertikal, bukan bergeser mengikuti panjang teks harga.
- Anchor `#services` lama dipertahankan (`<span id="lines">`) supaya link masuk dari halaman lain tidak mati.

**Hasil audit keduanya:** 320/375/390/414/768/1024/1440 → `overflow=0 fails=0`, `smallTap=0`, `hScrollers=0`. Diulang di production: identik.
**md5 production:** `setup-guide.html` `73e72b82…` · `company.html` `fb24daea…` — keduanya == local.

### md5 production 7 halaman terakhir (28 Nov 2026, semuanya == local)
| Halaman | md5 |
|---|---|
| `order.html` | `cc91d32d2135036b2d0b6a630e3f5976` |
| `order-academic.html` | `4ba45667c19aa2ee62b71a9b6dbeeb52` |
| `community.html` | `084da54d178c9ac766711db7488174e5` |
| `case-studies.html` | `89b81a95dff2596dcdee91da0120e216` |
| `blog.html` | `afa6ed519a5bf46278bf9dd26c6879f8` |
| `waitlist.html` | `eb2589ce2edac22b624846d465b7343f` |
| `mini-app.html` | `a408ab8d16b7e15ad1315772fd00069c` |

`company.html` `05d5e5323a3e50c0856c2ca2bf051050` juga == production setelah perbaikan Discord + judul.
(`community.html` berubah dari `13522ae3…` ke `084da54d…` karena swap invite Discord.)

> **`sites/hukum-pratama/index.html` md5 di baris ini sudah tidak berlaku.** Nilai lama
> `5d7d36f76913ec55b25e886f088d426b` digantikan **`bc83135fcb7be21d3335d0fbefb750f0`** oleh copy fix
> 28 Nov 2026 (kalimat "bahan-bahan segar", tombol hero, label form). Nilai terkini selalu di tabel
> "md5 production setelah copy fix" di bagian bawah — jangan pakai angka di paragraf ini lagi.

Verifikasi: `curl -sL https://www.ralies.biz.id/<nama-tanpa-.html>` lalu `md5sum` — hasilnya
identik dengan file lokal untuk ketujuhnya. Audit production (320/390/768/1440) juga
`overflow=0 fails=0` di semua halaman. Commit: `57068ee`.

### Pelajaran yang bisa dipakai ulang
- **Komentar CSS sendiri bisa memicu gate anti-slop.** Menulis `blue #3b82f6 + purple #8b5cf6` di header komentar membuat grep menemukan hex terlarang. Tulis dalam kata, bukan hex, saat mendokumentasikan "sebelum".
- **Jangan recycle tombol bertema gelap di atas kertas.** `.btn--line` dengan `color:var(--on-dark)` di section terang = 1.06:1. Butuh varian `.btn--outline`.
- **Hitbox 44px yang tidak terlihat tetap terbaca sebagai target kecil.** Kalau target perlu besar, beri border/background supaya terlihat.
- **`overflow-x:auto` pada `pre` bukan solusi** untuk kode panjang di mobile — `pre-wrap` lebih baik karena tidak menyembunyikan apa pun.
- Halaman tanpa `<table>` akan membuat skrip tap-target crash (`getComputedStyle(null)`). Pakai `tap_any.js` dengan guard.

---

## Catatan halaman selesai — 7 halaman terakhir (28 Nov 2026)

### Halaman order: temuan yang paling penting

`order.html` **tidak pernah punya backend** dan tidak pernah mengaku punya — tapi panel
"Order Terkirim!" palsu: handler-nya hanya `display:none`, sementara teksnya menjanjikan
"Tim kami akan menghubungi Anda" seolah ada yang tercatat. `waitlist.html` sama, bahkan lebih
parah: `submitForm()` cuma menyembunyikan form lalu mencetak "✓ Berhasil Daftar! Cek email
untuk konfirmasi" tanpa menyimpan apa pun dan tanpa mengirim email.

Yang diubah di `order.html` / `order-academic.html`:
- Panel sukses diganti **hand-off panel** yang menyatakan order **belum masuk** sampai user
  menekan Kirim di WhatsApp. Ada blok "Belum ada backend — dan kami tidak berpura-pura punya"
  di atas form, plus `<noscript>` yang menyebut nomor WA kalau JS mati.
- **8 state form** dibuktikan dengan pengukuran, bukan diklaim: default / hover / focus /
  active / disabled / loading / error / success. Nilai computed-nya dicatat di
  `order_states.log` (mis. hover border `rgb(90,79,72)`, focus `rgb(163,84,51)` + ring
  `rgb(246,231,220) 0 0 0 3px`, loading `disabled=true aria-busy=true` + spinner).
- Error menyebut **apa yang salah dan cara memperbaikinya**, dikumpulkan di ringkasan
  `role="alert"` dengan tautan ke field; error hilang begitu field diperbaiki.
- `order-academic.html` dapat validasi **per langkah** (deadline lewat ditolak, tier wajib),
  ringkasan `<dl>`, dan tombol "Isi order baru" yang benar-benar mereset.
- Semua harga & copy verbatim vs backup: `order` 13 token harga identik, `order-academic`
  5 token identik. Satu-satunya perubahan teks adalah 9 baris yang memang palsu/menyesatkan
  (daftar di `copycheck2.py`), bukan bagian harga.

### Halaman bukti sosial: 3 kutipan palsu + angka karangan

`case-studies.html` versi lama memuat tiga blok kutipan bergaya testimoni
("Bot jalan sendiri, saya cuma monitor log sesekali") **tanpa sumber** — tidak ada pelanggan
yang mengucapkannya. Angka PeakAI-nya juga tidak cocok dengan log: halaman menulis
*13 wallet aktif, streak 7 hari, ~845 Genesis*; `peakai-bot/logs/peakai.log` mencatat
**1 akun, 2 check-in berhasil, 35 Genesis**, lalu `Session invalid — re-login needed`.

Struktur baru: tiap kasus jadi **record** (`Masalahnya / Yang dikerjakan / Bukti dari log /
Yang tidak diklaim`) dan dibuka dengan blok **Koreksi** yang mencoret klaim lama secara
eksplisit. Angka yang dipakai semuanya bisa ditunjuk balik:
- PeakAI: 15 + 20 = 35 Genesis, dari `logs/peakai.log`
- MeyHub: 6/6 benar, hari 26/38, pool 3.552 MEY, dari `data/last-run.txt`
- Unicity: 2.649 pts (Lv13, #15529) dan 4.091 pts (Lv18, #8723), dari
  `dashboard/runs/unicity-bot-1782829520946.json`

`community.html` juga dibangun ulang dari "4 angka besar + 16 baris status palsu (semua
`Active`) + timeline karangan" menjadi **status board** dengan kolom Sumber per baris:
19 bot / 13 chain (dari katalog), 19 lisensi aktif dipegang 9 orang (dari `licenses.db`),
13 demo, 169 repo publik & 813 subscriber & 527 member (dicek live). Angka yang tidak bisa
diverifikasi dari luar (pendapatan, jumlah klien, testimoni) **tidak ditampilkan** dan
alasannya ditulis.

### mini-app.html: 0 media query, benar-benar jalan tanpa breakpoint

Trik: satu kolom `width:min(100% - 2*var(--pad), 520px)`, semua gap & type pakai `clamp()`,
`grid-template-columns:minmax(0,1fr) auto` supaya harga `Rp 1.250.000` tidak pernah
mendorong baris melebar. Diuji di **280/300/320/360/375/390/414/768/1440** → 0 overflow.
Bilah "keranjang" `position:fixed` dibuang: selain menutupi kolom harga saat screenshot,
itu pola checkout palsu — tidak ada isi keranjang yang pernah tersimpan.

### waitlist.html: "1 layar penuh" harus diukur, bukan dikira

Versi pertama saya masih 1466px di 320×640. Diukur ulang dengan `h_page.js` dan dirapatkan
sampai **pas di 6 viewport**: 320×640, 375×667, 390×844, 414×896, 768×1024, 1440×900
(`docH == vh` di semuanya). Form email dipindah ke balik `<details>` supaya tingginya stabil.

### Jebakan baru yang kena sesi ini (tambahkan ke daftar lama)

1. **`.foot` di base CSS bertabrakan dengan footer lokal.** `waitlist` memakai class `.foot`
   untuk footer terangnya, tapi base CSS punya `.foot{background:var(--ink)}` untuk footer
   gelap → teks muted di atas ink = **2.11:1** (6 fail). Solusi: nama unik `.wfoot`.
2. **Media query yang ditulis lebih awal kalah oleh rule base yang spesifisitasnya sama.**
   Blok `@media(max-height:700px)` saya taruh sebelum `.wfoot p{...}` sehingga diabaikan dan
   halaman tetap 671px. Media override harus **di akhir** stylesheet.
3. **`<details>` tertutup tetap memberi layout box ke anaknya** → sampler kontras melaporkan
   tombol "Kirim lewat WhatsApp" sebagai 1.08:1 (false positive; `elementFromPoint` = null,
   `detailsOpen=false`). Fix yang sama seperti catatan lama:
   `details:not([open]) > *:not(summary){display:none}`.
4. **`playwright` menghitung `<input>` 18px di dalam `<label>` sebagai tap target kecil.**
   Target sebenarnya adalah kotak label. `tap_any.js` sekarang mengukur `closest('label')`
   kalau tinggi label ≥44px — kalau tidak, 24 false positive per halaman.
5. **`window.open` bisa diblokir**, jadi panel sukses wajib punya tombol/link nyata
   (`#waOpen`) dan tombol salin, bukan hanya `window.open`.
6. **Maskot `position:absolute` di kanan bawah menyebabkan overflow 14px di 320px.**
   Di bawah 600px maskot harus ikut flow (`position:relative` + `margin-left:auto`).
7. **`text-align:center` di dalam tombol/pill itu wajar** — gate anti-slop hanya berlaku
   untuk section. Grep mentah akan menghasilkan false fail; cek konteksnya.

### Alat baru di folder audit
- `gates.py` — scan 8 gate anti-slop + hitung pemakaian class motion per halaman
- `h_page.js` — ukur `docH` vs `vh` (untuk syarat "1 layar penuh")
- `h_block.js` — breakdown tinggi per blok kalau halaman kegedean
- `ovf_page.js` — cari elemen yang melewati viewport (bukan cuma `scrollWidth`)
- `copycheck2.py` — banding verbatim vs backup, dua lapis: exact + case-folded, plus
  multiset harga; baris yang hilang harus dideklarasikan, kalau tidak jadi `UNDECLARED`
- `order_states.js`, `acad_states.js` — bukti 8 state + alur submit per langkah

---

## Motion system — diputuskan council 28 Nov 2026 (berlaku semua halaman)

**Verdict:** CSS-first, tanpa library runtime. Ledger: `~/LYID-BOTS/_decisions/LEDGER.md`.

Alasannya bukan "library jelek", tapi temuan rank-1: `.rise` punya CSS + IntersectionObserver
tapi **0 elemen memakainya di 5 halaman**, dan situs punya **0 `@keyframes`**. Menambah
Lenis/GSAP di atas itu akan menyamarkan dead code, bukan memperbaiki motion.

Riset yang dipakai (semua dicek, bukan diasumsikan):
- `animation-timeline` = **Baseline 2026, "newly available" sejak Okt 2026** (MDN) → aman sebagai *enhancement*, belum sebagai fondasi.
- Cross-document view transitions: Chrome 126+, Safari 18.2+, **Firefox partial** (caniuse) → dipakai dengan `@view-transition` yang otomatis diabaikan Firefox.
- npm: lenis 1.3.29 MIT · motion 14.14.0 MIT · animejs 4.5.0 MIT · gsap 3.15.1 — semuanya tersedia, **sengaja tidak dipakai**.

### Cara pakai `assets/motion.css`
Satu file, di-link di `<head>` setiap halaman. Tidak ada JS yang ikut.

| Class | Untuk apa | Jangan dipakai di |
|---|---|---|
| `.m-rise` | satu reveal per section (judul section saja) | body text, setiap kartu |
| `.m-lift` | kartu yang memang bisa diklik (hover 3px + border + shadow) | halaman dokumen (`setup-guide`) |
| `.m-underline` | link nav/footer (garis tumbuh dari kiri) | tombol solid |
| `.m-progress-wrap` + `.m-progress` | bar progres baca, anak pertama `<main>` | halaman 1 layar |

Token: `--dur-micro:120ms` · `--dur-short:220ms` · `--dur-long:420ms` ·
`--ease-out`/`--ease-in`/`--ease-in-out`. **Durasi mentah (`.18s` dsb) tidak boleh muncul lagi.**

### Kontrak yang tidak boleh dilanggar
1. Tidak ada rule yang menetapkan `opacity:0` sebagai base state. Kalau browser tak mendukung, konten **tampil**.
2. Tidak ada JS di file ini. Reveal jalan dengan JS mati (sudah diuji: wheel-scroll tetap reveal).
3. `prefers-reduced-motion` menang atas semuanya, plus safety-net `opacity:1 !important` untuk `.m-rise`.
4. Hanya `transform` dan `opacity` yang dianimasikan.

### Angka yang terukur (bukan perkiraan)
- Reveal span: **280px of scroll** pada viewport 900px. Pakai `cover 12% → cover 42%`.
  **Jangan pakai `entry 8% → 55%`**: untuk heading 82px itu hanya ~24px scroll dan tak terasa —
  sudah diukur dan diganti.
- Card lift: `translateY(-3px)` terkonfirmasi dari computed transform.
- Progress bar: 0 di atas → 1.000 di dasar.
- 5 halaman × 7 lebar: `overflow=0 fails=0`, `smallTap=0`, `hScrollers=0` (lokal & production).

### Regresi aksesibilitas yang ketemu saat audit motion (sudah diperbaiki)
- `index.html`: burger di-flex-shrink jadi **15px** di 320px dan terdorong 7px keluar viewport oleh CTA → `.nav-cta` disembunyikan di bawah 460px + `flex:0 0 auto` pada burger.
- `index.html`: brand 39px, nav link 41px, footer link 29px lebar → semua 44px.
- `pricing-card.html`: link kontak 23px tinggi → 44px; `.hd`/`.sheet` `overflow:hidden` → `clip` (hidden membuat scroll container palsu).

---

## Catatan halaman selesai — `lyid-academic.html` (28 Nov 2026)

Bukan sekadar ganti palet: halaman ini punya **testimoni palsu** dan struktur yang salah untuk isinya.

**Yang diubah:**
- Palet Tanah Liat. 21 nilai warna turun jadi satu aksen. 3 gradient + 1 `@keyframes pulse` infinite hilang.
- **Makrostruktur baru: Tariff Sheet (baris bertarif), bukan grid kartu.** Isinya menu 8 layanan dengan harga — grid kartu ikon memaksa mata memindai 7 kotak untuk membandingkan harga. Baris tabel lebih cepat dibaca dan tidak mengulang pola `index`/`company`.
- 17 emoji dibuang: ikon layanan → teks, `☰` → burger CSS, `←`/`↗` → teks, `◆`/`•` → garis CSS.
- Tabel surcharge tadinya `display:block; overflow-x:auto` (scroll tersembunyi untuk tabel 2 kolom!). Sekarang tabel sungguhan.
- Kartu paket skripsi **tidak punya CTA sama sekali** — ditambah 3 tombol ke WhatsApp yang sama dengan deep-link yang sudah ada.

**Bug konten yang DILAPORKAN, bukan diam-diam diubah:**
Blok testimoni menampilkan kutipan `"Alhamdulillah skripsi selesai tepat waktu..."` yang diatribusikan ke pelanggan, dengan label kecil `— Contoh testimoni (placeholder)`. Itu karangan yang dipajang seperti ulasan asli. Diganti dengan notice jujur yang menyatakan belum ada testimoni. **Satu-satunya teks yang hilang dari halaman** dibanding backup adalah kutipan itu — semua harga (12/12) dan 10 link WhatsApp identik.

**Verifikasi:** 7 lebar `overflow=0 fails=0`, `smallTap=0`. Production md5 `7edd476674130f8adc46c5092ca042b7` == local.

---

## Perbaikan P0 yang sudah selesai (jangan diulang)

1. `04-toko-online.html` — 30 rule teks putih di halaman krem (1.03:1) → 0 fail
2. `order.html` — img maskot 400px di box 140px → overflow 246px@768 → 0
3. `--muted #71717a` (3.67:1) → `#9a9aa5` (6.36:1) di 13 halaman
4. Putih di `--blue` (3.68:1) → ink `#0b1220` (5.09:1), gradient tombol → solid
5. `.stat-val` `text-fill:transparent` di kotak biru → angka tak terlihat → fixed
6. Overlay hero menutupi tombol (`lyid-scripts`) → z-index fixed

---

## Alat audit yang WAJIB dipakai

Semua di `C:/Users/raman/AppData/Local/hermes/cache/scratch/ralies-audit/`

**`contrast.js`** — pemeriksa kontras sejati. Sembunyikan semua glyph → screenshot → sampling warna piksel latar asli di tengah tiap elemen teks → hitung WCAG. Ini menangani gradient/foto yang tidak terbaca oleh pemeriksa berbasis CSS.

```bash
cd /c/Users/raman/AppData/Local/hermes/cache/scratch/ralies-audit
unset PLAYWRIGHT_BROWSERS_PATH
PAGES=lyid-scripts.html PREFIX=X WIDTHS=320,375,390,414,768,1024,1440 \
NODE_PATH="C:/Users/raman/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules" node contrast.js
```

Untuk production tambahkan `BASE="https://www.ralies.biz.id/"`.

**Pitfall yang sudah kena:**
- `PLAYWRIGHT_BROWSERS_PATH` env Hermes menunjuk folder yang tidak ada → **wajib `unset`**
- Sampling di tepi elemen pill (radius 999px) menghasilkan kontras palsu → sampler sudah diperbaiki ke titik tengah
- `background-clip:text` + `-webkit-text-fill-color:transparent` di atas kotak solid = teks tidak terlihat. Kalau mengganti gradient jadi warna solid, **hapus juga `text-fill:transparent`**

**Server lokal**: `python -m http.server 8899` dari root repo (background).

---

## Alur kerja per halaman

1. Baca halaman + hitung inventaris (emoji, gradient, font size <1rem, hex unik)
2. Backup ke `_backup-2026-11-28-p0/<nama>.pre-redesign.html`
3. Tulis ulang pakai token Tanah Liat + 1 aksen
4. Ganti emoji → teks atau bentuk CSS (✓ jadi pseudo-element border-rotate)
5. Maskot: tampilkan nyata, jangan `opacity:.12`
6. `node contrast.js` di 7 lebar → harus `overflow=0 fails=0`
7. Verifikasi copy & harga **verbatim** vs backup (script di bawah)
8. Screenshot → cek visual (vision_analyze)
9. Deploy + verifikasi production (md5 match + audit live)

**Verifikasi copy/harga** (wajib, karena user melarang ubah copy/harga tanpa konfirmasi):

```python
import re, os, html
def norm(t):
    t=re.sub(r'<style.*?</style>','',t,flags=re.S)
    t=re.sub(r'<script.*?</script>','',t,flags=re.S)
    t=re.sub(r'<[^>]+>',' ',t)
    return " ".join(html.unescape(t).split())
old=norm(open(BACKUP).read()); new=norm(open(LIVE_LOCAL).read())
# normalise dash variant sebelum banding harga
```

---

## Aturan user yang tidak boleh dilanggar

- **Copy & harga tidak boleh diubah tanpa konfirmasi.** Harga di `mini-app.html` + `pricing-card.html` sudah final (Rp 80K→120K, 65K→100K, 95K→150K, 200K→300K/bln) — jangan diubah lagi.
- **Zero deletion** — file lama ke `_backup-<tanggal>/`, jangan hapus.
- Preview dulu sebelum commit perubahan visual.
- Deploy hanya setelah audit bersih + user setuju.
- Lapor dengan bukti (screenshot + angka), bukan klaim.
- Bahasa Indonesia untuk obrolan; konten web tetap Indonesia.

---

## Demo di `sites/` — SELESAI 28 Nov 2026 (12 demo + 5 sub-halaman)

Angka = jumlah elemen teks gagal WCAG AA dari `contrast.js` (sampling piksel latar asli),
diukur 320/390/768/1440. Semua **overflow=0**. Kolom md5 = production == local, diverifikasi
`curl | md5sum` setelah `vercel --prod`.

| Demo | fails SEBELUM | fails SESUDAH | md5 production |
|---|---|---|---|
| `05-crypto-web3` | 61/61/61/66 | **0** | `aa8a9fb10fc1fc0ce45d4c382cbd98a7` |
| `02-startup` | 59/59/59/63 | **0** | `54b37cea10dd4e0df668617ac0b68b57` |
| `06-klinik` | 59/59/58/59 | **0** | `c86dfee45780d1691112b6f3ca1bd2e8` |
| `07-wedding` | 38/38/37/35 | **0** | `78dc5e7aef7a4b000ecc55940ef3f47d` |
| `03-creative-agency` | 13-24 | **0** | `af742ee794cb0cab56713e76539e000a` |
| `01-restoran` | 14 | **0** | `0d43baf00b23d6d11b806e4c2b5db919` |
| `properti-premium/` | 14 | **0** | `c8f2aaec513117bfdf608945096c130a` |
| `grand-hotel/` | 14 | **0** | `cb90569ffec2f9d45813904ccbbc0fa6` |
| `hukum-pratama/` | 14 | **0** | `bc83135fcb7be21d3335d0fbefb750f0` |
| `edu-academy/` | 14 | **0** | `0cf8cee3e68ad3ac239cf184a854ecff` |
| `yayasan-harapan/` | 13 | **0** | `2f8be4ac50ff848ff53133c918c4d0fe` |
| `maju-bersama/` | 23 + 24 smallTap | **0 + 0** | `456122c763b0db8cfcd8b6c0ffa2db6f` |
| `04-toko-online` | 0 | **0** | `688a40dd…` (root) / `f929ca75…` (`sites/`) |

Sub-halaman `maju-bersama` (berbagi `style.css`) semua **0 fails**: tentang, layanan, produk,
galeri, kontak. `style.css` md5 `d5d446d05f5013f4a84d1cc99dc11aa0`.

**Audit LIVE production:** 48 baris (12 demo × 4 lebar) → **48/48 `fails=0 overflow=0`**,
5.727 elemen teks tersampling. `contrast-LIVE12.json`.

### Penyebab utama yang SALAH didiagnosis sebelumnya

`05-crypto-web3` dan `02-startup` adalah demo **gelap**. `gen/fix_demo_themes.py` menempelkan
blok override **tema terang** ke keduanya (`--muted:#575757` di atas `#09090b`), sehingga
`--muted` jatuh ke **2.65:1** dan meledakkan hitungan ke 61/59. Yang benar: hapus blok itu,
lalu bangun ulang dengan palet gelap terukur (`text 16.27:1, muted 7.52:1, accent 6.69:1`,
dan tombol berisi accent memakai warna dasar sebagai tinta — bukan putih).

### Makrostruktur: 5 template tidak lagi satu salinan

Sebelumnya `<style>` byte-identik (md5 `6da01704…`). Sekarang tiap demo punya arsitektur
bagian sendiri, bukan cuma warna berbeda:

| Demo | Makrostruktur |
|---|---|
| `properti-premium` | **spec sheet** — tiap listing satu baris: foto \| nama+desc \| `<dl>` spesifikasi \| harga |
| `grand-hotel` | **rate board** — kamar sebagai strip 4-up, harga di pita bawah kartu |
| `hukum-pratama` | **dossier** — praktik hukum bernomor, kredensial sebagai daftar hairline |
| `edu-academy` | **kurikulum** — tabel data kursus (level/durasi/harga), header kolom nyata |
| `yayasan-harapan` | **impact report** — fakta per program + angka jangkauan (tanpa bar persen) |

Style md5 masing-masing kini berbeda: properti `29e4c4e3…`, hotel `8a833bd3…`,
hukum `25ef009d…`, edu `d94ee88f…`, yayasan `425338e7…`.

### Jebakan baru yang kena sesi ini (jangan diulang)

1. **`overflow:hidden` di `<head>` tanpa tag `<style>`.** Enam halaman `maju-bersama` membawa
   fragmen CSS mentah (`.nav-pill` + gradient biru) langsung di `<head>`, **tanpa** `<style>`.
   Skrip audit berbasis `<style>` tidak melihatnya, tapi browser mengabaikannya → navbar
   kehilangan gaya. Fragmen 751 byte dihapus dari 5 sub-halaman.
2. **Tombol "Portfolio" `position:fixed` menutupi logo.** Di `05/02/06/07` pill itu duduk di
   atas wordmark dan vision melaporkannya sebagai tabrakan nyata. Dipindah jadi item nav biasa.
3. **`.back` yang sama juga menutupi hero di 320px** dan membuat logo gagal kontras 1.16:1
   (putih di atas foto terang). Nav 07 sekarang punya latar solid, bukan transparan.
4. **`1fr` tidak mau menyusut di bawah min-content.** Grid `.work` (03) `1fr 1fr` membuat kartu
   340px berisi konten 355px → `hScroller` palsu. Wajib `repeat(2,minmax(0,1fr))` + `min-width:0`.
5. **`<table>` asli tidak bisa dipaksa muat di 320px.** Tabel harga 02 punya min-content 384px
   di kolom 272px → sel terpotong tanpa cara menjangkaunya. Diganti "tabel" ARIA berbasis CSS
   grid yang menumpuk jadi pasangan label+nilai di bawah 760px.
6. **`opacity:0` sebagai base state melanggar kontrak motion.** `.fade-up`/`.stagger-item` di
   `maju-bersama` menyembunyikan konten saat JS mati, dan **di tengah transisi** sampler kontras
   membaca tombol di bawahnya sebagai 1.05:1 → fail palsu. Base state harus `opacity:1`.
7. **Caption galeri yang hanya muncul saat hover** terbaca sebagai teks tak terlihat (1.05:1)
   dan tidak bisa dibaca di perangkat sentuh. Caption sekarang selalu tampil.
8. **Diff per-baris menipu saat heading berubah struktur.** "Hukum Korporasi" tampak "hilang"
   padahal sekarang ada di dalam `<h3>Hukum Korporasi <span class="tag">`. Verifikasi copy
   harus pakai **multiset kata**, bukan diff baris.
9. **`transition:all` → `transition-property:...` masih menyisakan `transition:.3s` shorthand**
   di `style.css` maju-bersama. Gate harus memeriksa shorthand `transition:` yang membawa waktu
   mentah, bukan hanya nilai `transition-duration:` yang eksplisit.

### Angka & klaim yang dibuang (tidak dikarang)

- `yayasan-harapan`: bar progres **100% "Target tercapai"** di keempat program adalah karangan
  saya sendiri — tidak ada target di sumber mana pun. Diganti daftar fakta + angka jangkauan
  yang memang tertulis di copy asli (500+ penerima, 20 desa, 300+ usaha, 10.000 pohon).
- `02-startup`: angka 500+/10M+/99.9%/4.9-5 diberi label eksplisit "angka demo" / "target,
  bukan hasil pengukuran" di section "Yang kami ukur sendiri".

### Copy: apa yang berubah dan tidak

Harga, nama, kontak, dan FAQ **verbatim** vs backup di semua demo (dicek per token multiset).
Satu-satunya teks yang hilang adalah glyph emoji (→ bentuk CSS/teks) dan teks yang saya
kembalikan setelah sempat terlewat: `<title>` asli 4 demo, "Order via WhatsApp" (5 demo),
"Informasi Kontak" (5 demo), "Proses Kreatif Kami" (03), tag kamar hotel, dan tombol
"Reservasi Meja" di hukum + yayasan.

**Bug copy warisan restoran: SUDAH DIBERESKAN 28 Nov 2026** (lihat bagian "copy fix 5 template + `04-toko-online`" di atas). Kelima template kini punya kalimat, tombol hero, judul section, dan label form sesuai bidangnya. Tombol "Reservasi Meja" di `properti-premium` memang tidak pernah ada — hero-nya sudah "Jadwalkan Survei".

### Alat baru di folder audit

- `tap_pages.js` — tap target untuk BANYAK halaman sekaligus (versi lama hardcode satu PAGE)
- `shots_demo.js` — screenshot fullPage 390+1440 per halaman, dengan scroll-walk agar lazy image termuat
- `region_shot.js` — screenshot satu region + laporan `naturalWidth` tiap `<img>` (untuk membedakan
  "gambar rusak" vs "artefak screenshot fullPage")
- `sc_find.js` / `sc_kid.js` — lacak scroll container palsu sampai ke elemen anak yang meluber
- `probe_css.js` — dump computed bg/color + rantai parent untuk satu selector
- `gates_demos.py` — gate anti-slop untuk semua demo, dengan pengecualian eksplisit untuk
  `01ms` (reduced-motion) dan `overflow:hidden` di `.sr-only`
- `prod_md5.py` — banding md5 lokal vs production untuk 20 file sekaligus (5 template + `04-toko-online` root & `sites/` + `maju-bersama` family). Ingat: demo folder pakai trailing slash, demo flat tanpa `.html`.
- `gen/build_template_family.py` — generator 5 template (tiap demo satu makrostruktur)
- `gen/fix_maju_css.py`, `gen/fix_pass2.py` — perbaikan `style.css` maju-bersama

**Backup:** `_backup-2026-11-28-demos/` (12 file `.pre.html` + `maju-bersama__style.pre.css`).
**Commit & deploy:** `vercel --prod --yes` → READY, 18/18 md5 match.

---

## Catatan halaman selesai — copy fix 5 template + `04-toko-online` (28 Nov 2026)

Sesi ini **hanya teks**. Layout, palet, CSS, class, struktur, harga, dan anchor `id="jadwal"` tidak disentuh.

### Perubahan per file

| File | Kalimat "bahan-bahan segar…" jadi | Tombol hero | `<h2>` #jadwal | Label jam (2×) | Label jumlah (2×) | Opsi jumlah |
|---|---|---|---|---|---|---|
| `properti-premium` | Setiap unit kami survei sendiri sebelum masuk daftar, supaya spesifikasi dan legalitasnya sesuai iklan. | *(tetap "Jadwalkan Survei")* | *(tetap)* | *(tetap "Jam Survei")* | *(tetap "Jumlah Pengunjung")* | *(tetap)* |
| `grand-hotel` | Kami meninjau setiap kamar secara berkala, dari kebersihan linen sampai detail kamar mandi. | Reservasi Meja → **Pesan Kamar** | Reservasi Online → **Reservasi Kamar** | Jam Kedatangan → **Jam Check-in** | Jumlah Orang → **Jumlah Tamu** | 1 tamu / 2 tamu / 3-4 tamu / 5-6 tamu / Rombongan 7+ tamu |
| `hukum-pratama` | Setiap perkara ditangani langsung oleh advokat di bidangnya, bukan dilimpahkan ke pihak lain. | Reservasi Meja → **Jadwalkan Konsultasi** | Reservasi Online → **Jadwalkan Konsultasi** | Jam Kedatangan → **Jam Konsultasi** | Jumlah Orang → **Bidang Hukum** | Hukum Korporasi / Perdata / Intelektual / Pidana / Belum yakin |
| `edu-academy` | Materi kursus kami perbarui mengikuti praktik industri, dan tiap kelas punya mentor yang membimbing langsung. | Reservasi Meja → **Konsultasi Kursus** | Reservasi Online → **Konsultasi Kursus** | Jam Kedatangan → **Jam Konsultasi** | Jumlah Orang → **Jumlah Peserta** | 1-6 peserta, Rombongan 7+ peserta |
| `yayasan-harapan` | Setiap program kami jalankan bersama warga setempat, dari perencanaan sampai pendampingan. | Reservasi Meja → **Jadi Relawan** | Reservasi Online → **Daftar Relawan** | Jam Kedatangan → **Jam Kegiatan** | Jumlah Orang → **Jumlah Relawan** | 1-6 relawan, Rombongan 7+ relawan |

Paragraf `<p>` #jadwal ditulis ulang per bidang (mis. hotel "Pilih tanggal menginap dan jam kedatangan", hukum "…konsultasi awal dengan advokat kami", yayasan "…kegiatan yang bisa Anda bantu"). Tombol submit form ("Reservasi via WhatsApp") **tidak diubah** — masih netral untuk semua bidang.

### `04-toko-online.html` (+ `sites/04-toko-online.html`, dua-duanya live)

Copy-nya **sudah bersih sebelum sesi ini** — tapi bukan karena catatan lama "basi". `git log -S` menunjukkan `04-toko-online.html` dan `sites/04-toko-online.html` memang pernah memuat `Rendang`/`Soto`/`Reservasi Meja`, dan **seluruhnya dihapus di commit `a26cafb` hari yang sama (28 Nov, 15:13 WIB)** — sesi batik+properti sebelumnya, bukan sesi ini. Yang tersisa dan benar-benar ada sekarang cuma sisa visual:

*(Catatan: butir "Google Maps Embed Placeholder" di HANDOFF lama **masih benar** — string itu masih ada 1× di ketujuh file termasuk `04-toko`. Sesi sebelumnya hanya memperbaiki copy produk dan form, bukan placeholder peta.)*

- 4 emoji ikon kontak `📍📞📧🕐` → label teks **Alamat / Telepon / Email / Jam** di `<span class="icon">` yang sama, dengan `min-width:66px` supaya sejajar.
- 2 gradient hero (`linear-gradient` plat + `radial-gradient` overlay) → `background:#2b1f18` solid; `.hero::before` dicabut.
- `transition:all .25s` di `.btn-outline` → `transition:background-color .25s,border-color .25s`.
- Bonus aksesibilitas: `.back-chip`, `.nav-links a`, `.btn-wa` dapat `min-height:44px` (+`min-width:44px` untuk nav) — sebelumnya 42px/18px, dilaporkan `tap_pages.js`.

### Verifikasi (angka, bukan klaim)

- **Kontras 4 lebar (320/390/768/1440), lokal:** 20/20 baris untuk 5 template → `overflow=0 fails=0`. Setelah deploy diulang di production: **identik**. Tambah `sites/04-toko-online` → 24/24 `fails=0`.
- **Tap target:** `tap_pages.js` 5 template → `TAP: ALL CLEAN`. `04-toko` awalnya `worst=6` (back-chip 42px, nav 18px, btn-wa 42px) → setelah perbaikan **`ALL CLEAN`** (0 di 8 baris).
- **Gate anti-slop:** 5 template `[0,0,0,0,0,0]` + `ovHidden=0 rawDur=0` → **ALL CLEAN**. `gates_demos.py` versi lama melaporkan 23 hard failure, **semuanya dari `sites/maju-bersama/style.css`** (`rawDur=23`) yang tidak disentuh sesi ini — pre-existing, dibiarkan.
- **Hanya teks yang berubah:** md5 `<style>` dan `<script>` **identik dengan baseline** di kelima file (`9eb3961b…`, `23d573dd…`, `86f29736…`, `622aa2a7…`, `1755f21d…` untuk CSS; `e433f94d…` untuk JS). Multiset tag, class attribute, dan `id=` juga identik — satu-satunya selisih teks adalah kalimat/label yang memang ditargetkan.
- **Harga:** multiset `Rp …` identik per file (properti 4, hotel 4, hukum 4 (`Rp 5jt/3jt/4jt/8jt`), edu 4, yayasan 0 token harga, toko 4).
- **Emoji di teks pengganti:** 0 (kelima template sudah 0 sebelum & sesudah).
- **Deploy:** `vercel --prod --yes` dua kali (template dulu, lalu toko). `prod_md5.py` → **20/20 match, 0 mismatch**.

### md5 production setelah copy fix

| File | md5 |
|---|---|
| `sites/properti-premium/index.html` | `c8f2aaec513117bfdf608945096c130a` |
| `sites/grand-hotel/index.html` | `cb90569ffec2f9d45813904ccbbc0fa6` |
| `sites/hukum-pratama/index.html` | `bc83135fcb7be21d3335d0fbefb750f0` |
| `sites/edu-academy/index.html` | `0cf8cee3e68ad3ac239cf184a854ecff` |
| `sites/yayasan-harapan/index.html` | `2f8be4ac50ff848ff53133c918c4d0fe` |
| `04-toko-online.html` | `688a40dd9e4484628b25cf5656f50ecc` |
| `sites/04-toko-online.html` | `f929ca75f519a7b4e32228ebb571d25a` |

Backup: `_backup-2026-11-28-copyfix/` (5 `__index.pre.html` + 2 `04-toko-online__*.pre.html` + `_baseline.json` + `_diff.json`).
Skrip: `gen/copyfix_apply.py` (ganti teks, assert tiap pola muncul tepat 1×), `gen/copyfix_verify.py` (7 lapis cek: css/js/harga/tag/class/id/diff-teks), `gen/toko_copyfix.py`.

### Pelajaran yang bisa dipakai ulang

- **Ganti teks di file ber-CRLF wajib pakai `newline=''`.** `open(..., 'w')` tanpa itu menulis ulang seluruh file jadi LF dan membuat hash `<style>` berubah walau isinya sama — verifikasi "hanya teks yang berubah" akan gagal palsu.
- **Multiset tag ikut jadi bukti struktur.** Mengganti opsi dropdown jadi 4 pilihan (bukan 5) menurunkan jumlah `<option>` dan ketahuan sebagai perubahan struktur. Solusinya menambah satu opsi netral ("Belum yakin"), bukan mengabaikan gate.
- **`gates_demos.py` menghitung satu file yang tidak ada di daftar halaman yang diedit.** Kalau ringkasan bilang "23 hard failure" sementara tabel semua nol, breakdown per-page harus dicetak — sumbernya `sites/maju-bersama/style.css`, bukan halaman yang baru diubah.
- **`prod_md5.py` perlu daftar FILES yang disesuaikan.** Untuk demo folder, URL production pakai trailing slash (`/sites/grand-hotel/`); untuk demo flat, **tanpa** `.html` (`/04-toko-online`).
- **`04-toko-online.html` ada dua salinan live** (`/04-toko-online` dan `/sites/04-toko-online`), md5-nya beda karena blok SEO (`canonical`, `hreflang`, `robots`) hanya ada di versi `sites/`. Perbaikan visual harus diterapkan ke **keduanya**, kalau tidak salah satu URL ketinggalan.

---

## Catatan konten yang belum dibereskan
- **`Google Maps Embed Placeholder` masih ada 1× di ketujuh file** (`04-toko-online.html`, `sites/04-toko-online.html`, dan kelima template `sites/`: properti-premium, grand-hotel, hukum-pratama, edu-academy, yayasan-harapan). Diverifikasi 28 Nov 2026 dengan `grep -c`. Butir ini sempat **salah dihapus** dari daftar ini di sesi copy fix (karena keburu menyimpulkan "copy 04-toko sudah bersih"); copy produk/form memang sudah dibereskan di `a26cafb`, tapi placeholder peta tidak. Butuh embed asli atau keputusan untuk membuangnya — jangan dikarang.
- **Semua 13 demo di index hidup (diverifikasi 28 Nov 2026).** Catatan sebelumnya di sesi ini sempat menyebut 7 kartu 404 karena di disk file-nya `sites/01-restoran.html` sedangkan href-nya `sites/01-restoran`. Itu **salah**: `vercel.json` berisi `{"cleanUrls": true}`, jadi `/sites/01-restoran` dipetakan ke `.html` oleh Vercel. Cek langsung: ke-13 URL (`01-restoran` … `hukum-pratama`, dengan dan tanpa `.html`) membalas **200**, dan judul aslinya muncul benar (Sajiku Kitchen, Everafter Studio, PT Maju Bersama, dst). **Tidak ada yang perlu diperbaiki** — jangan mengubah href atau me-rename file.
- **Discord invite: satu URL untuk semua halaman → `https://discord.gg/ZK2NVkfSNn`.** Dua invite lama sudah mati: `discord.gg/h4mrYDdq9` dan `discord.gg/layerairdrop` sama-sama 404/Unknown Invite. Yang baru diverifikasi live via `GET https://discord.com/api/v10/invites/ZK2NVkfSNn?with_counts=true` → guild **LayerAirdrop ID**, 10 member, 4 online, channel `🖐️-welcome`. Sudah dipasang di `community.html` (1), `company.html` (3), `sites/company/index.html` (3), `sites/company.html` (3).
- **`sites/hukum-pratama/index.html` judulnya rusak (sudah diperbaiki).** `<title>`, `og:title`, `og:description`, dan JSON-LD `name` berisi gabungan tiga string: *"Pratama Pratama Pratama & Rekan — Kain Batik Premium Indonesia Rekan — Firma Hukum Jakarta Rekan — Firma Hukum Jakarta"* — nama terduplikasi dan frasa dari demo batik ikut masuk. Diganti jadi **"Pratama & Rekan — Firma Hukum Jakarta"** (nama yang memang dipakai 11× di body), dan deskripsi JSON-LD ditulis ulang jadi kalimat sungguhan. Ini bug generik template demo, bukan dari redesign — **kalau bikin demo baru, cek `<title>` tidak terduplikasi** (bandingkan dengan `maju-bersama`, `grand-hotel`, `edu-academy` yang bersih).
- 5 stub redirect (`all-demos`, `bot-scripts`, `harga`, `portofolio`, `proses`) masih ada di sitemap.
- Belum ada testimonial/trust signal nyata — jangan dikarang. Kalau nanti ada pelanggan yang setuju dikutip, tambahkan di `case-studies.html` bagian bawah.
- `blog.html` menampilkan 10 artikel yang semuanya ada di `blog/`, tapi tanggalnya (15 Jun – 5 Jul 2026) tidak diverifikasi terhadap commit git. Kalau tanggal penting, cek `git log -- blog/`.
