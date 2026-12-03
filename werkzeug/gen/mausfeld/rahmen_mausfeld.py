"""A-14 Rainer Mausfeld – Rahmen der Sammelstelle (Person, Seine Sicht, Videos, Web, Quellen), angelegt am 03.12.2026.
Wiederholbar: Person, Seine Sicht und Videos werden neu geschrieben, Video-Reiter, Web und Quellen bleiben.
Aufruf aus dem Repo-Hauptordner:  python3 werkzeug/gen/mausfeld/rahmen_mausfeld.py
Andere Quelle zum Testen:  QW_Q=<pfad>/test.html python3 …/rahmen_mausfeld.py
Vorher einmal:  python3 werkzeug/zeichnung_einbauen.py werkzeug/gen/mausfeld/z_mausfeldp.js
„Seine Sicht“ entsteht aus dem roten Faden jedes Videos – nach jedem neuen Video diesen Lauf wiederholen."""
import json, os, re
Q = os.environ.get('QW_Q', 'quelle/gruenwissen.html'); AID = 'mausfeld'; STAND = '03.12.2026'
L = lambda t, u: "[%s](%s)" % (t, u)
KIEL = L("Universität Kiel, Graduiertenschule: Rainer Mausfeld", "https://www.gshdl.uni-kiel.de/the-graduate-school/people/?pid=79")
LEO = L("Leopoldina: Mitgliederverzeichnis", "https://www.leopoldina.org/en/members/member-list/detail/rainer-mausfeld")
WEST = L("Westend Verlag, Vorschau Herbst 2023", "https://westendverlag.de/media/6e/5e/b3/1702551303/Westend-Vorschau-Herbst-2023-Web_(1).pdf")
PERL = L("Perlentaucher: Warum schweigen die Lämmer?", "https://perlentaucher.de/buch/rainer-mausfeld/warum-schweigen-die-laemmer.html")
PEGLAU = L("Andreas Peglau, Rezension November 2018", "https://andreas-peglau-psychoanalyse.de/wp-content/uploads/2018/11/Andreas-Peglau-Kein-Mensch-wird-als-Schaf-geboren.pdf")
ANDRICK = L("Berliner Zeitung, Michael Andrick, 31.08.2025", "https://www.berliner-zeitung.de/article/michael-andrick-warum-wird-dieses-buch-nicht-mehr-diskutiert-2352407")
TUM = L("Abschrift des KenFM-Gesprächs vom 05.08.2016", "https://jobsis.cs.tum.edu/personen/meixner/InterviewKenJebsenMitRainerMausfeld.pdf")

h = open(Q).read(); m = re.search(r'(<script type="application/json" id="daten">)(.*?)(</script>)', h, re.S); d = json.loads(m.group(2)); A = d['autoren']
U = next((x for x in A if x['id'] == AID), None)
if U is None:
    U = {"id": AID, "nr": "A-14", "name": "Prof. Dr. Rainer Mausfeld", "botan": "Wahrnehmungs- und Kognitionsforscher (Universität Kiel, emeritiert), Autor",
         "volksnamen": [], "kurz": "", "steckbrief": [], "reiter": []}
    A.append(U)
U["kurz"] = ("Rainer Mausfeld ist emeritierter Professor für Wahrnehmungs- und Kognitionsforschung in Kiel. Er spricht über Macht, Demokratie, Medien und Meinungslenkung. "
             "Hier gesammelt: seine Gespräche – je Video Überblick, Gespräch, Zeitachse und Abgleich mit Daten.")

fest = {'person', 'sicht', 'folgen', 'web', 'quellen'}
videos = [r for r in U['reiter'] if r['id'] not in fest]
alt = {r['id']: r for r in U['reiter']}

