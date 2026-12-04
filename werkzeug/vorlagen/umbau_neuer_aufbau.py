"""Stellt Folgen im alten Vier-Reiter-Aufbau auf den neuen Aufbau (Standard seit 03.12.2026) um.
Es wird nur umsortiert und zugeklappt – kein Satz des Inhalts wird geändert oder bewertet:
  Überblick: Kopfkarte kompakt · In Kürze · Themenkarten (aus Gesprächsband + Kernaussagen) · Diagramm-Umschalter · Hinweise ·
             zum Aufklappen: roter Faden, Kernaussagen-Tabelle, Themenbaum und Skizzen, Steckbrief
  Gespräch:  unverändert        Zeitachse: Verzeichnisse zum Aufklappen
  Abgleich:  alle Diagramme in einem Umschalter · Aussagen als Punkte zum Antippen (ohne Stand – den gibt es nur nach neuer Prüfung) ·
             Prüfstand-Tabellen, Fragen, Spannungen, Offenes, Quellen zum Aufklappen
Aufruf aus dem Repo-Hauptordner:  python3 werkzeug/vorlagen/umbau_neuer_aufbau.py [autor-id [kürzel]]   (ohne Angabe: alle Folgen)"""
import json, re, sys
Q = 'quelle/gruenwissen.html'; h = open(Q).read()
m = re.search(r'(<script type="application/json" id="daten">)(.*?)(</script>)', h, re.S); d = json.loads(m.group(2))
NUR_A = sys.argv[1] if len(sys.argv) > 1 else None; NUR_K = sys.argv[2] if len(sys.argv) > 2 else None
ZEIT = re.compile(r'(\d{1,2}):(\d\d)')
mi = lambda t: int(t.split(':')[0]) * 60 + int(t.split(':')[1])
STOP = {'bei', 'in', 'im', 'der', 'die', 'das', 'und', 'von', 'für', 'am', 'zu', 'je', 'nach', 'mit', 'des', 'den', 'dem', 'an', 'auf', 'aus', 'seit', 'laut', 'pro', 'über', 'als', 'vs.', 'gegen'}
RAND = re.compile(r'Werbung|Organisat|Begrüßung|Einstieg|Schluss|Abspann|Vorstellung|Intro|Vorgeplänkel|Verabschiedung', re.I)
klapp = lambda t, u, *b, **kw: dict({"typ": "klapp", "titel": t, "unter": u, "bloecke": list(b)}, **kw)

def kurzname(t, n=24):
    t = re.sub(r'^[^\wÄÖÜäöü„]+', '', t or '').strip()
    t = re.split(r'\s[–(:]|:\s', t)[0].strip()
    w = t.split(); aus = []
    for x in w:
        if len(' '.join(aus + [x])) > n: break
        aus.append(x)
    while len(aus) > 1 and aus[-1].lower().strip(',') in STOP: aus.pop()
    return (' '.join(aus) or t[:n]).rstrip(',;')

def ohne_emoji(t): return re.sub(r'^[^\wÄÖÜäöü„"(]+', '', t).strip()
def emoji(t):
    x = re.match(r'^([^\wÄÖÜäöü„"(\s]+)', t); return x.group(1) if x else '•'

