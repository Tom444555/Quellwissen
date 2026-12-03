"""A-15 KenFM – Rahmen der Sammelstelle für einen Kanal (Kanal, Gespräche, Web, Quellen), angelegt am 03.12.2026.
Ein Kanal, je Video ein Gast; jedes ausgewertete Video bekommt vier Reiter (z. B. senf, senfab, senfzeit, senfabgleich).
Wiederholbar: Kanal und Gespräche werden neu geschrieben, Video-Reiter, Web und Quellen bleiben.
Aufruf aus dem Repo-Hauptordner:  python3 werkzeug/gen/kenfm/rahmen_kenfm.py
Andere Quelle zum Testen:  QW_Q=<pfad>/test.html python3 …/rahmen_kenfm.py
Vorher einmal:  python3 werkzeug/zeichnung_einbauen.py werkzeug/gen/kenfm/z_kenfmp.js
Nach jedem neuen Video (gen_<k>.py) diesen Lauf wiederholen, damit Web, Quellen und „Was ist neu“ nachgezogen werden."""
import json, os, re
Q = os.environ.get('QW_Q', 'quelle/gruenwissen.html'); AID = 'kenfm'; STAND = '03.12.2026'
L = lambda t, u: "[%s](%s)" % (t, u)
TAZ = L("taz, 10.11.2021: Desinformation im Netz", "https://taz.de/Desinformation-im-Netz/!5808930/")
WINF = L("WinFuture, 27.10.2021: Verfahren der Medienaufsicht eingestellt", "https://winfuture.de/news,126044.html")
GEW = L("GEW: Wem nutzt Ken Jebsen? (Unterrichtshinweis zum Podcast „Cui bono“)", "https://www.gew.de/aktuelles/detailseite/wem-nutzt-ken-jebsen")
WIKI = L("Wikipedia (englisch, über Wikiwand): Ken Jebsen", "https://www.wikiwand.com/en/articles/Ken_Jebsen")
EVA = L("evangelisch.de, 24.11.2011: RBB trennt sich von Moderator Ken Jebsen", "https://www.evangelisch.de/inhalte/106961/24-11-2011")

h = open(Q).read(); m = re.search(r'(<script type="application/json" id="daten">)(.*?)(</script>)', h, re.S); d = json.loads(m.group(2)); A = d['autoren']
U = next((x for x in A if x['id'] == AID), None)
if U is None:
    U = {"id": AID, "nr": "A-15", "name": "KenFM", "botan": "Gesprächsreihe von Ken Jebsen (2012–2021, heute Archiv bei apolut)",
         "volksnamen": [], "kurz": "", "steckbrief": [], "reiter": []}
    A.append(U)
U["kurz"] = ("KenFM war das Internet-Portal des Journalisten Ken Jebsen. Hier gesammelt: lange Gespräche aus der Reihe „KenFM im Gespräch“ – "
             "je Video Überblick, Gespräch, Zeitachse und Abgleich mit Daten; der Gast wechselt von Video zu Video.")

fest = {'person', 'folgen', 'web', 'quellen'}
videos = [r for r in U['reiter'] if r['id'] not in fest]
alt = {r['id']: r for r in U['reiter']}
erste = [r for r in videos if any(b.get('typ') == 'folge' for b in r['bloecke'])]
gaeste = [next(b for b in r['bloecke'] if b['typ'] == 'folge').get('gast', '') for r in erste]

