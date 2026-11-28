# -*- coding: utf-8 -*-
"""Rapikan 04-toko-online: emoji ikon -> label teks, gradient -> solid, transition:all -> eksplisit.
Dua salinan (root + sites/) karena keduanya live di URL berbeda."""
import io, sys

FILES = ['04-toko-online.html', 'sites/04-toko-online.html']

EDITS = [
    # 1. gradient hero -> plat solid (warna tengah gradient, bukan warna baru)
    ('background:linear-gradient(165deg,#31241b 0%,#2b1f18 55%,#241a14 100%)',
     'background:#2b1f18'),
    # 2. overlay radial-gradient dicabut
    ('.hero::before{content:"";position:absolute;inset:0;background:radial-gradient(circle at 25% 40%,rgba(201,156,84,.16),transparent 58%);pointer-events:none}\n',
     ''),
    # 3. transition:all -> properti yang benar-benar berubah
    ('transition:all .25s;backdrop-filter:blur(8px)',
     'transition:background-color .25s,border-color .25s;backdrop-filter:blur(8px)'),
    # 4. emoji sebagai ikon -> label teks, class .icon tetap dipakai
    ('.contact-item .icon{font-size:1.2rem}',
     '.contact-item .icon{min-width:66px;padding-top:3px;color:var(--muted);font-size:.72rem;font-weight:600;letter-spacing:.08em;text-transform:uppercase}'),
    ('<span class="icon">\U0001F4CD</span> Jl. Batik Mayor Ruslan',
     '<span class="icon">Alamat</span> Jl. Batik Mayor Ruslan'),
    ('<span class="icon">\U0001F4DE</span> +62 878 9729 9985',
     '<span class="icon">Telepon</span> +62 878 9729 9985'),
    ('<span class="icon">\U0001F4E7</span> info@batiknusantara.id',
     '<span class="icon">Email</span> info@batiknusantara.id'),
    ('<span class="icon">\U0001F550</span> Senin - Sabtu',
     '<span class="icon">Jam</span> Senin - Sabtu'),
]

ok = True
for path in FILES:
    with io.open(path, encoding='utf-8', newline='') as f:
        src = f.read()
    out = src
    for old, new in EDITS:
        n = out.count(old)
        if n != 1:
            print('FAIL %s: pola %dx -> %r' % (path, n, old[:60]))
            ok = False
            continue
        out = out.replace(old, new)
    with io.open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(out)
    print('OK  %-26s %d -> %d byte' % (path, len(src), len(out)))

sys.exit(0 if ok else 1)
