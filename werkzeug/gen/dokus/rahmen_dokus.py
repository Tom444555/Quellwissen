"""A-16 Dokumentarfilme – Rahmen der Sammelstelle (Sammlung, Filme, Web, Quellen), angelegt am 08.12.2026.
Je ausgewertetem Film vier Reiter (z. B. naza, nazaab, nazazeit, nazaabgleich).
Wiederholbar: „Sammlung“ und „Filme“ werden neu geschrieben, Film-Reiter, Web und Quellen bleiben.
Aufruf aus dem Repo-Hauptordner:  python3 werkzeug/gen/dokus/rahmen_dokus.py
Andere Quelle zum Testen:  QW_Q=<pfad>/test.html python3 …/rahmen_dokus.py
Vorher einmal:  python3 werkzeug/zeichnung_einbauen.py werkzeug/gen/dokus/z_dokusp.js
Reihenfolge bei einem neuen Film: rahmen_dokus.py (legt den Eintrag an) → gen_<k>.py → rahmen_dokus.py (zieht Web, Quellen, „Was ist neu“ nach)."""
import json, os, re
Q = os.environ.get('QW_Q', 'quelle/gruenwissen.html'); AID = 'dokus'; STAND = '08.12.2026'

h = open(Q).read(); m = re.search(r'(<script type="application/json" id="daten">)(.*?)(</script>)', h, re.S); d = json.loads(m.group(2)); A = d['autoren']
U = next((x for x in A if x['id'] == AID), None)
if U is None:
    U = {"id": AID, "nr": "A-16", "name": "Dokumentarfilme", "botan": "Sammelstelle für ausgewertete Dokumentarfilme",
         "volksnamen": [], "kurz": "", "steckbrief": [], "reiter": []}
    A.append(U)
U["kurz"] = ("Hier stehen ausgewertete Dokumentarfilme, die zu keiner anderen Sammelstelle gehören – je Film Überblick, "
             "der Verlauf Szene für Szene, Zeitachse und Abgleich mit Daten und der Gegenseite.")

fest = {'person', 'folgen', 'web', 'quellen'}
videos = [r for r in U['reiter'] if r['id'] not in fest]
alt = {r['id']: r for r in U['reiter']}
erste = [r for r in videos if any(b.get('typ') == 'folge' for b in r['bloecke'])]
FO = [next(b for b in r['bloecke'] if b['typ'] == 'folge') for r in erste]
titel = ["„%s“" % f['titel'] for f in FO]

# ---- Sammlung ----
filmzeilen = [["{{a:dokus-%s|%s}}" % (f['k'], f['titel']), f.get('rolle', ''), f.get('kanal', ''), f.get('datum', ''), f.get('thema', '')] for f in FO] or [["–", "", "", "", "noch kein Film ausgewertet"]]
person = {"id": "person", "titel": "Sammlung", "bloecke": [
    {"typ": "text", "text": "**Dokumentarfilme** sind keine Gespräche mit einem Gast, sondern gebaute Erzählungen: Die Macher wählen aus, wen sie befragen, was sie zeigen und in welcher Reihenfolge. Diese Sammelstelle nimmt Filme auf, die zu keiner Person und keinem Kanal mit eigenem Eintrag gehören. Jeder Film wird gleich ausgewertet – vier Reiter: Überblick, der Verlauf Szene für Szene, Zeitachse, Abgleich."},
    {"typ": "text", "text": "Was im Film gesagt wird, steht in eigenen Worten und mit Zeitmarke da; daneben steht, was Daten, andere Redaktionen und die im Film angegriffene Seite dazu sagen – jeweils mit Quelle. Gleicher Maßstab für alle: Staat, Behörden und Organisationen werden genauso geprüft wie der Film selbst. Die Bewertung bleibt bei dir."},
    {"typ": "illu", "id": "dokusp_aufbau", "titel": "Skizze: So wird ein Dokumentarfilm hier ausgewertet (schematisch)"},
    {"typ": "tabelle", "kopf": ["🎬 Film", "Regie", "Produktion", "Erschienen", "Worum es geht"], "stapel": True, "zeilen": filmzeilen},
    {"typ": "illu", "id": "dokusp_fragen", "titel": "Skizze: Fünf Fragen an jeden Dokumentarfilm (Lesehilfe, schematisch)"},
    {"typ": "abschnitt", "titel": "Fünf Fragen an jeden Dokumentarfilm", "liste": [
        "**Wer spricht – und wer nicht?** Zeugen, Betroffene, Fachleute, Verantwortliche: Wer fehlt, steht im Abgleich unter „Der Film im Prüfstand“.",
        "**Was ist zu sehen, was wird nur erzählt?** Aufnahmen vom Geschehen sind etwas anderes als Erinnerungen daran.",
        "**Woher kommen die Zahlen?** Jede Zahl steht im Zahlen-Verzeichnis mit dem Stand des Abgleichs.",
        "**Kommt die Gegenseite zu Wort?** Wenn nicht, steht ihre Antwort hier daneben – mit Quelle.",
        "**Wer hat gedreht und bezahlt?** Steht im Steckbrief des Films.",
        "📚 [Ergänzung] Die Fragen gelten für jeden Film, gleich welcher Richtung. Sie sind eine Lesehilfe, kein Urteil."]},
    {"typ": "abschnitt", "titel": "Kurz zusammengefasst", "liste": [
        "Hier ausgewertet: %s." % (", ".join(titel) if titel else "noch kein Film"),
        "Filme und Gespräche mit eigener Sammelstelle stehen dort: {{a:ganser|Daniele Ganser (A-04)}}, {{a:ungeskriptet|{ungeskriptet} (A-08)}}, {{a:realtalk|REALTALK MEDIA (A-12)}}, {{a:kenfm|KenFM (A-15)}} und weitere.",
        "Zum Hintergrund: {{w:kriege|Kriege (W-03)}} · {{w:politik|Politik}}."]}]}