# ---- Person ----
person = {"id": "person", "titel": "Person", "bloecke": [
    {"typ": "text", "text": "**Rainer Mausfeld** (geb. 1949) ist Psychologe und Kognitionsforscher. Er studierte in Bonn und Nijmegen, wurde in Bonn promoviert und habilitiert, lehrte in Mannheim und von 1993 an in Kiel, wo er bis zu seiner Emeritierung den Lehrstuhl für Wahrnehmungs- und Kognitionsforschung innehatte. Seit 2004 ist er Mitglied der Nationalen Akademie der Wissenschaften Leopoldina. Einem breiten Publikum wurde er mit Vorträgen und Büchern zu Macht, Demokratie und Meinungslenkung bekannt, vor allem mit „Warum schweigen die Lämmer?“ (2018)."},
    {"typ": "text", "text": "Dieser Eintrag ist als **Sammelstelle für seine Gespräche** angelegt: Jedes ausgewertete Video bekommt vier Reiter (Überblick, Gespräch, Zeitachse, Abgleich). Was er sagt, steht als „[seine Sicht]“ da; daneben steht, was Daten und Fachstellen dazu sagen, mit Quelle. Die Bewertung bleibt bei dir."},
    {"typ": "illu", "id": "mausfeldp_hirte", "titel": "Skizze: Hirte, Herde und Besitzer – die politische Metapher (Darstellung laut Mausfeld, schematisch)"},
    {"typ": "tabelle", "kopf": ["🧭 Stationen", "Was", "Quelle"], "stapel": True, "zeilen": [
        ["1949", "geboren; Geburtsdatum und -ort hier nicht amtlich belegt ❓", KIEL],
        ["1974–1976", "Mathematische Psychologie an der Universität Nijmegen", KIEL],
        ["1979", "Diplom in Psychologie, Universität Bonn (Nebenfächer Philosophie, Neurophysiologie); kurz wissenschaftlicher Mitarbeiter in Trier", KIEL],
        ["1979–1981", "Abteilungsleiter am Institut für Test- und Begabungsforschung der Studienstiftung des deutschen Volkes", KIEL],
        ["1981–1990", "Assistent und Dozent für Methodenlehre an der Universität Bonn; 1984 Promotion, 1990 Habilitation", KIEL],
        ["1992", "Professor für Experimentelle Psychologie an der Universität Mannheim", KIEL],
        ["ab 1993", "Professor am Institut für Psychologie der Universität Kiel; bis zur Emeritierung Lehrstuhl für Wahrnehmungs- und Kognitionsforschung (Jahr der Emeritierung ❓)", KIEL + " · " + WEST],
        ["1995–1996", "Leiter einer internationalen Forschungsgruppe am Zentrum für interdisziplinäre Forschung (ZiF) in Bielefeld", KIEL],
        ["seit 2004", "Mitglied der Leopoldina, Sektion Psychologie und Kognitionswissenschaften; Forschung zu Farbe, Materialeigenschaften und Grundprinzipien der Wahrnehmung", LEO],
        ["2018", "„Warum schweigen die Lämmer?“, Westend, 304 Seiten", PERL],
        ["2019", "„Angst und Macht“, Westend", WEST],
        ["20.11.2023", "„Hybris und Nemesis“, Westend, rund 320 Seiten", WEST]]},
    {"typ": "illu", "id": "mausfeldp_stationen", "titel": "Skizze: Stationen von Rainer Mausfeld (belegte Jahre)"},
    {"typ": "tabelle", "kopf": ["🗞️ Stimmen zu Person und Werk", "Was gesagt wurde", "Quelle"], "stapel": True, "zeilen": [
        ["Zustimmung", "Der Psychoanalytiker Andreas Peglau stimmt der Gesellschafts- und Medienanalyse in „Warum schweigen die Lämmer?“ weitgehend zu und empfiehlt das Buch „dringend“.", PEGLAU],
        ["Einwand", "Im selben Text widerspricht Peglau dem Menschenbild: Menschen würden nicht „als Schafe geboren“; das Schweigen entstehe vor allem durch autoritäre Erziehung, nicht allein durch Indoktrination.", PEGLAU],
        ["Einwand", "Tanjev Schultz (Süddeutsche Zeitung, 12.11.2018) erkennt die beschriebenen Manipulationen nicht wieder und nennt das Buch „ein Buch für linke Wutbürger“ (laut Perlentaucher).", PERL],
        ["Zustimmung", "Michael Andrick (Berliner Zeitung, 2025) nennt „Hybris und Nemesis“ einen „materialreichen Leitfaden“ zur politischen Aufklärung und fragt, warum es kaum diskutiert werde.", ANDRICK],
        ["Seine Antwort ❓", "Eine Antwort Mausfelds auf diese Einwände wurde nicht gefunden.", "–"]]},
    {"typ": "abschnitt", "titel": "Kurz zusammengefasst", "liste": [
        "Fach: Wahrnehmungs- und Kognitionsforschung – wie das Wahrnehmungssystem aufgebaut ist und Bedeutung zuweist.",
        "Bücher (Auswahl): „Warum schweigen die Lämmer?“ (2018), „Angst und Macht“ (2019), „Hybris und Nemesis“ (2023).",
        "Kerngedanke [seine Sicht]: Macht hat sich in westlichen Demokratien unsichtbar gemacht und wird durch Meinungs- und Angstmanagement gegen demokratische Kontrolle abgeschirmt. Mehr dazu im Reiter „Seine Sicht“.",
        "Mit Ken Jebsen sprach er schon im August 2016 – " + TUM + "."]}]}

# ---- Seine Sicht: aus dem roten Faden jedes Videos ----
def faden(r1):
    for b in r1['bloecke']:
        if b.get('typ') == 'klapp' and 'Faden' in b.get('titel', ''):
            aus = list(b.get('liste') or [])
            for x in b.get('bloecke', []): aus += x.get('liste', [])
            return aus
    return []
