"""A-13 Gerald Hüther – Rahmen der Sammelstelle (Person, Seine Sicht, Videos, Web, Quellen), angelegt am 03.12.2026.
Verschiebt beim ersten Lauf das {ungeskriptet}-Gespräch von A-08 (`huether…`) hierher (`ungeskriptet…`, Titel „Ungeskriptet: …“).
Wiederholbar: Person, Seine Sicht und Videos werden neu geschrieben, Video-Reiter, Web und Quellen bleiben.
Aufruf aus dem Repo-Hauptordner:  python3 werkzeug/gen/huether/rahmen_huether.py
Vorher einmal:  python3 werkzeug/zeichnung_einbauen.py werkzeug/gen/huether/z_huetherp.js
„Seine Sicht“ entsteht aus dem roten Faden jedes Videos – nach jedem neuen Video diesen Lauf wiederholen."""
import json, re
Q = 'quelle/gruenwissen.html'; AID = 'huether'; STAND = '03.12.2026'
L = lambda t, u: "[%s](%s)" % (t, u)
NDS = L("Niedersächsische Personen: Gerald Hüther (Stand 28.07.2026)", "https://personen.niedersaechsische-bibliographie.de/person/export/104311100X/")
VITA = L("Kurzvita Gerald Hüther (Handwerk.de, 2022)", "https://www.handwerk.de/sites/default/files/2022-06/Gerald%20H%C3%BCther_Kurzvita.pdf")
VERLAG = L("Autorenangabe des Verlags (bei Hugendubel)", "https://www.hugendubel.de/de/ebook_epub/-24942729-produkt-details.html")
TAZ = L("taz, Interview 2013: „Das Gehirn ist nie fertig“", "https://taz.de/!5062815/")
DB = L("Deutsche Biographie: Hüther, Gerald", "https://www.deutsche-biographie.de/pnd11579722X.html")
AKA = L("Akademie für Potentialentfaltung", "https://akademiefuerpotentialentfaltung.org/")

h = open(Q).read(); m = re.search(r'(<script type="application/json" id="daten">)(.*?)(</script>)', h, re.S); d = json.loads(m.group(2)); A = d['autoren']
ung = next(x for x in A if x['id'] == 'ungeskriptet')
U = next((x for x in A if x['id'] == AID), None)
if U is None:
    U = {"id": AID, "nr": "A-13", "name": "Prof. Dr. Gerald Hüther", "botan": "Neurobiologe, Autor, Vorstand der Akademie für Potentialentfaltung",
         "volksnamen": [], "kurz": "", "steckbrief": [], "reiter": []}
    A.append(U)
U["kurz"] = ("Gerald Hüther ist Neurobiologe und Autor. Er spricht über Gehirn und Lernen, Angst, Würde und das Zusammenleben. "
             "Hier gesammelt: seine Gespräche – je Video Überblick, Gespräch, Zeitachse und Abgleich mit Daten.")

# ---- {ungeskriptet}-Gespräch von A-08 hierher verschieben (einmalig) ----
ALT = ['huether', 'huetherab', 'huetherzeit', 'huetherabgleich']; NEU = ['ungeskriptet', 'ungeskriptetab', 'ungeskriptetzeit', 'ungeskriptetabgleich']
mov = [r for r in ung['reiter'] if r['id'] in ALT]
def um(o):
    if isinstance(o, dict):
        if o.get('k') == 'huether': o['k'] = 'ungeskriptet'
        for v in o.values(): um(v)
    elif isinstance(o, list): [um(v) for v in o]
