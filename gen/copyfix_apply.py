# -*- coding: utf-8 -*-
"""Ganti copy warisan restoran -> copy sesuai bidang. Hanya teks."""
import io, re, sys, os

FILES = {
    'properti-premium': 'sites/properti-premium/index.html',
    'grand-hotel':      'sites/grand-hotel/index.html',
    'hukum-pratama':    'sites/hukum-pratama/index.html',
    'edu-academy':      'sites/edu-academy/index.html',
    'yayasan-harapan':  'sites/yayasan-harapan/index.html',
}

SEGAR = 'Kami menggunakan bahan-bahan segar dari pasar lokal setiap hari.'

PLAN = {
 'properti-premium': [
   (SEGAR,
    'Setiap unit kami survei sendiri sebelum masuk daftar, supaya spesifikasi dan legalitasnya sesuai iklan.'),
 ],
 'grand-hotel': [
   (SEGAR,
    'Kami meninjau setiap kamar secara berkala, dari kebersihan linen sampai detail kamar mandi.'),
   ('<a href="#jadwal" class="btn btn--line">Reservasi Meja</a>',
    '<a href="#jadwal" class="btn btn--line">Pesan Kamar</a>'),
   ('<h2>Reservasi Online</h2><p>Booking meja untuk makan di tempat. Konfirmasi via WhatsApp.</p>',
    '<h2>Reservasi Kamar</h2><p>Pilih tanggal menginap dan jam kedatangan. Konfirmasi via WhatsApp.</p>'),
   ('<label for="sched-time">Jam Kedatangan</label>',
    '<label for="sched-time">Jam Check-in</label>'),
   ('<option>Jam Kedatangan</option>',
    '<option>Jam Check-in</option>'),
   ('<label for="sched-size">Jumlah Orang</label>',
    '<label for="sched-size">Jumlah Tamu</label>'),
   ('<select class="inp" id="sched-size"><option>Jumlah Orang</option><option>1-2 orang</option><option>3-4 orang</option><option>5-6 orang</option><option>7-10 orang</option><option>10+ orang (private room)</option></select>',
    '<select class="inp" id="sched-size"><option>Jumlah Tamu</option><option>1 tamu</option><option>2 tamu</option><option>3-4 tamu</option><option>5-6 tamu</option><option>Rombongan 7+ tamu</option></select>'),
 ],
 'hukum-pratama': [
   (SEGAR,
    'Setiap perkara ditangani langsung oleh advokat di bidangnya, bukan dilimpahkan ke pihak lain.'),
   ('<a href="#jadwal" class="btn btn--line">Reservasi Meja</a>',
    '<a href="#jadwal" class="btn btn--line">Jadwalkan Konsultasi</a>'),
   ('<h2>Reservasi Online</h2><p>Booking meja untuk makan di tempat. Konfirmasi via WhatsApp.</p>',
    '<h2>Jadwalkan Konsultasi</h2><p>Pilih tanggal dan jam untuk konsultasi awal dengan advokat kami. Konfirmasi via WhatsApp.</p>'),
   ('<label for="sched-time">Jam Kedatangan</label>',
    '<label for="sched-time">Jam Konsultasi</label>'),
   ('<option>Jam Kedatangan</option>',
    '<option>Jam Konsultasi</option>'),
   ('<label for="sched-size">Jumlah Orang</label>',
    '<label for="sched-size">Bidang Hukum</label>'),
   ('<select class="inp" id="sched-size"><option>Jumlah Orang</option><option>1-2 orang</option><option>3-4 orang</option><option>5-6 orang</option><option>7-10 orang</option><option>10+ orang (private room)</option></select>',
    '<select class="inp" id="sched-size"><option>Bidang Hukum</option><option>Hukum Korporasi</option><option>Hukum Perdata</option><option>Hukum Intelektual</option><option>Hukum Pidana</option></select>'),
 ],
 'edu-academy': [
   (SEGAR,
    'Materi kursus kami perbarui mengikuti praktik industri, dan tiap kelas punya mentor yang membimbing langsung.'),
   ('<a href="#jadwal" class="btn btn--line">Reservasi Meja</a>',
    '<a href="#jadwal" class="btn btn--line">Konsultasi Kursus</a>'),
   ('<h2>Reservasi Online</h2><p>Booking meja untuk makan di tempat. Konfirmasi via WhatsApp.</p>',
    '<h2>Konsultasi Kursus</h2><p>Pilih tanggal dan jam untuk konsultasi kursus dengan mentor. Konfirmasi via WhatsApp.</p>'),
   ('<label for="sched-time">Jam Kedatangan</label>',
    '<label for="sched-time">Jam Konsultasi</label>'),
   ('<option>Jam Kedatangan</option>',
    '<option>Jam Konsultasi</option>'),
   ('<label for="sched-size">Jumlah Orang</label>',
    '<label for="sched-size">Jumlah Peserta</label>'),
   ('<select class="inp" id="sched-size"><option>Jumlah Orang</option><option>1-2 orang</option><option>3-4 orang</option><option>5-6 orang</option><option>7-10 orang</option><option>10+ orang (private room)</option></select>',
    '<select class="inp" id="sched-size"><option>Jumlah Peserta</option><option>1 peserta</option><option>2 peserta</option><option>3-4 peserta</option><option>5-6 peserta</option><option>Rombongan 7+ peserta</option></select>'),
 ],
 'yayasan-harapan': [
   (SEGAR,
    'Setiap program kami jalankan bersama warga setempat, dari perencanaan sampai pendampingan.'),
   ('<a href="#jadwal" class="btn btn--line">Reservasi Meja</a>',
    '<a href="#jadwal" class="btn btn--line">Jadi Relawan</a>'),
   ('<h2>Reservasi Online</h2><p>Booking meja untuk makan di tempat. Konfirmasi via WhatsApp.</p>',
    '<h2>Daftar Relawan</h2><p>Pilih tanggal dan jam kegiatan yang bisa Anda bantu. Konfirmasi via WhatsApp.</p>'),
   ('<label for="sched-time">Jam Kedatangan</label>',
    '<label for="sched-time">Jam Kegiatan</label>'),
   ('<option>Jam Kedatangan</option>',
    '<option>Jam Kegiatan</option>'),
   ('<label for="sched-size">Jumlah Orang</label>',
    '<label for="sched-size">Jumlah Relawan</label>'),
   ('<select class="inp" id="sched-size"><option>Jumlah Orang</option><option>1-2 orang</option><option>3-4 orang</option><option>5-6 orang</option><option>7-10 orang</option><option>10+ orang (private room)</option></select>',
    '<select class="inp" id="sched-size"><option>Jumlah Relawan</option><option>1 relawan</option><option>2 relawan</option><option>3-4 relawan</option><option>5-6 relawan</option><option>Rombongan 7+ relawan</option></select>'),
 ],
}

ok = True
for key, path in FILES.items():
    with io.open(path, encoding='utf-8', newline='') as f:
        src = f.read()
    out = src
    for old, new in PLAN[key]:
        n = out.count(old)
        if n != 1:
            print('FAIL %s: pola muncul %dx -> %r' % (key, n, old[:70]))
            ok = False
            continue
        out = out.replace(old, new)
    if out == src:
        print('FAIL %s: tidak ada perubahan' % key); ok = False; continue
    with io.open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(out)
    print('OK  %-18s %d -> %d byte' % (key, len(src), len(out)))

if not ok:
    sys.exit(1)
print('SEMUA FILE DIUPDATE')
