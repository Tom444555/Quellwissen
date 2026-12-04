"""Marken an den Abgleich-Punkten einer älteren Folge nachtragen (neuer Aufbau, seit 03.12.2026).
Jeder Punkt wird vorher einzeln gelesen; im Zweifel „teils“ (t) oder „offen“ (o). Kein Urteil, wer Recht hat.
Aufruf aus einem kleinen Skript je Sammelstelle (Muster: werkzeug/gen/ganser/marken_ganser.py):
    import sys; sys.path.insert(0, 'werkzeug/vorlagen'); from marken_lib import marken
    marken('ganser', 'video', MARKEN, TOP, THEMA, KURZ, DAZU)
MARKEN: Anfang der Aussage (eindeutig) → 'g' deckt sich · 't' teils · 'u' Unterschied · 'o' offen
TOP:    Anfänge der sechs bis acht wichtigsten Aussagen (für „Abgleich auf einen Blick“)
THEMA:  Anfang der Aussage → Name des passenderen Themas (beim Umbau falsch einsortierte Punkte)
KURZ:   vier Zeilen für „⚡ In 30 Sekunden“ (oder None: bleibt)
DAZU:   Liste (Teil des Abschnitt-Titels, Name der Tafel im Abgleich) – Diagramm in den Abschnitt hängen
Wiederholbar. Setzt: st/top je Punkt, Filter im Abgleich, Zähler je Themenkarte, Bilanz im Überblick."""
import json, re, copy
BT_TEXT = "Hier steht nur, ob Gesagtes und Daten übereinstimmen – kein Urteil darüber, wer Recht hat. Punkt antippen: Daten und Quelle."
def marken(autor, K, MARKEN, TOP, THEMA=None, KURZ=None, DAZU=None, Q='quelle/gruenwissen.html'):
    THEMA = THEMA or {}; DAZU = DAZU or []
    h = open(Q).read(); m = re.search(r'(<script type="application/json" id="daten">)(.*?)(</script>)', h, re.S); d = json.loads(m.group(2))
    U = next(x for x in d['autoren'] if x['id'] == autor); R = {r['id']: r for r in U['reiter']}
    ub, ab, abg = R[K]['bloecke'], R[K + 'ab']['bloecke'], R[K + 'abgleich']['bloecke']
    bils = [b for b in abg if b['typ'] == 'bilanz']; assert len(bils) == 1, 'genau eine Bilanz im Abgleich erwartet'
    bil = bils[0]; P = bil['punkte']
    tf = next(b for b in ub if b['typ'] == 'themenfelder'); RF = [f['n'] for f in tf['felder']]
    def schluessel(p, D, pflicht=True):
        tr = [k for k in D if p['a'].startswith(k)]
        assert len(tr) <= 1, ('mehrdeutig', p['a'][:50], tr)
        assert tr or not pflicht, ('ohne Marke', p['a'][:60])
        return tr[0] if tr else None
    benutzt = set()
    for p in P:
        k = schluessel(p, MARKEN); benutzt.add(k); p['st'] = MARKEN[k]; assert p['st'] in 'gtuo'
        p.pop('top', None)
        if any(p['a'].startswith(t) for t in TOP): p['top'] = 1
        t = schluessel(p, THEMA, False)
        if t: p['th'] = THEMA[t]
        assert p['th'] in RF, ('Thema unbekannt', p['th'])
    assert benutzt == set(MARKEN), ('Marken ohne Punkt', set(MARKEN) - benutzt)
    assert sum(1 for p in P if p.get('top')) == len(TOP), 'TOP passt nicht zu den Punkten'
    P.sort(key=lambda p: RF.index(p['th']))
    n = {k: sum(1 for p in P if p['st'] == k) for k in 'gtuo'}
    bil.update(titel="⚖️ Alle Punkte", text=BT_TEXT, filter=True, zu=True, gruppen=True)
    for f in tf['felder']: f['st'] = {k: sum(1 for p in P if p['th'] == f['n'] and p['st'] == k) for k in 'gtuo'}
    dia1 = next(b for b in ub if b['typ'] == 'diagramme')
    ub[:] = [b for b in ub if b['typ'] != 'bilanz']
    ub.insert(ub.index(dia1) + 1, {"typ": "bilanz", "k": K, "titel": "⚖️ Abgleich auf einen Blick", "text": BT_TEXT, "punkte": P, "zeige": len(TOP), "mehr": "Alle %d Punkte mit Quellen" % len(P)})
    if KURZ:
        assert len(KURZ) == 4
        kz = next(b for b in ub if b['typ'] == 'abschnitt' and b['titel'].startswith('⚡')); kz.update(titel="⚡ In 30 Sekunden", liste=KURZ)
    T = {}
    for b in abg:
        if b['typ'] == 'diagramme': T.update({t['n']: t['b'] for t in b['tafeln']})
    for anfang, name in DAZU:
        tr = [b for b in ab if b['typ'] == 'abschnitt' and anfang in b['titel']]; assert len(tr) == 1, ('Abschnitt', anfang, len(tr))
        b = copy.deepcopy(T[name])
        if b['typ'] == 'kurs': b['id'] += '-ab'
        tr[0]['dazu'] = [b]
    h = h[:m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + h[m.end(2):]
    open(Q, 'w').write(h); print('%s/%s: %d Punkte %s · top %d · dazu %d' % (autor, K, len(P), n, len(TOP), len(DAZU)))