if mov:
    assert [r['id'] for r in mov] == ALT
    ung['reiter'] = [r for r in ung['reiter'] if r['id'] not in ALT]
    for r, i in zip(mov, NEU):
        assert r['titel'].startswith('Hüther: '); r['id'] = i; r['titel'] = 'Ungeskriptet' + r['titel'][len('Hüther'):]; um(r)
    for s in ung['steckbrief']:
        if s[0] == 'Ausgewertete Folgen': s[1] = 'Gudwis, Merscher, Regenauer, Jebsen, Drewermann, Ganteför, Kowallik, Guérot (hier); Krall, Ganser, Nehls, Kowallik, Hüther (bei den Autoren)'
    fo = next(r for r in ung['reiter'] if r['id'] == 'folgen')['bloecke']
    if not any(b.get('umzug') for b in fo):
        fo.insert(2, {"typ": "hinweis", "umzug": True, "text": "Das Gespräch mit Gerald Hüther („Deshalb fühlst du dich schlecht“) steht seit %s bei {{a:huether-ungeskriptet|Gerald Hüther (A-13)}}, das mit Daniele Ganser bei {{a:ganser-video|Daniele Ganser (A-04)}}." % STAND})

fest = {'person', 'sicht', 'folgen', 'web', 'quellen'}
videos = [r for r in U['reiter'] if r['id'] not in fest] + mov
alt = {r['id']: r for r in U['reiter']}

# ---- Person ----
person = {"id": "person", "titel": "Person", "bloecke": [
    {"typ": "text", "text": "**Gerald Hüther** (geb. 15.02.1951 in Emleben, Thüringen) ist Neurobiologe und Autor. Er studierte und promovierte in Leipzig, kam Ende der 1970er-Jahre aus der DDR nach Göttingen, forschte dort am Max-Planck-Institut für experimentelle Medizin und an der Psychiatrischen Klinik der Universität und ist seit 2015 Vorstand der Akademie für Potentialentfaltung. Bekannt wurde er durch Sachbücher und Vorträge über Gehirn, Lernen, Angst und Würde."},
    {"typ": "text", "text": "Dieser Eintrag ist als **Sammelstelle für seine Gespräche** angelegt: Jedes ausgewertete Video bekommt vier Reiter (Überblick, Gespräch, Zeitachse, Abgleich). Was er sagt, steht als „[seine Sicht]“ da; daneben steht, was Studien und Fachstellen dazu sagen, mit Quelle. Die Bewertung bleibt bei dir."},
    {"typ": "illu", "id": "huetherp_beduerfnisse", "titel": "Skizze: Verbundenheit und Wachsen – die zwei Grundbedürfnisse (Darstellung laut Hüther, schematisch)"},
    {"typ": "tabelle", "kopf": ["🧭 Stationen", "Was", "Quelle"], "stapel": True, "zeilen": [
        ["15.02.1951", "geboren in Emleben (Thüringen)", NDS + " · " + DB],
        ["bis Ende der 1970er", "Biologiestudium und Promotion in Leipzig; wissenschaftliche Arbeit an den Zoologischen Instituten in Leipzig und Jena", VITA],
        ["Ende der 1970er", "Flucht aus der DDR; wie er sie selbst schildert, steht im {{a:huether-ungeskriptetab|{ungeskriptet}-Gespräch}} [seine Schilderung]", NDS],
        ["ab 1979", "Max-Planck-Institut für experimentelle Medizin in Göttingen", VERLAG],
        ["1994–2006", "leitet eine von ihm aufgebaute Forschungsabteilung an der Psychiatrischen Klinik in Göttingen", VERLAG],
        ["2004–2016", "Professor für Neurobiologie an der Universität Göttingen; habilitiert an der Medizinischen Fakultät", VERLAG + " · " + VITA],
        ["seit 2015", "Vorstand der Akademie für Potentialentfaltung", VITA + " · " + AKA],
        ["Hinweis ❓", "Zur Professur nennen die Quellen unterschiedliche Jahre: die taz 2013 „seit 1988 Professor“, der Verlag „2004–2016“. Welche Angabe stimmt, ist hier nicht geklärt.", TAZ + " · " + VERLAG]]},
    {"typ": "illu", "id": "huetherp_stationen", "titel": "Skizze: Stationen von Gerald Hüther (belegte Jahre)"},
    {"typ": "abschnitt", "titel": "Kurz zusammengefasst", "liste": [
        "Fach: Neurobiologie – Hirnentwicklung, Angst und Stress, die Rolle der Gefühle beim Lernen.",
        "Bücher (Auswahl): „Biologie der Angst“, „Bedienungsanleitung für ein menschliches Gehirn“, „Was wir sind und was wir sein könnten“, „Würde“ (2018).",
        "Kerngedanke [seine Sicht]: Menschen brauchen Verbundenheit und die Möglichkeit zu wachsen; wer zum Objekt von Belehrung und Bewertung gemacht wird, verliert beides. Mehr dazu im Reiter „Seine Sicht“.",
        "❓ Noch nicht zusammengetragen: Stimmen zu Person und Werk (Zustimmung, Einwände aus der Forschung und seine Antworten darauf)."]}]}