folgen = {"id": "folgen", "titel": "Filme", "bloecke": [
    {"typ": "text", "text": "Alle ausgewerteten Dokumentarfilme. Eine Karte antippen öffnet die Auswertung; oben in der Leiste lässt sich jeder Film auch direkt wählen."},
    {"typ": "folgenkarten"}]}
web = alt.get('web') or {"id": "web", "titel": "Web", "bloecke": [
    {"typ": "text", "text": "Die Filme zum Ansehen. Stand: Dezember 2026; Titel wie im Original."},
    {"typ": "tabelle", "kopf": ["🎬 Film", "Kanal", "Link"], "zeilen": []}]}
quellen = alt.get('quellen') or {"id": "quellen", "titel": "Quellen", "bloecke": [
    {"typ": "quellen", "eintraege": []},
    {"typ": "text", "text": "Grundlage: die Untertitel der Filme als Transkript sowie die verlinkten Seiten; alle Quellen eines Films stehen in seinem Abgleich. Was nicht geprüft werden konnte, ist mit ❓ markiert."}]}
U['reiter'] = [person, folgen] + videos + [web, quellen]
vt = next(b for b in web['bloecke'] if b.get('typ') == 'tabelle' and b['kopf'][0].startswith('🎬'))['zeilen']
qe = next(b for b in quellen['bloecke'] if b.get('typ') == 'quellen')['eintraege']
for fo in FO:
    if not any(fo['url'] in z[-1] for z in vt): vt.append([fo['titel'], fo.get('kanal', ''), '[ansehen](%s)' % fo['url']])
    if not any(e[1] == fo['url'] for e in qe): qe.insert(0, ["Film: %s – %s (YouTube)" % (fo['titel'], fo.get('kanal', '')), fo['url']])
nv = len(FO)
U['steckbrief'] = [["Art", "Sammelstelle für Dokumentarfilme"], ["Aufbau je Film", "Überblick, Verlauf (Interviews oder Szenen), Zeitachse, Abgleich"],
    ["Maßstab", "Aussagen im Film neben Daten und der Gegenseite, je Punkt mit Quelle; kein Urteil"],
    ["Ausgewertete Filme", "%d (Stand %s)%s" % (nv, STAND, (" – " + ", ".join(titel)) if titel else "")]]
h = h[:m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + h[m.end(2):]

# ---- QW_KONFIG: Gruppe, „Was ist neu“ ----
if "ids:['ungeskriptet','wikihausen','realtalk','kenfm','dokus']" not in h:
    assert "ids:['ungeskriptet','wikihausen','realtalk','kenfm']" in h
    h = h.replace("ids:['ungeskriptet','wikihausen','realtalk','kenfm']", "ids:['ungeskriptet','wikihausen','realtalk','kenfm','dokus']", 1)
ziel = '#a-dokus-' + FO[-1]['k'] if FO else '#a-dokus'
zeile = "  {d:'2026-12-08', t:'Neu: Dokumentarfilme (A-16)%s', k:'Eigene Sammelstelle für Dokumentarfilme. Erster Film: „NAZA“ (The Guardian, 2026) – der Verlauf Interview für Interview, die Zahlen im Verhältnis, dazu der Abgleich mit Daten der Vereinten Nationen und den Antworten der israelischen Armee.', h:'%s', art:'Autor'},\n" % (
    (' mit ' + ', '.join(titel)) if titel else '', ziel)
i = h.index('<script id="qw-konfig">'); h = re.sub(r"  \{d:'2026-12-08', t:'Neu: Dokumentarfilme \(A-16\)[^\n]*\n", '', h)
a = re.search(r"\n(  \{d:'[\d-]+',\s*t:)", h[i:]); p = i + a.start() + 1; h = h[:p] + zeile + h[p:]
open(Q, 'w').write(h); print('A-16 dokus:', [r['id'] for r in U['reiter']], '· Filme', nv)