erste = [r for r in videos if any(b.get('typ') == 'folge' for b in r['bloecke'])]
sb = [{"typ": "text", "text": "So sieht Rainer Mausfeld die Dinge – in seiner eigenen Logik und ohne Wertung, Video für Video. Was Daten und Fachstellen dazu sagen, steht je Video im Reiter „Abgleich“; dort steht auch der Prüfstand für Staat und Institutionen."}]
for r in erste:
    fo = next(b for b in r['bloecke'] if b['typ'] == 'folge'); li = faden(r)
    if li: sb.append({"typ": "abschnitt", "titel": "🔦 %s (%s)" % (fo.get('kanal', ''), fo.get('datum', '')), "liste": li + ["🔗 Zum Video: {{a:%s-%s|Überblick}} · {{a:%s-%sabgleich|Abgleich}}" % (AID, fo['k'], AID, fo['k'])]})
if len(sb) == 1: sb.append({"typ": "hinweis", "text": "Noch kein Video ausgewertet – dieser Reiter füllt sich beim nächsten Lauf."})
sicht = {"id": "sicht", "titel": "Seine Sicht", "bloecke": sb}
folgen = {"id": "folgen", "titel": "Videos", "bloecke": [
    {"typ": "text", "text": "Alle ausgewerteten Videos mit Rainer Mausfeld. Eine Karte antippen öffnet die Auswertung; oben in der Leiste lässt sich jedes Video auch direkt wählen. Weitere Transkripte kommen hier dazu."},
    {"typ": "folgenkarten"}]}
web = alt.get('web') or {"id": "web", "titel": "Web", "bloecke": [
    {"typ": "text", "text": "Seiten und Videos. Stand: Dezember 2026; YouTube-Titel sind die Originaltitel."},
    {"typ": "tabelle", "kopf": ["🌐 Seite", "Link"], "zeilen": [["Universität Kiel, Graduiertenschule", KIEL], ["Leopoldina", LEO], ["Westend Verlag", WEST]]},
    {"typ": "tabelle", "kopf": ["🎬 Video", "Kanal", "Link"], "zeilen": []}]}
quellen = alt.get('quellen') or {"id": "quellen", "titel": "Quellen", "bloecke": [
    {"typ": "quellen", "eintraege": []},
    {"typ": "text", "text": "Grundlage: Transkripte der Videos (automatische Untertitel) sowie die verlinkten Seiten. Was nicht geprüft werden konnte, ist mit ❓ markiert."}]}
U['reiter'] = [person, sicht, folgen] + videos + [web, quellen]
vt = web['bloecke'][2]['zeilen']; qe = next(b for b in quellen['bloecke'] if b.get('typ') == 'quellen')['eintraege']
for r in erste:
    fo = next(b for b in r['bloecke'] if b['typ'] == 'folge')
    if not any(fo['url'] in z[-1] for z in vt): vt.append([fo['titel'], fo.get('kanal', ''), '[ansehen](%s)' % fo['url']])
    if not any(e[1] == fo['url'] for e in qe): qe.insert(0, ["Video: %s – %s (YouTube)" % (fo['titel'], fo.get('kanal', '')), fo['url']])
for q in (KIEL, LEO, WEST, PERL, PEGLAU, ANDRICK, TUM):
    t, u = re.match(r'\[(.+)\]\((.+)\)$', q).groups()
    if not any(e[1] == u for e in qe): qe.append([t, u])
nv = len(erste)
U['steckbrief'] = [["Geboren", "1949"], ["Beruf", "Psychologe, Kognitionsforscher, Autor"],
    ["Amt", "Professor an der Universität Kiel (emeritiert); Mitglied der Leopoldina (seit 2004)"],
    ["Bücher", "Warum schweigen die Lämmer? (2018), Angst und Macht (2019), Hybris und Nemesis (2023)"],
    ["Kernthemen", "Macht, Demokratie, Medien, Meinungs- und Angstmanagement, Wahrnehmung"],
    ["Ausgewertete Videos", "%d (Stand %s)" % (nv, STAND)]]
h = h[:m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + h[m.end(2):]

# ---- QW_KONFIG: Gruppe, „Was ist neu“ ----
if "ids:['huether','mausfeld']" not in h:
    assert "ids:['huether']" in h
    h = h.replace("ids:['huether']", "ids:['huether','mausfeld']", 1)
kan = [next(b for b in r['bloecke'] if b['typ'] == 'folge').get('kanal', '') for r in erste]
zeile = "  {d:'2026-12-03', t:'Neu: Rainer Mausfeld (A-14)', k:'Eigene Sammelstelle für Gespräche mit dem Kognitionsforscher: %d %s%s, dazu Person, Stationen, Stimmen zum Werk und „Seine Sicht“.', h:'#a-mausfeld', art:'Autor'},\n" % (
    nv, 'Video' if nv == 1 else 'Videos', (' (%s)' % ', '.join(kan)) if kan else '')
i = h.index('<script id="qw-konfig">'); h = re.sub(r"  \{d:'2026-12-03', t:'Neu: Rainer Mausfeld \(A-14\)'[^\n]*\n", '', h)
a = re.search(r"\n(  \{d:'[\d-]+',\s*t:)", h[i:]); p = i + a.start() + 1; h = h[:p] + zeile + h[p:]
open(Q, 'w').write(h); print('A-14 mausfeld:', [r['id'] for r in U['reiter']], '· Videos', nv)
