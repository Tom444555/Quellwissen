# kompakter Auszug je Folge für das Nachtragen der Marken (Adressen entfernt, Quellen nur als Titel)
import json, re, sys
h = open('quelle/gruenwissen.html').read()
m = re.search(r'(<script type="application/json" id="daten">)(.*?)(</script>)', h, re.S); d = json.loads(m.group(2))
url = re.compile(r'\]\((https?://[^)\s]+)\)')
def kurz(s): return url.sub(']', s)
n = 0
for U in d['autoren']:
    R = {r['id']: r for r in U['reiter']}
    for r in U['reiter']:
        for b in r['bloecke']:
            if b['typ'] != 'folge' or (b['k'] + 'abgleich') not in R: continue
            K = b['k']; ub, ab, abg = R[K]['bloecke'], R[K + 'ab']['bloecke'], R[K + 'abgleich']['bloecke']
            bil = next(x for x in abg if x['typ'] == 'bilanz'); P = bil['punkte']
            if all(p.get('st') for p in P): continue
            o = ['##### %s / %s — %s (%s, %s)' % (U['id'], K, b.get('titel'), b.get('gast'), b.get('dauer'))]
            tf = next(x for x in ub if x['typ'] == 'themenfelder')
            o.append('THEMEN: ' + ' | '.join(f['n'] for f in tf['felder']))
            kz = next(x for x in ub if x['typ'] == 'abschnitt' and x['titel'].startswith('⚡'))
            o.append('IN KÜRZE (%s):' % kz['titel']); o += ['  · ' + kurz(x) for x in kz['liste']]
            for x in ub:
                if x['typ'] == 'klapp' and 'Kernaussagen' in x['titel']:
                    o.append('KERNAUSSAGEN:'); o += ['  %s %s %s %s' % (z[0], kurz(z[1])[:140], z[-2] if len(z) > 3 else '', z[-1][:6]) for z in x['bloecke'][0]['zeilen']]
            o.append('ABSCHNITTE: ' + ' ‖ '.join(x['titel'] for x in ab if x['typ'] == 'abschnitt'))
            o.append('TAFELN (Name → Titel · Bezug):')
            for x in abg:
                if x['typ'] == 'diagramme':
                    for t in x['tafeln']:
                        hw = kurz(t['b'].get('hinweis', '')); bz = re.search(r'Bezug[^.]*\[[^\]]*\][^.]*', hw)
                        o.append('  „%s“ (%s) → %s · %s' % (t['n'], t['b']['typ'], t['b'].get('titel', ''), bz.group(0) if bz else hw[:110]))
            o.append('PUNKTE (%d):' % len(P))
            for i, p in enumerate(P, 1):
                o.append('%d [%s] %s | %s' % (i, p['th'], p.get('f', ''), kurz(p['a'])))
                o.append('    → ' + kurz(p['s']))
            open('/home/claude/scratch/dumps/%s_%s.txt' % (U['id'], K), 'w').write('\n'.join(o) + '\n'); n += 1
print(n, 'Auszüge')