# ---- Seine Sicht: aus dem roten Faden jedes Videos ----
def faden(r1):
    B = r1['bloecke']
    for b in B:
        if b.get('typ') == 'klapp' and 'Faden' in b.get('titel', ''):
            aus = list(b.get('liste') or [])
            for x in b.get('bloecke', []): aus += x.get('liste', [])
            return aus
    for b in B:
        if b.get('typ') == 'klapp' and 'Kernaussagen' in b.get('titel', ''):
            return ["[seine Sicht] %s %s" % (z[1], z[3]) for t in b['bloecke'] if t.get('typ') == 'tabelle' for z in t['zeilen']]
    return []
erste = [r for r in videos if any(b.get('typ') == 'folge' for b in r['bloecke'])]
sb = [{"typ": "text", "text": "So sieht Gerald Hüther die Dinge – in seiner eigenen Logik und ohne Wertung, Video für Video. Was Studien und Fachstellen dazu sagen, steht je Video im Reiter „Abgleich“; dort steht auch der Prüfstand für Staat und Institutionen."}]
for r in erste:
    fo = next(b for b in r['bloecke'] if b['typ'] == 'folge'); li = faden(r)
    if li: sb.append({"typ": "abschnitt", "titel": "🔦 %s (%s)" % (fo.get('kanal', ''), fo.get('datum', '')), "liste": li + ["🔗 Zum Video: {{a:%s-%s|Überblick}} · {{a:%s-%sabgleich|Abgleich}}" % (AID, fo['k'], AID, fo['k'])]})
sicht = {"id": "sicht", "titel": "Seine Sicht", "bloecke": sb}
folgen = {"id": "folgen", "titel": "Videos", "bloecke": [
    {"typ": "text", "text": "Alle ausgewerteten Videos mit Gerald Hüther. Eine Karte antippen öffnet die Auswertung; oben in der Leiste lässt sich jedes Video auch direkt wählen. Weitere Transkripte kommen hier dazu."},
    {"typ": "folgenkarten"}]}
web = alt.get('web') or {"id": "web", "titel": "Web", "bloecke": [
    {"typ": "text", "text": "Seiten und Videos. Stand: Dezember 2026; YouTube-Titel sind die Originaltitel."},
    {"typ": "tabelle", "kopf": ["🌐 Seite", "Link"], "zeilen": [["Akademie für Potentialentfaltung", AKA], ["Niedersächsische Personen", NDS], ["Deutsche Biographie", DB]]},
    {"typ": "tabelle", "kopf": ["🎬 Video", "Kanal", "Link"], "zeilen": []}]}
quellen = alt.get('quellen') or {"id": "quellen", "titel": "Quellen", "bloecke": [
    {"typ": "quellen", "eintraege": []},
    {"typ": "text", "text": "Grundlage: Transkripte der Videos (automatische Untertitel) sowie die verlinkten Seiten. Was nicht geprüft werden konnte, ist mit ❓ markiert."}]}