def umbau(U, k):
    ids = {r['id']: r for r in U['reiter']}
    r1, r2, r3, r4 = (ids.get(k + s) for s in ('', 'ab', 'zeit', 'abgleich'))
    if not (r1 and r2 and r3 and r4): return 'übersprungen (kein Vier-Reiter-Aufbau)'
    fo = next(b for b in r1['bloecke'] if b['typ'] == 'folge')
    if fo.get('kompakt'): return 'schon neu'
    # ---- Gesprächsband → Themen ----
    g = next((b for b in r2['bloecke'] if b['typ'] == 'gespraech'), None)
    ab = [b for b in r2['bloecke'] if b['typ'] == 'abschnitt' and ZEIT.search(b.get('titel', ''))]
    teile = g['teile'] if g else []
    ges = sum(max(1, mi(t['bis']) - mi(t['von'])) for t in teile) or 1
    def thema_bei(z):
        for t in teile:
            if mi(t['von']) <= z < mi(t['bis']): return t['th']
        return teile[-1]['th'] if teile and z >= mi(teile[-1]['von']) else None
    tname = {t['k']: t['n'] for t in (g['themen'] if g else [])}
    kern_t = next((b for b in r1['bloecke'] if b['typ'] == 'tabelle' and b['kopf'][0] == '#'), None)
    kern = {}
    for z in (kern_t['zeilen'] if kern_t else []):
        x = ZEIT.search(z[3] if len(z) > 3 else '')
        if x:
            th = thema_bei(int(x.group(1)) * 60 + int(x.group(2)))
            if th: kern.setdefault(th, []).append('%s [%s]' % (z[1].rstrip(), x.group(0)))
    felder = []
    for t in (g['themen'] if g else []):
        P = [x for x in teile if x['th'] == t['k']]
        if not P: continue
        mn = sum(max(1, mi(x['bis']) - mi(x['von'])) for x in P)
        if RAND.search(t['n']) and mn < 0.08 * ges: continue
        zeiten = []
        for x in P:
            if zeiten and zeiten[-1][1] == x['von']: zeiten[-1][1] = x['bis']
            else: zeiten.append([x['von'], x['bis']])
        erster = next((b for b in ab if b.get('th') == t['k']), None)
        f = {"k": t['k'], "n": t['n'], "i": emoji(erster['titel']) if erster else '•', "von": P[0]['von'], "bis": zeiten[0][1], "min": mn, "zeiten": zeiten}
        if kern.get(t['k']): f["kern"] = kern[t['k']][:6]
        else:
            f["kern"] = ['%s [%s]' % (ohne_emoji(re.sub(r'\s*\[[^\]]*\]\s*$', '', b['titel'])), ZEIT.search(b['titel']).group(0)) for b in ab if b.get('th') == t['k']][:6]
            f["kt"] = "Abschnitte"
        felder.append(f)
    # ---- Diagramme aus dem Abgleich ----
    D4 = [b for b in r4['bloecke'] if b['typ'] in ('vergleich', 'balken', 'kurs')]
    taf = lambda L: [{"n": 'Zahlen im Vergleich' if b['typ'] == 'vergleich' else kurzname(b.get('titel', '')), "b": b} for b in L]
    def eindeutig(T):
        seh = {}
        for t in T:
            seh[t['n']] = seh.get(t['n'], 0) + 1
            if seh[t['n']] > 1: t['n'] += ' %d' % seh[t['n']]
        return T
    oben = ([b for b in D4 if b['typ'] == 'vergleich'] + [b for b in D4 if b['typ'] == 'balken'] + [b for b in D4 if b['typ'] == 'kurs'])[:3]
    # ---- Reiter 1 ----
    rows = sum(len(b['zeilen']) for b in r4['bloecke'] if b['typ'] == 'tabelle' and b['kopf'][0].startswith('Aussage'))
    fo['kompakt'] = True
    fo['kacheln'] = [[str(len(felder)), 'Themen'], [str(rows), 'Abgleich-Punkte'], [str(len(D4)), 'Diagramme'], [str(len(ab)), 'Abschnitte']]
    neu, spaeter, rest = [fo], [], []
    kuerze = [b for b in r1['bloecke'] if b['typ'] == 'abschnitt' and b['titel'].startswith('⚡')]
    faden = [b for b in r1['bloecke'] if b['typ'] == 'abschnitt' and 'rote' in b['titel'] and 'Faden' in b['titel']]
    hinw = [b for b in r1['bloecke'] if b['typ'] == 'hinweis']
    ktext = [b for b in r1['bloecke'] if b['typ'] == 'text' and 'Kernaussagen' in b['text'][:30]]
    ktab = [b for b in r1['bloecke'] if b['typ'] == 'tabelle' and b['kopf'][0] == '#']
    steck = [b for b in r1['bloecke'] if b['typ'] == 'tabelle' and 'Steckbrief' in b['kopf'][0]]
    bild = [b for b in r1['bloecke'] if b['typ'] in ('baum', 'illu') or (b['typ'] == 'tabelle' and b['kopf'][0] == 'Piktogramm')]
    bekannt = [fo] + kuerze + faden + hinw + ktext + ktab + steck + bild
    rest = [b for b in r1['bloecke'] if not any(b is x for x in bekannt)]
    neu += kuerze
    if felder:
        neu.append({"typ": "themenfelder", "k": k, "titel": "🧭 Worum es geht – %d Themen" % len(felder),
                    "text": "Der Balken zeigt die Anteile an der Gesprächszeit. Karte antippen: Kernaussagen aus Sicht der Sprecher und Sprung ins Video.",
                    "kerntitel": "Kernaussagen im Gespräch – Sicht der Sprecher", "felder": felder})
    if len(oben) > 1: neu.append({"typ": "diagramme", "titel": "📊 Zahlen auf einen Blick", "text": "Weitere Diagramme und alle Quellen im Reiter „Abgleich“.", "tafeln": eindeutig(taf(oben))})
    elif oben: neu.append(oben[0])
    neu += hinw + rest
    for b in faden: neu.append(klapp(b['titel'], "der Standpunkt in seiner eigenen Logik", liste=b['liste']) if b.get('liste') else klapp(b['titel'], "", b))
    if ktab: neu.append(klapp("🎯 Kernaussagen", "die wichtigsten Thesen mit Begründung und Gewicht", *ktab))
    if bild: neu.append(klapp("🌳 Themenbaum und Skizzen", "Gliederung des Gesprächs" + (", Zeichnungen" if any(b['typ'] == 'illu' for b in bild) else ""), *bild))
    if steck: neu.append(klapp("🧭 Steckbrief", "Kanal, Länge, Datum, Grundlage", *steck))
    r1['bloecke'] = neu
    # ---- Reiter 2 und 3 ----
    P = r1['titel'].rsplit(': ', 1)[0]
    r2['titel'] = P + (': Vortrag' if 'Vortrag' in r2['titel'] else ': Gespräch'); r3['titel'] = P + ': Zeitachse'; r4['titel'] = P + ': Abgleich'
    VZ = {'👤 Person': '👤 Personen', '🗺️ Ort': '🗺️ Orte', '📖 Begriff': '📖 Begriffe', '📊 Zahl im Gespräch': '📊 Zahlen im Gespräch', '📊 Zahl im Vortrag': '📊 Zahlen im Vortrag'}
    r3['bloecke'] = [klapp(VZ.get(b['kopf'][0], b['kopf'][0]), '%d Einträge' % len(b['zeilen']), b) if b['typ'] == 'tabelle' and not b.get('zeitachse') else b for b in r3['bloecke']]
    # ---- Reiter 4 ----
    B = r4['bloecke']; neu = []
    intro = next((b for b in B if b['typ'] == 'text' and not b.get('pruefstand')), None)
    if intro:
        x = re.match(r'^Neutraler Abgleich:.{0,240}?(?:Quellen?|Diagramm\w*)\.', intro['text'], re.S) or re.match(r'^Neutraler Abgleich:[^.]*\.', intro['text'])
        if x: intro['text'] = 'Neutraler Abgleich: oben die Diagramme, darunter jede Aussage zum Antippen – dahinter die gängige Darstellung bzw. Daten mit Quelle.' + intro['text'][x.end():]
        neu.append(intro)
    if len(D4) > 1: neu.append({"typ": "diagramme", "titel": "📊 Diagramme zum Abgleich", "text": "%d Diagramme – oben umschalten." % len(D4), "tafeln": eindeutig(taf(D4))})
    else: neu += D4
    neu += [b for b in B if b['typ'] == 'illu']
    punkte = []
    for b in B:
        if b['typ'] == 'tabelle' and b['kopf'][0].startswith('Aussage'):
            for z in b['zeilen']:
                a = z[0]; f = ''; th = None
                x = re.search(r'\s*\[((?:\d{1,2}:\d\d)(?:[\s,;–-]+\d{1,2}:\d\d)*)\]\.?\s*$', a)
                if x: f = x.group(1); a = a[:x.start()].rstrip(' ,;')
                zt = ZEIT.search(f) or ZEIT.search(z[0])
                if zt: th = thema_bei(int(zt.group(1)) * 60 + int(zt.group(2)))
                if a and a[-1] not in '.!?“"': a += '.'
                s = z[1] if len(z) == 3 else ' '.join('**%s:** %s' % (b['kopf'][i], z[i]) for i in range(1, len(z) - 1))
                punkte.append({"th": tname.get(th, 'Weitere Punkte'), "f": f, "a": a, "s": s, "q": z[-1]})
    reihe = [t['n'] for t in (g['themen'] if g else [])] + ['Weitere Punkte']
    punkte.sort(key=lambda p: reihe.index(p['th']))
    if punkte: neu.append({"typ": "bilanz", "k": k, "titel": "⚖️ Aussagen und Daten – %d Punkte" % len(punkte), "text": "Aussage antippen: gängige Darstellung bzw. Daten mit Quelle. Kein Urteil, wer Recht hat.", "punkte": punkte, "zu": True, "gruppen": True})
    neu += [b for b in B if b['typ'] == 'hinweis']
    for b in B:
        if b is intro or b['typ'] in ('vergleich', 'balken', 'kurs', 'illu', 'hinweis') or (b['typ'] == 'tabelle' and b['kopf'][0].startswith('Aussage')): continue
        ps = dict(pruefstand=True) if b.get('pruefstand') else {}
        if b['typ'] == 'tabelle': neu.append(klapp(b['kopf'][0], '%d Punkte mit Quelle' % len(b['zeilen']), b, **ps))
        elif b['typ'] == 'abschnitt' and 'Stand der Belege' not in b['titel'] and b.get('liste'): neu.append(klapp(b['titel'], '%d Punkte' % len(b['liste']), liste=b['liste'], **ps))
        elif b['typ'] == 'quellen': neu.append(klapp("🔗 Quellen", "alle Links dieses Abgleichs", b))
        else: neu.append(b)
    r4['bloecke'] = neu
    return 'umgestellt: %d Themen, %d Punkte, %d Diagramme' % (len(felder), len(punkte), len(D4))

for U in d['autoren']:
    if NUR_A and U['id'] != NUR_A: continue
    for k in [b['k'] for r in U['reiter'] for b in r['bloecke'] if b.get('typ') == 'folge']:
        if NUR_K and k != NUR_K: continue
        print(U['id'], k, '→', umbau(U, k))
h = h[:m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + h[m.end(2):]
open(Q, 'w').write(h)
