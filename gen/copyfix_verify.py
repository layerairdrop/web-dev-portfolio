# -*- coding: utf-8 -*-
import re, hashlib, json, html
from collections import Counter

files = {
 'properti-premium': 'sites/properti-premium/index.html',
 'grand-hotel':      'sites/grand-hotel/index.html',
 'hukum-pratama':    'sites/hukum-pratama/index.html',
 'edu-academy':      'sites/edu-academy/index.html',
 'yayasan-harapan':  'sites/yayasan-harapan/index.html',
}
base = '_backup-2026-11-28-copyfix'
baseline = json.load(open(base + '/_baseline.json'))

def strip_code(t):
    t = re.sub(r'<style.*?</style>', '', t, flags=re.S)
    t = re.sub(r'<script.*?</script>', '', t, flags=re.S)
    return t

def txt(t):
    s = re.sub(r'<[^>]+>', '\n', strip_code(t))
    return [" ".join(html.unescape(x).split()) for x in s.split('\n') if x.strip()]

fail = 0
report = {}
for k, p in files.items():
    old = open(base + '/' + k + '__index.pre.html', encoding='utf-8').read()
    new = open(p, encoding='utf-8').read()
    css_o = ''.join(re.findall(r'<style.*?</style>', old, flags=re.S))
    css_n = ''.join(re.findall(r'<style.*?</style>', new, flags=re.S))
    js_o = ''.join(re.findall(r'<script.*?</script>', old, flags=re.S))
    js_n = ''.join(re.findall(r'<script.*?</script>', new, flags=re.S))
    h = lambda s: hashlib.md5(s.encode()).hexdigest()
    css_ok = h(css_o) == h(css_n) == baseline[k]['css']
    js_ok = h(js_o) == h(js_n) == baseline[k]['js']
    rp_o = Counter(re.findall(r'Rp\s?[\d.,]+(?:\s?(?:jt|juta|/malam|/tahun))?', old))
    rp_n = Counter(re.findall(r'Rp\s?[\d.,]+(?:\s?(?:jt|juta|/malam|/tahun))?', new))
    rp_ok = rp_o == rp_n
    tags_o = Counter(re.findall(r'<\s*(\w+)', strip_code(old)))
    tags_n = Counter(re.findall(r'<\s*(\w+)', strip_code(new)))
    struct_ok = tags_o == tags_n
    ids_ok = sorted(re.findall(r'\bid="([^"]+)"', old)) == sorted(re.findall(r'\bid="([^"]+)"', new))
    cls_o = Counter(re.findall(r'class="([^"]*)"', strip_code(old)))
    cls_n = Counter(re.findall(r'class="([^"]*)"', strip_code(new)))
    cls_ok = cls_o == cls_n
    a, b = txt(old), txt(new)
    removed = [x for x in a if x not in b]
    added = [x for x in b if x not in a]
    print('=' * 72)
    print('%s | css=%s js=%s harga=%s tag=%s class=%s id=%s' % (k, css_ok, js_ok, rp_ok, struct_ok, cls_ok, ids_ok))
    print('  harga multiset:', dict(rp_o))
    print('  DIHAPUS (%d):' % len(removed))
    for x in removed:
        print('    -', x)
    print('  DITAMBAH (%d):' % len(added))
    for x in added:
        print('    +', x)
    report[k] = {'removed': removed, 'added': added,
                 'css': css_ok, 'js': js_ok, 'rp': rp_ok, 'tag': struct_ok,
                 'cls': cls_ok, 'id': ids_ok}
    if not (css_ok and js_ok and rp_ok and struct_ok and cls_ok and ids_ok):
        fail += 1

print('\nFAIL COUNT:', fail)
json.dump(report, open(base + '/_diff.json', 'w'), indent=2, ensure_ascii=False)
