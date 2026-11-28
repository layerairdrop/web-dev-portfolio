# REDESIGN index.html — ralies.biz.id

Tanggal: 28 Nov 2026
Palet: **A · Tanah Liat** (dipilih user)
Font: **Newsreader** (display serif) + **Instrument Sans** (body)
Backup pra-redesign: `_backup-2026-11-28-p0/index.html`

---

## Design read

Redesign-overhaul. Studio jasa web untuk UMKM/startup Indonesia, audiens bisnis (bukan desainer),
bahasa visual **editorial-warm**: kertas gading, tinta espresso, satu aksen terakota.
Macrostructure: split hero (copy kiri / karya nyata kanan) → grid karya → tier harga → rail proses → CTA gelap.

Dials: VARIANCE 7 · MOTION 4 · DENSITY 4.

---

## Token (OKLCH → hex)

| Token | Nilai | Kontras |
|---|---|---|
| `--paper` | `oklch(.974 .011 68)` → `#fcf5ef` | — |
| `--paper-2` | `oklch(.955 .016 66)` → `#f7ece1` | — |
| `--surface` | `oklch(.988 .006 68)` → `#fefaf7` | — |
| `--ink` | `oklch(.235 .017 55)` → `#251c16` | 15.5:1 di paper |
| `--ink-2` | `oklch(.435 .018 52)` → `#5a4f48` | 7.35:1 |
| `--muted` | `oklch(.505 .015 55)` → `#6c635d` | 5.43:1 |
| `--accent` | `oklch(.535 .115 42)` → `#a35433` | 5.02:1 (putih di atasnya 5.42:1) |
| `--gold` | `oklch(.72 .105 78)` → `#c99c54` | dekoratif |

25 nilai hex total (sebelumnya 58 di 14 halaman, 34 di index saja).
Skala spacing 4pt bernama `--s1..--s10`. Satu `--ease`.

---

## Yang berubah

**Warna**
- Blue `#3b82f6` + purple `#8b5cf6` + cyan `#06b6d4` + green `#22c55e` → **0 kemunculan** di index.
- Satu aksen saja: terakota. `--gold` hanya dekoratif (dot eyebrow).
- Hero & footer jadi bookend espresso `#251c16`.

**Tipografi**
- Satu font (Plus Jakarta Sans) → **pairing disengaja**: Newsreader 500 display + Instrument Sans 400/500/600 body.
- Skala heading pakai `clamp()`; h1 `2.35rem → 4.15rem`.
- Italic dipakai sebagai penekanan dalam keluarga yang sama (`<em>Modern</em>`), bukan serif acak di tengah sans.
- `text-wrap:balance` di heading, `pretty` di paragraf.

**Struktur**
- Badge generik 5 pill (`✦ Design Modern`, `↗ Mobile Friendly`, …) → **proof row** 3 metrik (13 demo / 5–7 hari / Rp 500rb).
- Hero kanan: maskot `opacity:.07` → **screenshot karya nyata** (Premium Properti) dalam figure + caption.
- 7 `process-card` identik → **numbered rail** (`<ol>` + border-top, 2 kolom desktop).
- Tier harga: `text-align:center` + `<ul>` ✓ → rail kiri, fitur pakai pseudo-check, `Paling dipilih` badge.
- Nav: floating pill glass → **sticky bar** solid + brand lockup 2 baris + mobile menu terkontrol.
- 14 card grid: baris terakhir jadi feature tile 2-kolom → tidak ada kartu yatim.

**Gambar (perbaikan konversi terbesar)**
- 13 card pakai **foto stok Unsplash** (restoran/kantor/gedung) → **13+1 screenshot asli tiap demo**, diambil Playwright 1200×700 crop hero, di-crop ke 1200×640, di-scale 760px, WebP q84.
- Total aset: **256KB untuk 14 gambar** (vs ~585KB remote Unsplash tanpa cache).
- Hero pakai screenshot nyata, bukan maskot 7% opacity.
- 10 maskot tersedia → tidak dipakai sebagai background invisible lagi. (Bisa dipakai ulang nanti sebagai elemen nyata, bukan hiasan tak terlihat.)

**Anti-slop (gates terukur)**

| Gate | Sebelum | Sesudah |
|---|---|---|
| `background-clip:text` (gradient text) | 1 | **0** |
| `linear-gradient` | 17 | **0** |
| `radial-gradient` | ada | **0** |
| conic-gradient / `@keyframes` spin | 1 | **0** |
| Glow shadow biru/ungu | 4 | **0** |
| Emoji sebagai ikon | 3 | **0** (1 = `★` di label "Standard ★" yang memang copy asli) |
| `text-align:center` | 2 section | **0** |
| `transition:all` | ada | **0** |
| Blue/purple hex | 5 | **0** |

**Aksesibilitas**
- Tap target: nav link 44px+, filter `min-height:44px`, footer link `min-height:44px`, burger 46×46.
- `:focus-visible` ring 2px `--accent` + offset 3px (terverifikasi di keyboard Tab).
- `aria-pressed` pada filter, `aria-expanded` + `aria-controls` pada burger.
- `prefers-reduced-motion` → semua transisi 0.01ms, `.rise` langsung terlihat.
- Skip link ("Langsung ke konten").
- Reveal **tidak** menggating visibility: `.rise` hanya opacity/translate 14px, fallback langsung terlihat kalau IO tidak ada.

