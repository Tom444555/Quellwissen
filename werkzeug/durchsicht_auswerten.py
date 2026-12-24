"""Wertet /tmp/qw_<thema><breite>.json aus (siehe durchsicht.js). Bekannte Fehlalarme: a.zs (Kontrast 1), „null“ im Fließtext, Verweis #r-sammlung."""
import json, re, sys
b, t = (sys.argv[1:] + ['390', 'light'][len(sys.argv) - 1:])[:2]
d = json.load(open('/tmp/qw_%s%s.json' % (t, b))); P = [(s['r'], o) for s in d['seiten'] for o in s['out']]
print('JS-Fehler', d['err'][:8]); print('Reiter', len(P))
print('seitlich zu breit', [(r, o['n'], o['sw'], o['leck'][:1]) for r, o in P if o['sw'] > int(b) + 1])
print('leer', [(r, o['n']) for r, o in P if o['leer']])
print('Textreste', [(r, o['n'], x) for r, o in P for x in o['txt'] if not re.search(r'\bnull\b', x)])
K = {}
for r, o in P:
    for k in o['kon']: K.setdefault(k[0], []).append((k[1], r, k[3]))
print('Kontrast', [(k, len(v), min(v)) for k, v in K.items() if k != 'A.zs'])
print('Zeichnungen', [(r, o['n'], s['id'], s['aus'][:3], s['ub'][:3]) for r, o in P for s in o['svg'] if s['aus'] or s['ub']])
