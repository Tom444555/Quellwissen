"""Abgleich-Punkte: Themen-Kürzel durch den Themennamen ersetzen (Anzeige in der Bilanz: Zwischenüberschrift und Marke je Punkt).
Manche Generatoren schreiben in `th` der Punkte das Kürzel des Themas (z. B. „zins“) statt des Namens – die Bilanz zeigt `th` so an, wie es dasteht.
Dieses Skript ersetzt je Folge die Kürzel durch die Namen aus dem Gesprächsband (`gespraech.themen`). Wiederholbar; ändert sonst nichts.
Aufruf aus dem Repo-Hauptordner:  python3 werkzeug/vorlagen/punkte_themen.py [--nur-zeigen]"""
import json, os, re, sys
Q = os.environ.get('QW_Q', 'quelle/gruenwissen.html'); h = open(Q).read()
m = re.search(r'(<script type="application/json" id="daten">)(.*?)(</script>)', h, re.S); d = json.loads(m.group(2)); n = 0; wo = []
def alle(bl):
    for b in bl:
        yield b
        for k in ('bloecke', 'dazu'):
            if isinstance(b.get(k), list): yield from alle(b[k])
        for t in b.get('tafeln', []) or []:
            if isinstance(t.get('b'), dict): yield from alle([t['b']])
for a in d['autoren']:
    R = {r['id']: r for r in a.get('reiter', [])}
    for r in a.get('reiter', []):
        for fo in [b for b in r['bloecke'] if b.get('typ') == 'folge']:
            K = fo.get('k'); ab = R.get(K + 'ab')
            if not ab: continue
            N = {}
            for b in alle(ab['bloecke']):
                if b.get('typ') == 'gespraech': N = {t['k']: t['n'] for t in b.get('themen', [])}
            if not N: continue
            for rid in (K, K + 'abgleich'):
                for b in alle(R.get(rid, {}).get('bloecke', [])):
                    if b.get('typ') != 'bilanz': continue
                    P = b.get('punkte', [])
                    if P and all(p.get('th') in N for p in P):
                        for p in P: p['th'] = N[p['th']]; n += 1
                        wo.append(a['id'] + ' ' + rid)
print('ersetzt:', n, 'Punkte in', len(wo), 'Bausteinen', wo)
if '--nur-zeigen' not in sys.argv and n:
    h = h[:m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + h[m.end(2):]; open(Q, 'w').write(h)
