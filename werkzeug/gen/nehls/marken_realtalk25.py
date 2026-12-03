"""A-01 Nehls, Gespräch `realtalk25` („Realtalk Mai 2025“): Marken je Abgleich-Punkt nachtragen (03.12.2026).
Jeder Punkt wurde einzeln gelesen; im Zweifel „teils“ oder „offen“. Kein Urteil, wer Recht hat.
Dazu: „Abgleich auf einen Blick“ im Überblick, Zähler je Themenkarte, „In 30 Sekunden“ (vier Zeilen),
Diagramme in den Abschnitten (`dazu`), zwei neue Balken-Vergleiche aus Zahlen des Abgleichs.
Aufruf aus dem Repo-Hauptordner (wiederholbar):  python3 werkzeug/gen/nehls/marken_realtalk25.py
Muster für die übrigen älteren Folgen: MARKEN (Fundstelle → Stand), TOP, THEMA (Punkt in ein passenderes Thema)."""
import json, re, copy
K = "realtalk25"; Q = 'quelle/gruenwissen.html'
# Stand je Punkt, Schlüssel = Fundstelle des Punkts (eindeutig): g deckt sich · t teils · u Unterschied · o offen
MARKEN = {
 "0:18, 0:39, 1:08": "u",   # Lithium lebensnotwendig – Fachstellen: nicht als essenziell eingestuft
 "0:18": "t",               # Verbot stimmt; „Mangel“ ohne Referenzwert nicht festgestellt
 "0:39–0:41, 1:25–1:26, 2:07–2:09": "t",  # Cade 1949, FDA-Verbot, 7 Up belegt; 1 mg je Glas und Motiv nicht
 "0:29–0:30, 0:32, 1:33, 2:08": "t",      # Trinkwasser: Zusammenhang bei Suizid; Demenz uneinheitlich
 "0:39–0:40, 2:04": "g",    # Blutspiegel in der Therapie: Größenordnung passt
 "0:37–0:38": "u",          # Faktor 20 bei Selen/Zink – Daten: 3,6 bzw. 1,8
 "1:04–1:05, 1:24–1:25": "t",             # Schlaf/Psychose: Wirkung bekannt; Epilepsie: Gebrauchsinformation nennt Anfälle
 "0:18–0:22": "g",          # Aluminium: 10 mg (EFSA) und 20 mg (JECFA) wie genannt
 "0:41": "u",               # Schizophrenie ≠ gespaltene Persönlichkeit
 "1:09, 1:59–2:02": "t",    # Tocilizumab: frühe Studie ohne Nutzen, RECOVERY mit Nutzen
 "1:14–1:16": "o",          # 50 % DHA, Lithium im Fischhirn: nicht belegt gefunden
 "1:07": "u",               # 30.000 IE gegenüber Obergrenze 4.000 IE
 "0:03, 2:17": "g",         # Buch: 464 Seiten, Bestsellerliste
 "0:08–0:15": "u",          # Impfungen/Autismus: große Studien ohne Zusammenhang
 "0:14, 0:17": "t",         # Pockenpflicht, Thiomersal belegt; „80 Impfungen“, 50 % offen
 "0:09": "t",               # Anstieg belegt; Ursache laut CDC v. a. Diagnostik
 "0:06–0:13": "o",          # Lithium bei Autismus: keine kontrollierten Studien gefunden
 "0:31, 1:11": "u",         # Funkwellen: BfS/WHO-Review sehen kein erhöhtes Risiko
 "0:06–0:07, 0:25–0:26, 0:42": "t",       # PTBS belegt; Neubildung beim Erwachsenen offen
 "0:45–0:48, 0:55–0:56, 1:55": "t",       # Gedächtnis im Schlaf belegt; Amyloid-Abtransport widersprüchlich
 "0:43–0:44": "t",          # MKULTRA belegt; „Attentäter“ nicht
 "0:55–1:02": "o",          # Platzierung und Studie nicht belegt
 "1:33, 1:58–1:59": "t",    # Alzheimer: Maus-Daten und kleine Studien; kein Nachweis beim Menschen
 "1:16–1:18, 1:29–1:30, 1:34–1:37": "t",  # LUCA, Welterbe stimmen; Hund, Kohl weichen ab
 "1:27, 1:49–1:52": "t",    # Nacktmaus-Gen, Genzahl stimmen; Mais weicht ab
 "1:44–1:48": "t",          # Flynn-Effekt umweltbedingt; Erblichkeit hoch
 "1:39–1:43": "t",          # Sprachfamilien belegt; Ursprache aller Menschen nicht
 "1:19, 2:02": "o",         # Lithium bei akutem Covid: keine Studien gefunden
 "1:21–1:23": "t",          # GSK-3-Hemmung belegt; „Hauptursache“ und 10 Mrd. nicht
 "1:56–1:59, 2:19–2:20": "t",             # Zulassung, 133 Mrd. stimmen; „beschleunigt Alzheimer“ weicht ab
 "2:06–2:07": "g",          # Flexner-Report
 "0:26–0:28": "o",          # Forum belegt, Auftritt nicht
 "2:09–2:14": "t",          # Kennedy-Daten belegt; Treffen, „Wall Street“ nicht
 "2:18–2:21": "t",          # Petition belegt; Quorum, Datum weichen ab
}
TOP = ["0:18, 0:39, 1:08", "0:18", "0:29–0:30, 0:32, 1:33, 2:08", "0:18–0:22", "0:08–0:15",
       "0:45–0:48, 0:55–0:56, 1:55", "1:33, 1:58–1:59", "1:56–1:59, 2:19–2:20"]