# ---- Kanal ----
person = {"id": "person", "titel": "Kanal", "bloecke": [
    {"typ": "text", "text": "**KenFM** war ein Internet-Portal des Journalisten und früheren Radiomoderators **Ken Jebsen**. Es entstand, nachdem der RBB 2011 die Zusammenarbeit für Jebsens Sendung „KenFM“ auf Radio Fritz beendet hatte; ab 2012 baute Jebsen das Portal im Netz auf, finanziert nach eigener Darstellung über Spenden. Zu den Formaten gehörten „KenFM im Gespräch“ (lange Interviews mit wechselnden Gästen) und die Gesprächsrunde „Positionen“. 2021 wurde KenFM eingestellt; die alte Adresse leitet seither zu **apolut** weiter, wo ein Archiv älterer KenFM-Beiträge steht. Unter dem Namen **„KenFM Classics“** erscheinen ältere Gespräche erneut auf YouTube – wer den Kanal betreibt und seit wann, wurde nicht gefunden ❓."},
    {"typ": "text", "text": "Dieser Eintrag ist als **Sammelstelle für die Gespräche** angelegt: Jedes ausgewertete Video bekommt vier Reiter (Überblick, Gespräch, Zeitachse, Abgleich). Was Gast und Gastgeber sagen, steht als „[seine Sicht]“ bzw. „[Gastgeber]“ da; daneben steht, was Daten und Fachstellen dazu sagen, mit Quelle. Die Bewertung bleibt bei dir. Gespräche mit Rainer Mausfeld stehen bei {{a:mausfeld|Rainer Mausfeld (A-14)}}; Ken Jebsen selbst als Gast: {{a:ungeskriptet-jebsen|Ken Jebsen bei {ungeskriptet}}}."},
    {"typ": "illu", "id": "kenfmp_format", "titel": "Skizze: Aufbau eines Gesprächs der Reihe „KenFM im Gespräch“ (schematisch, nach den ausgewerteten Videos)"},
    {"typ": "tabelle", "kopf": ["🧭 Stationen", "Was", "Quelle"], "stapel": True, "zeilen": [
        ["28.04.2001–2011", "Sendung „KenFM“ auf Radio Fritz (RBB), moderiert von Ken Jebsen", WIKI],
        ["23.11.2011", "Der RBB beendet die Zusammenarbeit; er begründet das damit, Jebsen habe Vereinbarungen wiederholt nicht eingehalten", EVA],
        ["ab 2012", "Jebsen baut das Internet-Portal KenFM auf; Aufbau im Lauf des Jahres 2012", TAZ],
        ["um 2015/16", "Formate u. a. „KenFM im Gespräch“, „Positionen“, „The Missing Link“", WIKI],
        ["2016", "im Schnitt rund 100.000 Besucher am Tag", TAZ],
        ["November 2020 oder Januar 2021 ❓", "YouTube sperrt den KenFM-Kanal; als Grund nennt WinFuture einen Verstoß gegen die Covid-19-Richtlinien. Die Quellen nennen verschiedene Monate.", WINF + " · " + TAZ + " · " + GEW],
        ["15.02.2021", "Die Medienanstalt Berlin-Brandenburg (mabb) sieht in vier Beiträgen Anhaltspunkte für einen Verstoß gegen journalistische Sorgfaltspflichten und gibt zwei Wochen zur Prüfung", TAZ],
        ["Juni 2021", "Jebsen kündigt an, ins Ausland zu ziehen; KenFM wird eingestellt", TAZ],
        ["Oktober 2021", "Die mabb stellt das Verfahren ein, weil das Angebot nicht mehr besteht; apolut will sie prüfen", TAZ + " · " + WINF],
        ["2026 ❓", "Wiederveröffentlichung älterer Gespräche unter „KenFM Classics“ (Startdatum nicht gefunden)", "–"]]},
    {"typ": "illu", "id": "kenfmp_stationen", "titel": "Skizze: Stationen von KenFM (belegte Daten)"},
    {"typ": "tabelle", "kopf": ["🗞️ Stimmen zum Kanal", "Was gesagt wurde", "Quelle"], "stapel": True, "zeilen": [
        ["RBB (2011)", "Der Sender setzte die Sendung am 06.11.2011 aus, nachdem Henryk M. Broder eine E-Mail Jebsens an einen Hörer veröffentlicht hatte. Er verteidigte Jebsen zunächst gegen den Antisemitismus-Vorwurf und trennte sich am 23.11.2011 von ihm: Vereinbarungen seien wiederholt nicht eingehalten worden, viele Beiträge entsprächen nicht journalistischen Standards.", EVA],
        ["Ken Jebsen (2011 und später)", "wies den Vorwurf zurück („Ich bin vielleicht irre, aber kein Antisemit“). Die Trennung schildert er als von außen erzwungen – siehe {{a:ungeskriptet-jebsenabgleich|Abgleich im {ungeskriptet}-Gespräch}}.", EVA],
        ["Medienanstalt Berlin-Brandenburg (15.02.2021)", "sah in vier Beiträgen, darunter einem zur Corona-Politik vom 09.09.2020, Anhaltspunkte für Verstöße gegen journalistische Sorgfaltspflichten.", TAZ],
        ["Ken Jebsen (2021)", "veröffentlichte den Schriftwechsel und eine Antwort unter dem Titel „Wenn das Wahrheitsministerium Maulkörbe verteilt“. Sein Anwalt erklärte, die Beiträge seien als Kommentar gekennzeichnet, und reichte Quellenlisten nach; laut Jebsen akzeptierte die mabb das.", TAZ],
        ["YouTube", "sperrte den Kanal; WinFuture nennt als Grund einen Verstoß gegen die Covid-19-Richtlinien.", WINF],
        ["Ken Jebsen (Oktober 2020)", "beklagte zunehmende Zensur; der „digitale Raum“ werde immer enger.", TAZ],
        ["GEW (Hinweis zum bpb-geförderten Podcast „Cui bono“)", "nennt Jebsen eine Figur der Corona-Protestszene, wirft ihm Verschwörungserzählungen und eine Relativierung des Holocaust vor; der frühere Mitarbeiter Pedram Shahyar habe sich deshalb von ihm getrennt.", GEW],
        ["Antwort der Macher auf die GEW-Vorwürfe", "In den geöffneten Quellen nicht gefunden ❓.", "–"]]},
    {"typ": "abschnitt", "titel": "Kurz zusammengefasst", "liste": [
        "Format „KenFM im Gespräch“: lange Gespräche (oft zwei bis drei Stunden), Ken Jebsen als Gastgeber, der Gast wechselt; zu Beginn meist die Lebensgeschichte des Gastes („Erstkontakt“).",
        "Hier ausgewertet: %s." % (", ".join(gaeste) if gaeste else "noch keine Gespräche"),
        "Gespräche mit Rainer Mausfeld: {{a:mausfeld|Rainer Mausfeld (A-14)}}.",
        "❓ Noch offen: Betreiber und Startdatum von „KenFM Classics“, genaues Datum der YouTube-Sperre, Antwort der Macher auf einen Teil der Kritik; weitere Stimmen aus Forschung und Presse (etwa eine Studie der Otto-Brenner-Stiftung von 2015) sind noch nicht an der Originalquelle geprüft."]}]}