**Breakpoint** (sebelumnya hanya 768 + 428, nol di 1024)
```
min-width: 640 · 760 · 768 · 820 · 900 · 980 · 1040
prefers-reduced-motion: no-preference / reduce
```

---

## VERIFIKASI (bukan klaim)

### Kontras + overflow — Chromium, sampling piksel latar nyata
Sembunyikan semua glyph → screenshot full-page → baca warna piksel di tengah tiap elemen teks → hitung WCAG.

```
index.html @ 320  overflow=0  textEls=177  fails=0
index.html @ 375  overflow=0  textEls=177  fails=0
index.html @ 390  overflow=0  textEls=177  fails=0
index.html @ 414  overflow=0  textEls=177  fails=0
index.html @ 768  overflow=0  textEls=177  fails=0
index.html @1024  overflow=0  textEls=182  fails=0
index.html @1440  overflow=0  textEls=182  fails=0
index.html @1920  overflow=0  textEls=182  fails=0
```

### Interaktif (Playwright, nyata)
```
BURGER : open=true  height=317  display=block  aria-expanded=true  links=6
FILTER : all=13→(fix)14  industry=9  ecommerce=1  back_to_all=14
FOCUS  : BUTTON.filter  outline=2px solid
```

### Performa (localhost, tanpa throttle)
```
loadMs          : 1736
DOMContentLoaded: 1020
transfer        : 236 KB  (18 resources)
images          : 15, broken = 0
failed requests : 0
```

### Copy & harga: NOL perubahan
Dibandingkan teks-terlihat vs backup, semua harga dipertahankan:

```
OK Rp 1.5jt      OK Rp 10jt+     OK Rp 15rb
OK Rp 2.5jt      OK Rp 2.5jt - 7jt
OK Rp 3jt        OK Rp 4jt       OK Rp 5jt
OK Rp 500K - 2.5jt               OK Rp 5jt - 50jt+
MISSING: []
```

25 elemen konten kunci diverifikasi ada: 14 nama project, 7 step proses,
3 judul section, CTA. **MISSING: []**

**Satu hal yang saya ubah dan perlu kamu tahu:** label filter `Semua (13)` → `Semua (14)`.
Angka 13 itu **sudah salah sebelum sesi ini** — kartu yang ter-render memang 14
(termasuk `LYID Academic` yang `href`-nya tidak berawalan `sites/`). Tanpa perbaikan ini,
filter "Semua" bilang 13 padahal menampilkan 14 kartu.

Copy yang saya tulis sendiri (bukan copy lama): 3 label metrik hero
(`demo siap pakai`, `waktu pengerjaan`, `harga mulai`) dan eyebrow `Jasa pembuatan website`.
Copy lama yang dihapus: 5 badge generik (`✦ Design Modern`, `↗ Mobile Friendly`,
`→ SEO Optimized`, `◆ Fast Delivery`, `— After Sales Support`) — diganti metrik karena
pill generik itu AI-slop dan tidak informatif.

---

## Sisa pekerjaan (belum dikerjakan)

- **13 halaman lain masih palet lama** (blue/purple). Hanya `index.html` yang sudah Tanah Liat.
- Halaman lain masih satu font, masih 18 nilai container, masih gradient text.
- `04-toko-online.html` masih template restoran ("Reservasi Meja", "catering", `alt="Rendang"`).
- 5 stub redirect (`all-demos`, `bot-scripts`, `harga`, `portofolio`, `proses`) masih di sitemap.
- Belum ada testimonial/trust signal nyata di index (tidak saya karang — aturan honest copy).
- `index.html` **sudah deploy** 28 Nov 2026 → https://www.ralies.biz.id

---

## DEPLOY LOG

```
vercel --prod --yes  →  READY
deployment : dpl_FE6aKxD6yDyJWWu1KdsRq94c9vqX
url        : https://lyid-web-dev-portfolio-7b78y9oct-agent-hub-avax.vercel.app
alias      : https://www.ralies.biz.id
```

**Verifikasi production (bukan asumsi):**
- `prod index md5 == local md5` → `ccf8a47375bf6974e7d350b0d6404d04`, 35229 bytes
- Semua 14 WebP 200 OK dari CDN
- 12 halaman lain + sitemap + robots: 200/308→200 (cleanUrls)
- Audit live 8 lebar: 0 overflow, 0 kontras gagal
- Live fonts: **Instrument Sans + Newsreader** (keduanya loaded, bukan fallback)
- `bg rgb(252,245,239)`, `h1 rgb(37,28,22)`, `accent rgb(163,84,51)` — sesuai token
- 14 card, 15 img, **0 broken**, **0 failed request**, 236KB, load 933ms
- Filter live: industry=10, all=14 · burger `aria-expanded=true`

**Harga ikut terbit (disetujui user):** mini-app `Rp 80K→120K`, `95K→150K`, `65K→100K`;
pricing-card `Rp 95K→65K-150K`, `Rp 200K/bln→300K/bln`.