# Punkte, die beim automatischen Umbau über die Fundstelle im falschen Thema gelandet sind
THEMA = {"1:33, 1:58–1:59": "Alzheimer-Mittel & Pharma", "1:09, 1:59–2:02": "Alzheimer-Mittel & Pharma",
         "0:06–0:13": "Impfungen, Aluminium, Autismus"}
BT_TEXT = "Hier steht nur, ob Gesagtes und Daten übereinstimmen – kein Urteil darüber, wer Recht hat. Punkt antippen: Daten und Quelle."
NICE = "https://nice.org.uk/guidance/qs95/chapter/quality-statement-5-maintaining-plasma-lithium-level"
ULM = "https://www.uniklinik-ulm.de/fileadmin/default/09_Sonstige/Klinische-Chemie/Seiteninhalte/Seiteninhalte_L/Lithium_FB-PAE_6_LI_OE.pdf"
BFR = "https://www.bfr.bund.de/fragen-und-antworten/thema/ausgewaehlte-fragen-und-antworten-zu-vitamin-d/"
EFSA = "https://www.efsa.europa.eu/sites/default/files/2024-05/ul-summary-report.pdf"
LI_BLUT = {"typ": "groessen", "titel": "🩸 Lithium im Blut: genannte Werte und Therapiebereich", "einheit": "µg/l", "log": True,
  "zeilen": [
   {"n": "bei 1 mg am Tag, laut Nehls", "w": 15, "wt": "15 µg/l", "art": "a", "u": "nicht nachgeprüft ❓"},
   {"n": "in der Therapie, laut Nehls", "w": 4000, "wt": "≈ 4.000 µg/l", "art": "a"},
   {"n": "Zielbereich der Therapie (0,6–0,8 mmol/l)", "w": 4860, "wt": "≈ 4.200–5.600 µg/l", "art": "b"},
   {"n": "giftig ab über 1,5 mmol/l", "w": 10410, "wt": "≈ 10.400 µg/l", "art": "b"}],
  "quelle": "[NICE QS95: Zielbereich](%s) · [Universitätsklinikum Ulm: Laborinformation Lithium](%s)" % (NICE, ULM),
  "hinweis": "Bezug zum Gespräch [0:39–0:40]. 📚 [Ergänzung] Umgerechnet mit der Molmasse von Lithium: 1 mmol/l entspricht 6.940 µg/l. Lithium als Arznei gehört in ärztliche Hand."}
VITD = {"typ": "groessen", "titel": "☀️ Vitamin D am Tag: genannte Menge und Richtwerte", "einheit": "IE",
  "zeilen": [
   {"n": "Schätzwert der DGE ohne Sonne (20 Mikrogramm)", "w": 800, "wt": "800 IE", "art": "b"},
   {"n": "Obergrenze der EFSA für Erwachsene (100 Mikrogramm)", "w": 4000, "wt": "4.000 IE", "art": "b"},
   {"n": "Gastgeber, zeitweise täglich", "w": 30000, "wt": "30.000 IE", "art": "a", "u": "das 7,5-Fache der Obergrenze"}],
  "quelle": "[BfR: Fragen und Antworten zu Vitamin D (Stand 30.12.2025)](%s) · [EFSA: Übersicht der Obergrenzen (Aug. 2025)](%s)" % (BFR, EFSA),
  "hinweis": "Bezug zum Gespräch [1:07]. Das BfR verbindet eine dauerhafte Zufuhr ab 100 Mikrogramm (4.000 IE) am Tag mit Risiken, etwa für die Nieren. Keine Empfehlung."}
KURZ = ["**Lithium:** für Nehls lebensnotwendig, ein Mangel sei weit verbreitet [seine Sicht]. Fachstellen stufen es nicht als lebensnotwendig ein; als Nahrungsergänzung ist es in der EU nicht zugelassen.",
        "**Impfungen und Aluminium:** für ihn Auslöser von Entzündungen im Gehirn und von Autismus [seine Sicht]. Große Studien fanden keinen Zusammenhang.",
        "**Gehirn und Schlaf:** der Hippocampus als „mentales Immunsystem“, Schlaf als „Upload“ des Gedächtnisses, dazu das Race Across America mit acht Stunden Schlaf je Nacht.",
        "**Außerdem:** Evolution und Glaube, Herkunft und Intelligenz, Kritik an Alzheimer-Antikörpern, Robert F. Kennedy und eine Petition an die EU."]
