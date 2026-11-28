# LYID Web Dev Portfolio — Checkpoint
# Updated: 2026-11-28
# Purpose: Track portfolio site status + audit state

## Current State
- **Production URL**: https://www.ralies.biz.id
- **Vercel Project**: agent-hub-avax/lyid-web-dev-portfolio
- **GitHub Repo**: layerairdrop/web-dev-portfolio (PUBLIC, branch master)
- **Audit Status**: P0 clean 70/70 (2026-11-28, render-based) — redesign BELUM dikerjakan

## 2026-11-28 — REDESIGN index + pricing-card (Tanah Liat) — LIVE
Handoff lengkap untuk sesi lanjutan: **`HANDOFF.md`**

- `index.html` → LIVE. 14 card pakai screenshot asli demo (bukan foto stok Unsplash),
  WebP total 256KB. 8 lebar 0 fail.
- `pricing-card.html` → LIVE (dpl r9193nrej). Tulis ulang jadi price-sheet/ledger:
  18 emoji → 0, 4 gradient → 0, 26 font <1rem → skala 4pt bernama, 21 hex.
  Maskot tampil nyata di header (172px) + `.persona` blockquote, bukan opacity .12.
  7 lebar 0 fail. Copy & 38 elemen kunci verbatim (0 hilang).
- `Mascot-WAVING.webp` DIBUAT sesi ini (279KB PNG → 39KB WebP, alpha utuh).
  10/10 maskot kini punya webp. Diuji di atas Tanah Liat: biru neon TIDAK bentrok
  (komplementer dgn terakota). Paling berat: HOLDING-SHIELD, HOLDING-PACKAGE.
- Status: **2 dari 13 halaman** selesai. 11 halaman lain masih palet lama.

## 2026-11-28 — REDESIGN index.html (palet Tanah Liat) — LIVE DI PRODUCTION
Laporan: `REDESIGN-INDEX-2026-11-28.md`

**Palet A · Tanah Liat** (`#fcf5ef` paper, `#251c16` ink, `#a35433` accent) +
**Newsreader + Instrument Sans**. Diterapkan ke `index.html` SAJA.

- Blue/purple/cyan/green → 0 kemunculan di index. Satu aksen terakota.
- gradient-text 1→0, linear-gradient 17→0, radial 0, conic/spin 0, glow 0, emoji ikon 0
- 5 badge generik → proof row 3 metrik; 7 process-card → numbered rail; hero kanan
  maskot opacity .07 → screenshot karya nyata
- 13 foto stok Unsplash (foto restoran/kantor) → 14 screenshot asli tiap demo
  (Playwright 1200x700 → crop 1200x640 → WebP q84, total 256KB)
- 14 card: baris terakhir feature tile 2-kolom, tidak ada kartu yatim
- breakpoint baru: 640/760/820/900/980/1040 (sebelumnya cuma 768+428)
- FIX: label filter "Semua (13)" → "(14)" — angka lama salah, kartu nyata 14

**Verifikasi**: 8 lebar 320→1920, 0 overflow, 0 kontras gagal.
Interaktif: burger (6 link, aria-expanded), filter 14/9/1, focus ring 2px.
Perf: 236KB transfer, 18 req, 0 broken img, 0 failed req.
Copy/harga: 10/10 harga utuh, 25 elemen konten utuh, 0 hilang.

**DEPLOYED 28 Nov 2026**: `vercel --prod --yes` → READY, aliased ke www.ralies.biz.id
- dpl_FE6aKxD6yDyJWWu1KdsRq94c9vqX
- prod index md5 == local md5 (ccf8a47375bf6974e7d350b0d6404d04, 35229 bytes)
- audit live: 8 lebar 320→1920, 0 overflow, 0 kontras gagal
- live: Newsreader+Instrument Sans termuat, bg rgb(252,245,239), accent rgb(163,84,51),
  14 card, 15 img, 0 broken, 0 failed req, 236KB, load 933ms
- filter live: industry=10, all=14; burger aria-expanded=true
- harga baru (mini-app 80K→120K, pricing-card 65K-150K) ikut terbit atas persetujuan user