folgen = {"id": "folgen", "titel": "Gespräche", "bloecke": [
    {"typ": "text", "text": "Alle ausgewerteten Gespräche aus der Reihe „KenFM im Gespräch“. Eine Karte antippen öffnet die Auswertung; oben in der Leiste lässt sich jedes Gespräch auch direkt wählen. Weitere Transkripte kommen hier dazu."},
    {"typ": "folgenkarten"}]}
web = alt.get('web') or {"id": "web", "titel": "Web", "bloecke": [
    {"typ": "text", "text": "Seiten und Videos. Stand: Dezember 2026; YouTube-Titel sind die Originaltitel."},
    {"typ": "tabelle", "kopf": ["🌐 Seite", "Link"], "zeilen": [["Berichte über Medienaufsicht und Ende von KenFM", TAZ + " · " + WINF], ["Wikipedia (englisch) zu Ken Jebsen", WIKI], ["Bericht zur Trennung vom RBB 2011", EVA]]},
    {"typ": "tabelle", "kopf": ["🎬 Video", "Kanal", "Link"], "zeilen": []}]}
quellen = alt.get('quellen') or {"id": "quellen", "titel": "Quellen", "bloecke": [
    {"typ": "quellen", "eintraege": []},
    {"typ": "text", "text": "Grundlage: Transkripte der Videos (automatische Untertitel) sowie die verlinkten Seiten. Was nicht geprüft werden konnte, ist mit ❓ markiert."}]}
U['reiter'] = [person, folgen] + videos + [web, quellen]
vt = next(b for b in web['bloecke'] if b.get('typ') == 'tabelle' and b['kopf'][0].startswith('🎬'))['zeilen']
qe = next(b for b in quellen['bloecke'] if b.get('typ') == 'quellen')['eintraege']
for r in erste:
    fo = next(b for b in r['bloecke'] if b['typ'] == 'folge')
    if not any(fo['url'] in z[-1] for z in vt): vt.append([fo['titel'], fo.get('kanal', ''), '[ansehen](%s)' % fo['url']])
    if not any(e[1] == fo['url'] for e in qe): qe.insert(0, ["Video: %s – %s (YouTube)" % (fo['titel'], fo.get('kanal', '')), fo['url']])
for q in (TAZ, WINF, GEW, WIKI, EVA):
    t, u = re.match(r'\[(.+)\]\((.+)\)$', q).groups()
    if not any(e[1] == u for e in qe): qe.append([t, u])
nv = len(erste)
U['steckbrief'] = [["Art", "Kanal, Gesprächsreihe (Gast je Video)"], ["Gastgeber", "Ken Jebsen"],
    ["Zeitraum", "Internet-Portal 2012–2021; Radiosendung auf Fritz 2001–2011; danach apolut, Wiederveröffentlichungen als „KenFM Classics“ ❓"],
    ["Formate", "KenFM im Gespräch, Positionen, The Missing Link u. a."],
    ["Ausgewertete Gespräche", "%d (Stand %s)%s" % (nv, STAND, (" – " + ", ".join(gaeste)) if gaeste else "")]]
h = h[:m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + h[m.end(2):]

# ---- QW_KONFIG: Gruppe, „Was ist neu“ ----
if "ids:['ungeskriptet','wikihausen','realtalk','kenfm']" not in h:
    assert "ids:['ungeskriptet','wikihausen','realtalk']" in h
    h = h.replace("ids:['ungeskriptet','wikihausen','realtalk']", "ids:['ungeskriptet','wikihausen','realtalk','kenfm']", 1)
zeile = "  {d:'2026-12-03', t:'Neu: KenFM (A-15)', k:'Eigene Sammelstelle für die Gesprächsreihe von Ken Jebsen: %d %s%s, dazu Kanal, Stationen und Stimmen zum Kanal.', h:'#a-kenfm', art:'Autor'},\n" % (
    nv, 'Gespräch' if nv == 1 else 'Gespräche', (' (%s)' % ', '.join(gaeste)) if gaeste else '')
i = h.index('<script id="qw-konfig">'); h = re.sub(r"  \{d:'2026-12-03', t:'Neu: KenFM \(A-15\)'[^\n]*\n", '', h)
a = re.search(r"\n(  \{d:'[\d-]+',\s*t:)", h[i:]); p = i + a.start() + 1; h = h[:p] + zeile + h[p:]
open(Q, 'w').write(h); print('A-15 kenfm:', [r['id'] for r in U['reiter']], '· Gespräche', nv)