# Diagramm → Abschnitt (Anfang des Titels ohne Emoji)
DAZU = [("Fallbeispiel, Impfungen und Aluminium", "kurs:Autismus-Häufigkeit"), ("Lithium im Trinkwasser: Kriminalität", "tafel:Lithium im Trinkwasser"),
        ("John Cade 1949", "neu:li"), ("„Ich merke nichts“", "neu:vd"),
        ("Antikörper gegen Amyloid", "tafel:Lecanemab"), ("Monoklonale Antikörper und der Zytokinsturm", "tafel:Tocilizumab bei COVID-19")]

h = open(Q).read(); m = re.search(r'(<script type="application/json" id="daten">)(.*?)(</script>)', h, re.S); d = json.loads(m.group(2))
U = next(x for x in d['autoren'] if x['id'] == 'nehls'); R = {r['id']: r for r in U['reiter']}
ub, ab, abg = R[K]['bloecke'], R[K + 'ab']['bloecke'], R[K + 'abgleich']['bloecke']
bil = next(b for b in abg if b['typ'] == 'bilanz'); P = bil['punkte']
assert len(P) == len(MARKEN) == 34 and {p['f'] for p in P} == set(MARKEN), 'Punkte passen nicht zur Liste'
tf = next(b for b in ub if b['typ'] == 'themenfelder'); RF = [f['n'] for f in tf['felder']]
for p in P:
    p['st'] = MARKEN[p['f']]; p['th'] = THEMA.get(p['f'], p['th']); p.pop('top', None)
    if p['f'] in TOP: p['top'] = 1
    assert p['th'] in RF, p['th']
P.sort(key=lambda p: RF.index(p['th']))            # stabil: Reihenfolge im Thema bleibt
n = {k: sum(1 for p in P if p['st'] == k) for k in 'gtuo'}
bil.update(titel="⚖️ Alle Punkte", text=BT_TEXT, filter=True, zu=True, gruppen=True)
for f in tf['felder']: f['st'] = {k: sum(1 for p in P if p['th'] == f['n'] and p['st'] == k) for k in 'gtuo'}
# Diagramme: zwei neue Tafeln im Abgleich, drei im Überblick
dia4 = next(b for b in abg if b['typ'] == 'diagramme'); T = {t['n']: t['b'] for t in dia4['tafeln']}
for name, b in (("Lithium im Blut", LI_BLUT), ("Vitamin D am Tag", VITD)):
    dia4['tafeln'] = [t for t in dia4['tafeln'] if t['n'] != name] + [{"n": name, "b": b}]
dia4['text'] = "%d Diagramme – oben umschalten. Dunkelgrau: im Gespräch genannt. Farbig: Fachstellen und Studien." % len(dia4['tafeln'])
dia1 = next(b for b in ub if b['typ'] == 'diagramme')
dia1['tafeln'] = [{"n": "Lithium im Blut", "b": LI_BLUT}, {"n": "Lithium im Trinkwasser", "b": T["Lithium im Trinkwasser"]}, {"n": "Zahlen im Vergleich", "b": T["Zahlen im Vergleich"]}]
# Überblick: In 30 Sekunden, Abgleich auf einen Blick
kz = next(b for b in ub if b['typ'] == 'abschnitt' and b['titel'].startswith('⚡')); kz.update(titel="⚡ In 30 Sekunden", liste=KURZ)
ub[:] = [b for b in ub if b['typ'] != 'bilanz']
ub.insert(ub.index(dia1) + 1, {"typ": "bilanz", "k": K, "titel": "⚖️ Abgleich auf einen Blick", "text": BT_TEXT, "punkte": P, "zeige": 8, "mehr": "Alle %d Punkte mit Quellen" % len(P)})
fo = next(b for b in ub if b['typ'] == 'folge')
fo['kacheln'] = [[str(len(RF)), "Themen"], [str(len(P)), "Abgleich-Punkte"], [str(len(dia4['tafeln'])), "Diagramme"], [str(sum(1 for b in ab if b['typ'] == 'abschnitt')), "Abschnitte"]]
# Diagramme in die Abschnitte
for anfang, was in DAZU:
    a = next(b for b in ab if b['typ'] == 'abschnitt' and anfang in b['titel']); art, name = was.split(':', 1)
    if art == 'neu': b = LI_BLUT if name == 'li' else VITD
    else:
        b = copy.deepcopy(T[name])
        if b['typ'] == 'kurs': b['id'] += '-ab'
    a['dazu'] = [b]
h = h[:m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + h[m.end(2):]
open(Q, 'w').write(h); print('realtalk25:', len(P), 'Punkte', n, '· top', sum(1 for p in P if p.get('top')), '· Diagramme', len(dia4['tafeln']), '· dazu', len(DAZU))