U['reiter'] = [person, sicht, folgen] + videos + [web, quellen]
# Videos unter Web und Quellen nachtragen; Quellen der Person
vt = web['bloecke'][2]['zeilen']; qe = quellen['bloecke'][0]['eintraege']
for r in erste:
    fo = next(b for b in r['bloecke'] if b['typ'] == 'folge')
    if not any(fo['url'] in z[-1] for z in vt): vt.append([fo['titel'], fo.get('kanal', ''), '[ansehen](%s)' % fo['url']])
    if not any(e[1] == fo['url'] for e in qe): qe.insert(0, ["Video: %s – %s (YouTube)" % (fo['titel'], fo.get('kanal', '')), fo['url']])
ZWEIT = [["Gerald Hüther - Was uns glücklich und lebendig macht | Interview: Wir informieren uns zu Tode (zweite Fassung des Gesprächs mit Peter Samuel Jost)", "Gerald Huether", "https://www.youtube.com/watch?v=qzimchJY67Y", "jost"]]
for t, kan, u, k in ZWEIT:
    if any(r['id'] == k for r in erste):
        if not any(u in z[-1] for z in vt): vt.append([t, kan, '[ansehen](%s)' % u])
        if not any(e[1] == u for e in qe): qe.append(["Video: %s – %s (YouTube)" % (t, kan), u])
for q in (NDS, DB, VITA, VERLAG, TAZ, AKA):
    t, u = re.match(r'\[(.+)\]\((.+)\)$', q).groups()
    if not any(e[1] == u for e in qe): qe.append([t, u])
if mov:   # Quellen des verschobenen Gesprächs mitnehmen
    for b in mov[3]['bloecke']:
        for t, u in re.findall(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', json.dumps(b, ensure_ascii=False)):
            if not any(e[1] == u for e in qe): qe.append([t, u])
nv = len(erste)
U['steckbrief'] = [["Geboren", "15.02.1951 in Emleben (Thüringen)"], ["Beruf", "Neurobiologe, Autor"],
    ["Amt", "Vorstand der Akademie für Potentialentfaltung (seit 2015)"],
    ["Bücher", "Biologie der Angst, Bedienungsanleitung für ein menschliches Gehirn, Was wir sind und was wir sein könnten, Würde (2018)"],
    ["Kernthemen", "Gehirn und Lernen, Angst, Würde, Potentialentfaltung, Zusammenleben"],
    ["Ausgewertete Videos", "%d (Stand %s)" % (nv, STAND)]]
h = h[:m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + h[m.end(2):]

# ---- QW_KONFIG: Gruppe, Sprungziel, „Was ist neu“ ----
h = h.replace('#a-ungeskriptet-huether', '#a-huether-ungeskriptet')
if "ids:['huether'" not in h:   # auch erkennen, wenn die Gruppe inzwischen weitere Autoren enthält (z. B. mausfeld)
    alt_g = "{t:'Gesundheit & Ernährung',ids:['nehls','kowallik','wolff']},"; assert alt_g in h
    h = h.replace(alt_g, alt_g + "\n    {t:'Gehirn & Gesellschaft',ids:['huether']},", 1)
titel = ["{ungeskriptet}" if 'ungeskriptet' in (next(b for b in r['bloecke'] if b['typ'] == 'folge').get('kanal', '')) else next(b for b in r['bloecke'] if b['typ'] == 'folge').get('kanal', '') for r in erste]
zeile = "  {d:'2026-12-03', t:'Neu: Gerald Hüther (A-13)', k:'Eigene Sammelstelle für Gespräche mit dem Neurobiologen: %d %s (%s), dazu Person, Stationen und „Seine Sicht“.', h:'#a-huether', art:'Autor'},\n" % (nv, 'Video' if nv == 1 else 'Videos', ', '.join(titel))
i = h.index('<script id="qw-konfig">'); h = re.sub(r"  \{d:'2026-12-03', t:'Neu: Gerald Hüther \(A-13\)'[^\n]*\n", '', h)
a = re.search(r"\n(  \{d:'[\d-]+',\s*t:)", h[i:]); p = i + a.start() + 1; h = h[:p] + zeile + h[p:]
open(Q, 'w').write(h); print('A-13 huether:', [r['id'] for r in U['reiter']], '· Videos', nv, '· verschoben', bool(mov))