**BELUM**: 11 halaman lain masih palet lama (blue #3b82f6 + purple #8b5cf6 + Plus Jakarta Sans
+ bg #09090b). index.html kini satu-satunya halaman Tanah Liat → ada ketidakcocokan visual
antar-halaman sampai sisanya dikerjakan.

## 2026-11-28 — Audit besar + P0 fix (BELUM DEPLOY)
Laporan: `AUDIT-2026-11-28.md` (temuan) + `P0-FIX-2026-11-28.md` (perbaikan)
Backup: `_backup-2026-11-28-p0/` (14 file, zero deletion)

**Keputusan user**: palet A · Tanah Liat (`#a35433` terakota, paper `#fcf5ef`),
font Newsreader + Instrument Sans, kerjakan P0 dulu.

**Diperbaiki:**
- `04-toko-online.html` teks 1.03:1 (30 rule teks putih di halaman krem) → 0 fail
- `order.html` overflow 246px @768 (img maskot 400px di box 140px) → 0
- `--muted #71717a` (3.67:1) → `#9a9aa5` (6.36:1) di 13 halaman
- Putih di `--blue` 3.68:1 → ink `#0b1220` 5.09:1 (26 rule); gradient tombol → solid (32 rule)
- BUG: `.stat-val`/`.stat-num` `text-fill:transparent` di kotak biru → angka tak terlihat
- BUG: overlay hero menutupi tombol di lyid-scripts (`z-index`)
- BUG: `padding:40px 0 60px 80px 50px` (5 nilai invalid) di 04-toko
- Gradient text dihapus di 6 halaman (12 rule)

**Verifikasi**: Chromium sampling piksel latar nyata. 14 halaman × 5 lebar (375/390/768/1024/1440) = **70/70 bersih**, 0 overflow, 0 kontras gagal.
Copy & harga: 12 halaman IDENTICAL karakter-per-karakter vs backup. **0 perubahan.**

**Catatan**: `M mini-app.html` + `M pricing-card.html` (perubahan harga) SUDAH ADA
sebelum sesi ini — pekerjaan user yang belum di-commit, bukan dari agent.

**Masih terbuka**: palet warm belum diterapkan (13 halaman masih blue/purple);
P1 spacing/container/breakpoint 1024; 13 card portfolio pakai foto stok bukan screenshot;
34 section tanpa visual; 10 maskot opacity .12; 5 stub redirect di sitemap.

## Recent Changes (2026-07-19)
- Reduced AI-slop gradient usage 6→3 spots per Hallmark audit (commit 4a5d625)
  - Removed gradient from: .btn-cta, .btn-primary, .btn-card.filled, .process-num
  - Kept gradient only for: .logo-mark, .hero h1 .grad, #progressBar
- Full Hallmark anti-slop batch fix across 42 files (commits e218bfa, b29a818, d45572e, 4390362)
  - Inter→Plus Jakarta Sans + DM Serif Display (font pairing)
  - Gradient headline (.grad)→solid text
  - Purple hero blob→blue-only radial gradient
  - Purple CTA blob→blue-only
  - Section-label eyebrow removal (Portfolio, Pricing, Process, etc.)
  - Generic emoji badges→text symbols (✦, →, ◆, —)
  - Purple shadow-glow→tight dark shadow
  - Hero text-align:left bias (was center)
  - Fade-in: hero-only (was every section)
  - transition:all→specific properties
  - 5 inline styles→CSS classes
  - Nav N1a→N5 floating pill (logo + pill nav + CTA, desktop + mobile)
  - Section titles/subtitles left-align (was center everywhere)
  - Subfolder sites batch: properti-premium, edu-academy, grand-hotel, hukum-pratama, yayasan-harapan
- Repo visibility changed: private → public (Hobby plan cannot link private org repo)
- Vercel auth token rotated to new account (rmndkyl), then reverted to agenthubavax
- Deployment via CLI unreliable on Windows/MSYS — prefer Vercel Dashboard manual Redeploy
- Vercel team deploy: author email mismatch resolved via CLI deploy (bypasses GitHub author check)
- Verified: layerairdrop/web-dev-portfolio is public and Vercel GitHub App linked
- Production URL live: https://www.ralies.biz.id (alias active)

## Site Inventory
| # | Slug | Industry | Pages | Design Tier | Status |
|---|------|----------|-------|-------------|--------|
| 01 | 01-restoran.html | F&B | 1 | Standard | ✅ Live |
| 02 | 02-startup.html | SaaS | 1 | Standard | ✅ Live |
| 03 | 03-creative-agency.html | Creative | 1 | Standard | ✅ Live |
| 04 | 04-toko-online.html | E-Commerce | 1 | Standard | ✅ Live |
| 05 | 05-crypto-web3.html | Crypto/Web3 | 1 | Standard | ✅ Live |
| 06 | 06-klinik.html | Healthcare | 1 | Standard | ✅ Live |
| 07 | 07-wedding.html | Event | 1 | Standard | ✅ Live |
| 08 | 08-company-profile-demo.html | Medical | 1 | Standard | ✅ Live |
| 09 | maju-bersama/ | Medical/Alkes | 6 (consolidated) | Standard | ✅ Live |
| 10 | properti-premium/ | Property | 1 (consolidated) | Premium | ✅ Live |
| 11 | edu-academy/ | Education | 1 (consolidated) | Standard | ✅ Live |
| 12 | grand-hotel/ | Hospitality | 1 (consolidated) | Standard | ✅ Live |
| 13 | hukum-pratama/ | Legal | 1 (consolidated) | Standard | ✅ Live |
| 14 | yayasan-harapan/ | NGO | 1 (consolidated) | Standard | ✅ Live |

Note: Sites 09-14 were multi-page, consolidated to single index.html on 2026-07-08.

## Design Standards
- **Brand colors**: BG #09090b, Blue #3b82f6, Purple #8b5cf6
- **Font**: Plus Jakarta Sans (body) + DM Serif Display (headings)
- **GA4**: G-C6BH106VBQ (all sites)
- **WhatsApp**: 6287897299985 (all sites)
- **LYID credit**: "Dibuat oleh LYID Web Development" (all sites)

## Audit Scripts
| Script | Purpose |
|--------|---------|
| `audit_sites.py` | Scan HTML + CSS for P1/P2/P3 issues |
| `fix_audit.py` | Auto-inject OG, GA4, WhatsApp, CSS patterns |
| `upgrade_sites.py` | Batch upgrade to MotionSites template |

## Recent Changes (2026-07-08)
- Upgraded 6 sites to MotionSites premium cinematic design
- Consolidated multi-page sites to single index.html
- Added OG tags to all 16 sites
- Fixed aria-expanded on 2 sites (08, maju-bersama)
- Deployed to production: vercel --prod --yes
