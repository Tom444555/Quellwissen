"""Hüther-Video „Glücklich und lebendig werden – Sich spüren lernen“ (Kanal PETER SAMUEL JOST, Kürzel jost).
Stand 03.12.2026: neuer Folgen-Aufbau (Überblick mit Themenfeldern, Diagramm-Reitern, Abgleich-Bilanz; Diagramme in den Abschnitten).
Aufruf aus dem Repo-Hauptordner:  python3 werkzeug/gen/huether/gen_jost.py  → schreibt die vier Reiter bei A-13 (huether) vor „web“.
Andere Quelle zum Testen:  QW_Q=<pfad>/test.html python3 …/gen_jost.py"""
import json, os, re, sys
sys.path.insert(0, 'werkzeug')
from bausteine import *

K = "jost"; G = "Jost"; AUTOR = "huether"
Q = os.environ.get('QW_Q', 'quelle/gruenwissen.html')
URL = "https://www.youtube.com/watch?v=3lHqGTo4Hm4"
SCHULTZ = "https://doi.org/10.31887/DCNS.2016.18.1/wschultz"
GHITZA = "https://doi.org/10.1016/j.neubiorev.2009.11.009"
CESA = "https://www.psychologicalscience.org/journals/current-directions/0963721420917687/"
PENG = "https://www.penguin.de/autoren/gerald-huether/181659"
VT = "Video: Gerald Hüther: Glücklich und lebendig werden – Sich spüren lernen | Liebende | Potentialentfaltung – Kanal PETER SAMUEL JOST"
L = lambda t, u: "[%s](%s)" % (t, u)
ABG = "{{a:huether-" + K + "abgleich|Abgleich}}"
UNG = "{{a:huether-ungeskriptet|{ungeskriptet}-Gespräch}}"
SCH = "{{a:huether-schmidt|Gespräch bei Tobias Schmidt}}"
MAT = "{{a:huether-matze|Gespräch bei Hotel Matze}}"
SCHA = "{{a:huether-schmidtabgleich|Abgleich im Schmidt-Gespräch}}"
MATA = "{{a:huether-matzeabgleich|Abgleich im Matze-Gespräch}}"

VITA = "https://www.handwerk.de/sites/default/files/2022-06/Gerald%20H%C3%BCther_Kurzvita.pdf"
LIZ = "https://www.l-iz.de/bildung/buecher/2022/09/wir-informieren-uns-zu-tode-warum-wir-so-beduerftig-sind-und-in-informationsfluten-ersaufen-472985"
BALD = "https://doi.org/10.1126/science.221.4607.277"
SYN = "https://bionumbers.hms.harvard.edu/bionumber.aspx?id=112055"
IBIS = "https://doi.org/10.1038/nature12939"
GUESS = "https://doi.org/10.1126/science.abp9364"
DNR = "https://leibniz-hbi.de/en/hbi-news/pressinfo/german-findings-of-the-reuters-institute-digital-news-report-2025/"
DNR24 = "https://epub.sub.uni-hamburg.de/epub/volltexte/2025/185981/pdf/Arbeitspapiere_des_Hans_Bredow_Instituts_72.pdf"
IKT = "https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Einkommen-Konsum-Lebensbedingungen/IT-Nutzung/Tabellen/zeitvergleich-computernutzung-ikt.html"
ARN = "https://doi.org/10.1038/nrn2648"
KOSH = "https://pmc.ncbi.nlm.nih.gov/articles/PMC5843669/"
HUB = "https://doi.org/10.1038/nature22336"
DARW = "https://darwin-online.org.uk/Variorum/1859/1859-60-s.html"
ZD = "https://www.bundesregierung.de/resource/blob/2065474/412978/69fdcaf2e96f095b3d2afb4c9abca97d/2012-08-28-expertendialog-bericht-kurzf-data.pdf?download=1"
IAB = "https://doku.iab.de/kurzber/2024/kb2024-05.pdf"
UEFA = "https://www.uefa.com/uefaeuro/news/newsid=2385682.html"
RAAM = "https://www.tour-magazin.de/event/jedermann-rennen/deutsches-team-gewinnt-beim-raam/"
ROSA = "https://www.uni-erfurt.de/fileadmin/fakultaet/max-weber-kolleg/00_Neue_Struktur/02_Personenseiten/00_Direktorium/Rosa/CV_Rosa_07_2025.pdf"

# ---------- Abgleich-Punkte (g deckt sich · t teils · u Unterschied · o offen) ----------
P = [
 dict(th="info", f="0:03", st="g", a="[Gastgeber] Das neueste Buch „Wir informieren uns zu Tode“ hat Hüther mit dem Journalisten Robert Burdy geschrieben.",
      s="Stimmt. Das Buch erschien 2022 im Herder Verlag; Robert Burdy ist Journalist aus Leipzig. In den Untertiteln steht der Name als „Burdi“.",
      q=L("Leipziger Internet Zeitung, 23.09.2022", LIZ)),
 dict(th="info", f="0:04", st="g", a="Erstmals in der Menschheitsgeschichte gibt es ein globales Kommunikationssystem, über das jeder allen etwas mitteilen kann.",
      s="Die Verbreitung ist belegt: In Deutschland nutzten 2010 75 % der Menschen ab 10 Jahren das Internet, 2020 waren es 90 % (Destatis, jeweils erstes Quartal). Weltweite Zahlen wurden hier nicht geprüft.",
      q=L("Destatis, Computer- und Internetnutzung 2010–2020", IKT)),
 dict(th="info", f="0:06", st="t", top=1, a="Bäume geben bei Fraß Duftstoffe ab; benachbarte Pflanzen riechen das und bilden ebenfalls Bitterstoffe.",
      s="Ein Versuch von 1983 zeigt einen solchen Ablauf: Nach dem Einreißen von Blättern bildeten Pappeln und Ahorne mehr Phenole und Gerbstoffe – und unbeschädigte Nachbarpflanzen in derselben Kammer ebenfalls, beim Ahorn binnen 36 Stunden. Die Forscher vermuten ein Signal über die Luft („may“). Ob die Nachbarn dadurch tatsächlich weniger gefressen werden, maß der Versuch nicht.",
      q=L("Baldwin und Schultz 1983, Science", BALD)),
 dict(th="info", f="0:07", st="u", top=1, a="Eine Nervenzelle vorn im Kortex bekomme Signale von drei anderen; kämen 500, schalte sie ab.",
      s="Nach einer Zählung im menschlichen Neokortex hat jede Nervenzelle im Mittel rund 7.000 synaptische Verbindungen. Hüthers Zahlen sind als Bild für Überlastung gemeint; als Messwerte passen sie nicht zu diesen Daten.",
      q=L("BioNumbers, nach Pakkenberg u. a. 2003", SYN)),
 dict(th="info", f="0:24", st="t", top=1, a="[Gastgeber] Algorithmen servieren vor allem Beiträge, die der eigenen Meinung entsprechen, und ziehen so mit dem Gehirn an einem Strang; es bilden sich Blasen.",
      s="Ein großer Versuch mit Facebook- und Instagram-Nutzern (US-Wahl 2020) ersetzte den Algorithmus durch eine zeitliche Reihenfolge: Die Nutzer verbrachten weniger Zeit auf den Plattformen und sahen auf Facebook mehr Inhalte gemäßigter Freunde und Quellen. Ihre politische Polarisierung änderte sich in drei Monaten aber nicht messbar. Dass Menschen Gleichgesinntes bevorzugen, prüft der Versuch nicht.",
      q=L("Guess u. a. 2023, Science", GUESS)),
 dict(th="info", f="0:59", st="t", top=1, a="Viele Menschen müssten sich gegenwärtig fast zwanghaft über alles informieren [seine Sicht].",
      s="Für Deutschland zeigt der Digital News Report 2025: 55 % der erwachsenen Internetnutzer sind äußerst oder sehr an Nachrichten interessiert, zugleich meiden 71 % Nachrichten zumindest gelegentlich (2024: 69 %). 39 % der Vermeider nennen zu viel Kriegsberichterstattung und Erschöpfung durch die Menge. Eine Messgröße für zwanghaftes Informieren enthält die Befragung nicht ❓.",
      q=L("Leibniz-Institut für Medienforschung, 17.06.2025", DNR)),
 dict(th="hirn", f="0:18", st="t", a="Das allgemeinste Prinzip, nach dem das Gehirn arbeitet und sich organisiert, heißt Energie sparen.",
      s="Schon im " + SCHA + " geprüft: Belegt ist der hohe Energiebedarf (rund 2 % des Körpergewichts, rund 20 % des Ruheumsatzes). Dass Energiesparen das ordnende Prinzip ist, ist Hüthers Modell.",
      q=SCHA),
 dict(th="hirn", f="0:18", st="t", a="Kraniche fliegen versetzt, weil sie so den Aufwind des Vordermanns nutzen und Energie sparen.",
      s="Für Waldrappe ist das gemessen: Im V-Flug nehmen die Vögel aerodynamisch günstige Plätze ein und schlagen im Takt, um den Aufwind des Vorderen zu nutzen. Kraniche selbst untersucht die Studie nicht.",
      q=L("Portugal u. a. 2014, Nature", IBIS)),
 dict(th="hirn", f="0:21", st="t", a="Gelingt eine Lösung, schüttet das Belohnungszentrum im Mittelhirn neuroplastische Botenstoffe aus, die wie Dünger für neue Verknüpfungen wirken.",
      s="Laut Übersichtsarbeit (Schultz 2016) melden die meisten Dopamin-Nervenzellen im Mittelhirn eine Belohnung, die besser ausfällt als erwartet; das ist grundlegend für Lernen und wirkt auf die Plastizität der Nervenzellen. Wachstumsfaktoren wie BDNF sind auch bei Erwachsenen wichtig für Lernen und synaptische Plastizität (Ghitza u. a. 2010). Dass diese Stoffe gerade beim Gelingen einer Lösung frei werden, untersuchen die Arbeiten nicht eigens ❓; „Dünger“ ist Hüthers Bild [seine Sicht].",
      q=L("Schultz, Dialogues in Clinical Neuroscience 2016", SCHULTZ) + " · " + L("Ghitza u. a., Neurosci Biobehav Rev 2010", GHITZA)),
 dict(th="objekt", f="0:12", st="t", a="Jeder kommt mit zwei Grundbedürfnissen zur Welt: dazugehören und verbunden sein – und Autonomie und eigene Gestaltung.",
      s="Schon im " + MATA + " geprüft: Die Selbstbestimmungstheorie von Ryan und Deci nennt drei angeborene psychologische Bedürfnisse – Verbundenheit, Autonomie und Kompetenz.",
      q=MATA),
 dict(th="objekt", f="0:16", st="t", a="Hüther ist vor vielen Jahren aus der DDR „abgehauen“ und in den Westen gekommen.",
      s="Die Kurzvita nennt Studium, Forschungsstudium und Promotion an der Universität Leipzig, danach die Habilitation in Göttingen und Forschung am Max-Planck-Institut für experimentelle Medizin (ab 1979). Wann und wie er die DDR verließ, steht dort nicht ❓.",
      q=L("Kurzvita Gerald Hüther", VITA)),
 dict(th="objekt", f="0:46", st="g", a="Kant: Aufklärung ist der Ausweg aus der selbstverschuldeten Unmündigkeit – es geht um den Mut, sich seines Verstandes zu bedienen.",
      s="Stimmt; der Wortlaut des Aufsatzes von 1784 ist im " + SCHA + " belegt.",
      q=SCHA),
 dict(th="angst", f="0:57", st="g", top=1, a="Angst lähmt das Denken: Das Frontalhirn fällt aus, man kann keine Handlung mehr planen und keinen Impuls mehr kontrollieren.",
      s="Eine Übersichtsarbeit beschreibt genau das: Schon leichter, akuter und unkontrollierbarer Stress kann die Fähigkeiten des präfrontalen Kortex schnell und stark mindern; länger anhaltender Stress verändert dort die Nervenfortsätze.",
      q=L("Arnsten 2009, Nature Reviews Neuroscience", ARN)),
 dict(th="angst", f="0:58", st="t", a="Kommt auch das Kindheitsmuster durcheinander, übernehme der Hirnstamm – das „Reptilienhirn“ mit Angriff, Flucht oder Erstarrung.",
      s="Ein Fachartikel (Cesario u. a., Current Directions in Psychological Science 2020) beschreibt die Vorstellung, neuere Hirnteile hätten sich schichtweise über ältere gelegt und neue Funktionen hinzugefügt, als unter Neurobiologen seit Langem verworfen; sie widerspreche der übereinstimmenden Sicht der Forschung zur Evolution des Nervensystems. Die Rolle des Hirnstamms bei Angriff, Flucht oder Erstarrung wurde hier nicht eigens geprüft ❓.",
      q=L("Cesario u. a., Current Directions in Psychological Science 2020", CESA)),
 dict(th="angst", f="1:10", st="o", a="Möglicherweise ist die Liebe stärker als jede Form von Angst – das eigentliche Gegenmittel.",
      s="❓ Hüther stellt das selbst als offene Vermutung vor („muss man sich noch genauer vor Augen halten“). Eine Studie dazu wurde nicht gesucht [seine Sicht].",
      q="–"),
 dict(th="gesch", f="1:14", st="u", top=1, a="Eine ältere Äffin wusch in einer Kolonie dreckige Kartoffeln im Fluss; nach drei Tagen tat es die ganze Horde – über Generationen.",
      s="Gemeint sind wohl die Japanmakaken auf Koshima: 1953 begann dort ein eineinhalb Jahre altes Jungweibchen namens Imo, Süßkartoffeln im Bach zu waschen, später im Meer. Das Verhalten breitete sich zuerst unter Gleichaltrigen aus, dann zu Müttern und älteren Geschwistern, dann zu Erwachsenen. Dass es als Tradition weitergegeben wird, ist belegt; eine Dauer von drei Tagen nennt die Übersicht nicht.",
      q=L("Schofield u. a. 2018, Primates", KOSH)),
 dict(th="gesch", f="1:15", st="t", a="Nimmt man 100.000 Jahre Menschheitsgeschichte, lebten die Menschen 90 % davon umherziehend als Jäger und Sammler.",
      s="Die ältesten bekannten Funde des Homo sapiens (Jebel Irhoud, Marokko) sind rund 315.000 Jahre alt (± 34.000). Die Zeit als Jäger und Sammler war also eher länger. Den Beginn der Sesshaftwerdung („vor 10.000 Jahren“) hat dieser Abgleich nicht eigens geprüft ❓.",
      q=L("Hublin u. a. 2017, Nature", HUB)),
 dict(th="gesch", f="1:31", st="u", top=1, a="Darwin sprach nur davon, dass sich die besser Angepassten durchsetzen; der „Kampf ums Dasein“ sei erst viel später daraus gemacht worden.",
      s="Darwin verwendete den Ausdruck selbst: Kapitel III der „Entstehung der Arten“ (1859) heißt „Struggle for Existence“, Kampf ums Dasein. Dass andere seine Theorie später zur Rechtfertigung von Wettbewerb in Wirtschaft und Gesellschaft nutzten, wurde hier nicht eigens geprüft ❓.",
      q=L("Darwin 1859, darwin-online", DARW)),
 dict(th="schule", f="1:23", st="t", a="Bei Merkels Zukunftsdialog war Hüther im Teil „Zukunft des Lernens“ einer von sechs Kernexperten.",
      s="Der Bericht des Expertendialogs der Bundeskanzlerin (Mai 2011 bis Mai 2012, 134 Fachleute) führt Hüther im Expertenverzeichnis. Jede Arbeitsgruppe hatte mindestens sechs Mitglieder und wurde von einem Kernexperten geleitet. Welcher Gruppe Hüther angehörte und ob er Kernexperte war, steht im geöffneten Teil nicht ❓.",
      q=L("Bundesregierung, Bericht Expertendialog 2012", ZD)),
 dict(th="schule", f="1:26", st="t", top=1, a="Automatisierung, Roboter und KI ersetzen einfache Tätigkeiten; gebraucht werden Menschen, die mitdenken.",
      s="Das IAB zählt immer mehr Beschäftigte in Berufen, deren Tätigkeiten zu über 70 % ersetzbar wären: 15 % (2013), 38 % (2022). Helferberufe haben weiter den höchsten Anteil ersetzbarer Tätigkeiten (57 %), am stärksten stieg er 2019–2022 aber bei Expertenberufen (um fast 10 Punkte auf rund 36 %).",
      q=L("IAB-Kurzbericht 5/2024", IAB)),
 dict(th="akad", f="1:43", st="g", a="Island tauchte bei einer Europameisterschaft plötzlich auf wie Phönix aus der Asche; Griechenland war auch so eine Mannschaft.",
      s="Stimmt. Island kam 2016 als Turnierneuling bis ins Viertelfinale und schlug im Achtelfinale England. Griechenland wurde 2004 als Außenseiter Europameister (1:0 im Finale gegen Portugal).",
      q=L("UEFA, größte EM-Überraschungen", UEFA)),
 dict(th="akad", f="1:43", st="u", a="Ein von der Akademie begleitetes Rennrad-Team aus Thüringen fuhr das Race Across America über 6.000 km und gewann mit rund 5 Stunden Vorsprung vor US-Profis.",
      s="Die Strecke ist kürzer: rund 5.000 km. 2013 gewann ein deutsches Viererteam („4Athletes“) mit 1 Std. 27 Min. Vorsprung vor einem englischen Team. Ob es das von Hüther gemeinte Team ist, war nicht zu klären ❓.",
      q=L("Tour-Magazin, 26.06.2013", RAAM)),
 dict(th="r", f="0:03", st="t", a="[Gastgeber] Hüther dürfte schon über 30 Bücher veröffentlicht haben, darunter einige Spiegel-Bestseller.",
      s="Die Autorenseite des Verlags Penguin Random House (abgerufen 12/2026) nennt Hüther „Autor mehrerer Bestseller“, ohne Gesamtzahl der Bücher und ohne Hinweis auf die Spiegel-Liste. Die Kurzvita nennt „zahlreiche“ populärwissenschaftliche Darstellungen. Die Zahl „über 30“ bleibt ungeprüft ❓.",
      q=L("Penguin Random House: Autorenseite Gerald Hüther", PENG) + " · " + L("Kurzvita Gerald Hüther", VITA)),
]
_RF = ["info", "objekt", "hirn", "angst", "gesch", "schule", "akad", "r"]
P.sort(key=lambda p: (_RF.index(p["th"]), int(p["f"].split(":")[0]) * 60 + int(p["f"].split(":")[1])))
zaehl = lambda th: {k: sum(1 for p in P if p["th"] == th and p["st"] == k) for k in "gtuo"}

# ---------- Diagramme ----------
synapsen = {"typ": "groessen", "titel": "🧠 Eingänge einer Nervenzelle", "einheit": "Verbindungen", "log": True,
    "zeilen": [
     {"n": "„Inputs“ einer Kortex-Zelle laut Hüther", "w": 3, "wt": "3", "art": "a", "u": "Bild für den Normalfall [0:07]"},
     {"n": "„auf einmal 500“ laut Hüther", "w": 500, "wt": "500", "art": "a", "u": "Bild für Überlastung [0:07]"},
     {"n": "Synaptische Verbindungen je Nervenzelle im Neokortex (Mittel)", "w": 7000, "wt": "rund 7.000", "art": "b"}],
    "quelle": L("BioNumbers, nach Pakkenberg u. a. 2003", SYN),
    "hinweis": "Logarithmische Achse. Hüthers Zahlen sind ein Gleichnis für die Informationsflut, keine Messwerte."}
nachr = {"typ": "groessen", "titel": "📰 Nachrichten in Deutschland 2025", "einheit": "%",
    "zeilen": [
     {"n": "äußerst oder sehr an Nachrichten interessiert", "w": 55, "wt": "55 %", "art": "b", "u": "2024 ebenfalls 55 %"},
     {"n": "meiden Nachrichten zumindest gelegentlich", "w": 71, "wt": "71 %", "art": "b", "u": "2024: 69 %"},
     {"n": "der Vermeider: zu viel Krieg, erschöpft von der Menge", "w": 39, "wt": "39 %", "art": "b"}],
    "quelle": L("Leibniz-Institut für Medienforschung, Digital News Report 2025", DNR),
    "hinweis": "Erwachsene Internetnutzer in Deutschland, Online-Befragung. Hüther: Viele informieren sich „fast zwanghaft“ [0:59]."}
zeitraum = {"typ": "groessen", "titel": "🦴 Wie lange gibt es uns?", "einheit": "Jahre",
    "zeilen": [
     {"n": "seit der Sesshaftwerdung (laut Hüther)", "w": 10000, "wt": "10.000", "art": "a", "u": "[1:12], [1:17]"},
     {"n": "betrachtete Menschheitsgeschichte (laut Hüther)", "w": 100000, "wt": "100.000", "art": "a", "u": "davon 90 % als Jäger und Sammler [1:15]"},
     {"n": "älteste Funde des Homo sapiens (Jebel Irhoud)", "w": 315000, "wt": "rund 315.000", "art": "b", "u": "± 34.000 Jahre"}],
    "quelle": L("Hublin u. a. 2017, Nature", HUB),
    "hinweis": "Der Beginn der Sesshaftwerdung wurde hier nicht eigens geprüft ❓."}
iab = {"typ": "groessen", "titel": "🤖 Ersetzbare Tätigkeiten", "einheit": "%",
    "zeilen": [
     {"n": "Beschäftigte in Berufen mit hohem Ersetzbarkeits-Potenzial 2013", "w": 15, "wt": "15 %", "art": "b"},
     {"n": "… 2016", "w": 25, "wt": "25 %", "art": "b"},
     {"n": "… 2019", "w": 34, "wt": "34 %", "art": "b"},
     {"n": "… 2022", "w": 38, "wt": "38 %", "art": "b", "u": "über 70 % der Tätigkeiten könnten Computer oder Maschinen übernehmen"}],
    "quelle": L("IAB-Kurzbericht 5/2024", IAB),
    "hinweis": "Gemessen wird, was technisch ersetzbar wäre – nicht, was tatsächlich ersetzt wird. Bezug: [1:26]."}
raam = {"typ": "groessen", "titel": "🚴 Race Across America", "einheit": "km",
    "zeilen": [
     {"n": "Streckenlänge laut Hüther", "w": 6000, "wt": "6.000 km", "art": "a", "u": "[1:43], [1:44]"},
     {"n": "Streckenlänge laut Tour-Magazin (2013)", "w": 5000, "wt": "rund 5.000 km", "art": "b"}],
    "quelle": L("Tour-Magazin, 26.06.2013", RAAM),
    "hinweis": "Welches Team Hüther meint und in welchem Jahr es fuhr, war nicht zu klären ❓."}
internet = {"typ": "kurs", "id": "huether-" + K + "-internet", "titel": "📈 Internetnutzung in Deutschland (%)",
    "reihen": [{"name": "Personen ab 10 Jahren, die im ersten Quartal das Internet nutzten", "kurz": "Internetnutzung", "einheit": "%", "dez": 0, "hoeherGut": None,
                "punkte": [[2010, 75], [2011, 76], [2012, 77], [2013, 79], [2014, 80], [2015, 82], [2016, 84], [2017, 84], [2018, 87], [2019, 88], [2020, 90]]}],
    "hoeherGut": None, "vergleich": False,
    "quelle": L("Destatis, IKT-Erhebung, Zeitvergleich (Stand 11.08.2020)", IKT) + " – abgerufen 03.12.2026",
    "hinweis": "Bezug zum Gespräch [0:04]: „erstmals ein globales Kommunikationssystem“. Die geöffnete Tabelle endet 2020; neuere Werte wurden hier nicht übernommen."}

# ---------- Reiter 1: Überblick ----------
NAB = 27
kopf = {"typ": "folge", "k": K, "kompakt": True, "art": "Gespräch", "kanal": "PETER SAMUEL JOST",
    "titel": "Glücklich und lebendig werden – Sich spüren lernen | Liebende | Potentialentfaltung", "gast": "Gerald Hüther",
    "rolle": "Neurobiologe, Autor, Vorstand der Akademie für Potentialentfaltung – im Gespräch mit Peter Samuel Jost ❓",
    "datum": "2022 oder später ❓", "dauer": "1 Std. 48 Min.", "url": URL,
    "thema": "Warum wir in Informationsfluten ersaufen, wie das Gehirn Notlösungen speichert, was Würde, Angst und Liebe damit zu tun haben – und warum Hüther auf Gemeinschaften mit einem gemeinsamen Anliegen setzt.",
    "kacheln": [["7", "Themen"], [str(len(P)), "Abgleich-Punkte"], ["6", "Diagramme"], [str(NAB), "Abschnitte"]],
    "wege": [[K + "ab", "📖", "Gespräch", "%d Abschnitte zum Aufklappen" % NAB], [K + "zeit", "🗓", "Zeitachse", "Ereignisse, Personen, Studien, Begriffe, Zahlen"], [K + "abgleich", "⚖️", "Abgleich", "alle Punkte, Diagramme, Prüfstand"]]}

kurz = abs_("⚡ In 30 Sekunden", [
    "**Informationsflut:** Wer ständig sendet oder aufsaugt, sei bedürftig – ihm fehle Verbundenheit; mehr Kontrolle helfe nicht [seine Sicht].",
    "**Gehirn:** Es sucht den energiesparendsten Zustand und speichert jede Lösung, auch Notlösungen wie Angeberei, Rückzug oder Sündenböcke [seine Sicht].",
    "**Ausweg:** Würde (sich und andere nicht zum Objekt machen), ein Anliegen statt eines Ziels, Liebe statt Angst, Gemeinschaften mit gemeinsamem Anliegen.",
    "**Abgleich:** Pflanzensignale, Stress im Frontalhirn und Islands EM sind belegt; die Kartoffel-Affen, 3 statt 7.000 Nervenverbindungen und Darwins „Kampf ums Dasein“ sehen anders aus."])

TH = [{"k": "info", "n": "Informationsflut"}, {"k": "objekt", "n": "Objekt, Würde, Verwicklung"}, {"k": "hirn", "n": "Gehirn und Lösungen"},
      {"k": "angst", "n": "Angst, Gefühle, Liebe"}, {"k": "gesch", "n": "Menschheit und Evolution"}, {"k": "schule", "n": "Schule und Wirtschaft"},
      {"k": "akad", "n": "Akademie und Gemeinschaft"}, {"k": "r", "n": "Einstieg und Schluss"}]

def A(titel, von, bis, th, liste, dazu=None):
    liste = [re.sub(r"\s*\[\d:\d\d(?:–\d:\d\d)?\](?=[.!?]?$)", "", liste[0])] + liste[1:]   # Kopfzeile bekommt den Sprung von selbst
    b = {"typ": "abschnitt", "titel": "%s [%s–%s]" % (titel, von, bis), "th": th, "liste": liste}
    if dazu: b["dazu"] = dazu
    return b

AB = [
 A("🎬 Vorschau, Begrüßung und Bücher als Nebenprodukt", "0:00", "0:03", "r", [
    "Das Video beginnt mit einem Ausschnitt: Viele Menschen funktionierten nur noch im Hamsterrad; Entdeckerfreude, Gestaltungslust, Sinnlichkeit seien unterdrückt.",
    "📌 Der Gastgeber begrüßt „Herrn Professor Hüther“ in den Räumen der Akademie für Potentialentfaltung und nennt ihn einen der bekanntesten Hirnforscher im deutschsprachigen Raum [0:00].",
    "📌 Hüther: Bücher schreibe er vor allem für sich, um sich über einen Sachverhalt Klarheit zu verschaffen; das Buch sei ein Nebenprodukt, Erfolg komme ohne Druck [0:01–0:03].",
    "📌 **Gastgeber:** Hüther dürfte „über 30 Bücher“ veröffentlicht haben, darunter Spiegel-Bestseller [0:03]. ❓ im " + ABG + " offen.",
    "❓ Der Name des Gastgebers fällt im Transkript nicht; der Kanal heißt PETER SAMUEL JOST."]),
 A("📚 Das Buch und das globale Nervensystem", "0:03", "0:06", "info", [
    "Ausgangspunkt ist das Buch „Wir informieren uns zu Tode“, das Hüther mit dem Journalisten Robert Burdy geschrieben hat (Untertitel: „Burdi“).",
    "📌 **Frage des Gastgebers:** Warum ist ständige Verfügbarkeit von Information nicht nur Segen, sondern auch Fluch? [0:03–0:04]",
    "📌 Hüther vergleicht die Menschheit mit einem Organismus: Der Warenverkehr sei der Kreislauf, das Internet erstmals ein globales Kommunikationssystem – „grandios“ [0:04–0:05].",
    "📌 Früher verbreiteten Massenmedien Botschaften; heute könne jeder allen etwas mitteilen und bekomme von allen Nachrichten [0:05–0:06].",
    "📚 [Ergänzung] Das Buch erschien 2022 bei Herder. Zur Verbreitung des Internets in Deutschland (75 % 2010, 90 % 2020): Verlaufsdiagramm im " + ABG + "."]),
 A("🌳 Duftende Bäume und die überlastete Nervenzelle", "0:06", "0:09", "info", [
    "Alles Lebendige brauche Austausch von Information – Nervenzellen ebenso wie Bäume, die bei Fraß Duftstoffe abgeben, worauf Nachbarn Bitterstoffe bilden [seine Darstellung].",
    "📌 Bekäme eine Nervenzelle im Kortex statt von drei Inputs auf einmal Signale von 500, schalte sie ab; geschehe das massenhaft, „lande ich in der Psychiatrie“ [0:07–0:08].",
    "📌 Würden Pflanzen hunderte verschiedene Duftstoffe abgeben, könne keine mehr etwas herausriechen; die Information sei „dahin“ [0:08–0:09].",
    "💬 „Wenn man sich gegenseitig über nichts mehr informieren kann, zerfällt das ganze Gebilde.“ [0:09]",
    "🔗 Pflanzenversuch von 1983 und rund 7.000 Verbindungen je Nervenzelle: " + ABG + "."], [synapsen]),
 A("🤳 Kompass statt Kontrolle – Bedürftigkeit und Angeberei", "0:09", "0:15", "objekt", [
    "Der Reflex auf die Informationsflut sei hierzulande „mehr Kontrolle“ – für Hüther nutzlos. Entscheidend sei die Frage, warum jemand den Drang hat, ständig etwas zu verbreiten [seine Sicht].",
    "📌 **Gastgeber:** Das Buch nenne als Kompass ein Bild von sich selbst, eine Vorstellung von Würde [0:09–0:10].",
    "📌 Hinter dem Drang stehe Bedürftigkeit: der Wunsch nach Beachtung, letztlich das Grundbedürfnis dazuzugehören; neun Monate im Mutterleib sei man total verbunden gewesen [0:11–0:12].",
    "📌 Kinder spürten mit 3, 4, 5 Jahren, dass sie zum Objekt fremder Vorstellungen, Bewertungen und Belehrungen gemacht würden – das tue weh; man sehe es den Eltern an der Mimik an [0:12–0:13].",
    "📌 Ersatzlösung Angeberei: Wer als Klugscheißer Anerkennung bekomme, mache mit 30, 40, 50 noch so weiter – heute mit Selfies [0:13–0:15].",
    "🔗 Zwei Grundbedürfnisse: schon im " + MATA + " eingeordnet."]),
 A("🧽 Informationsschwämme – und Hüthers Weg aus der DDR", "0:15", "0:17", "objekt", [
    "Neben den Sendern gebe es die „Schwämme“, die alles aufsaugen, um mitreden zu können – Menschen, die sich in ihrer Gemeinschaft nicht sicher fühlen [seine Sicht].",
    "📌 Hüther erzählt: Er sei vor vielen Jahren aus der DDR „abgehauen“; unter Studenten und jungen Wissenschaftlern im Westen habe er nicht mitreden können – es ging um Urlaub, Geräte, Länder [0:16].",
    "📌 Wer sich so ausgeschlossen fühle, schaue dauernd nach Neuem, um es parat zu haben [0:16–0:17].",
    "🔗 Was die Kurzvita zu Leipzig und Göttingen sagt: " + ABG + "."]),
 A("🦢 Energiesparen: Ameisen, Kraniche, Kohärenz", "0:17", "0:20", "hirn", [
    "Lange habe man das Gehirn in seine Teile zerlegt (Amygdala, Hippocampus, Thalamus); jetzt erkenne man allgemeine Prinzipien – das allgemeinste heiße Energie sparen [seine Sicht].",
    "📌 Das gelte für alles Lebendige: Ameisenhaufen seien energiesparend gebaut, Kraniche flögen versetzt, um den Aufwind des Vordermanns zu nutzen [0:18].",
    "📌 Selbstorganisation suche einen Zustand mit möglichst wenig Energieverbrauch – Hüther nennt ihn **Kohärenz** [0:18–0:19].",
    "📌 Deshalb hätten Menschen nicht gern Probleme und lenkten sich lieber ab, am liebsten auf dem Sofa [0:19].",
    "🔗 V-Flug bei Waldrappen gemessen; Energiebedarf des Gehirns im " + SCHA + "."]),
 A("🍾 Jede Lösung ist recht – vom Schnaps bis zum „Dünger“", "0:20", "0:24", "hirn", [
    "Dem Gehirn sei egal, ob eine Lösung gut oder schlecht ist – Hauptsache, der Energieaufwand sinkt [seine Sicht].",
    "📌 Beispiel: Wer ein Problem mit dem Chef hat, greife vielleicht zur Schnapsflasche – dann sei das Gehirn wieder „kohärent“ [0:20–0:21].",
    "📌 Gelinge der Übergang, werde im Belohnungszentrum des Mittelhirns etwas ausgeschüttet, das neue Verknüpfungen wie Dünger fördere [0:21–0:22].",
    "💬 Was hängen bleibt, ist „nicht das Problem …, sondern die Lösung, die Sie finden“. [0:22]",
    "📌 Ein nicht gestilltes Grundbedürfnis sei die größte Inkohärenz, wie Hunger und Durst; ein Schüler in dieser Lage werfe eher dem Lehrer eine Flasche an den Kopf, als Englisch zu lernen [0:23–0:24].",
    "❓ Botenstoffe und „Dünger“ bleiben offen – wie schon im " + SCHA + "."]),
 A("🫧 Algorithmen, Sündenböcke und Blasen", "0:24", "0:28", "info", [
    "**Gastgeber:** Digitale Medien servierten vor allem Beiträge, die der eigenen Meinung entsprechen – arbeiten Algorithmen und Gehirn da zusammen?",
    "📌 Hüther: Wer Unruhe spürt, suche einen Grund – in einer bayerischen Gegend etwa „die Ausländer“, früher „die Zugezogenen“; wer dagegen etwas tut, bringe sein Gehirn wieder zur Ruhe [0:24–0:26].",
    "📌 Das Gehirn entscheide sich eher für Klarheit und Ruhe als für die Wahrheit; Gleichgesinnte zu finden fühle sich gut an – so bildeten sich Blasen [0:26–0:27].",
    "📌 Er warnt, solche Leute als „Schwurbler“ oder „Querdenker“ abzutun: Dieselben Blasen gebe es im politischen Berlin; jede Partei sei eine Versammlung Gleichgesinnter [0:27–0:28].",
    "🔗 Was ein großer Versuch mit Facebook- und Instagram-Feeds fand: " + ABG + "."]),
 A("🎭 Andere zum Objekt machen – oder sich selbst", "0:28", "0:32", "objekt", [
    "Wer zum Objekt gemacht wird, finde schnell eine von zwei Lösungen: es mit anderen genauso machen – oder sich selbst zum Objekt machen [seine Sicht].",
    "📌 Die einen übernähmen schon im Kindergarten die Führung und würden später Führungskräfte („blöde Mama“) [0:29–0:30].",
    "📌 Die anderen sagten „ich bin blöd“: Hüther schildert, wie ein Lehrer „Hüther, das war wieder nichts, Fünf“ sagt – mit dem Satz „ich kann kein Mathe, meine Mutter auch nicht“ tue das nicht mehr weh [0:30–0:31].",
    "📌 Beide hätten es nicht gut; als Beispiel für den Kommandeur, der ständig aufpassen müsse, nennt Hüther Donald Trump [0:31–0:32]."]),
 A("🔒 Unterdrückte Bedürfnisse, bequeme Untertanen", "0:32", "0:35", "objekt", [
    "Wer sich so verwickelt hat, müsse seine Grundbedürfnisse unterdrücken; im Gehirn würden hemmende Vernetzungen darüber gebaut [seine Sicht].",
    "📌 Solche Menschen lächelten nicht zurück und wollten mit Gemeinschaften nichts mehr zu tun haben [0:32–0:33].",
    "📌 Wer auch Autonomie und Gestaltungslust unterdrückt habe, passe „super in die Gesellschaft“: Eltern, Lehrer, Chef und Politiker könnten mit ihm machen, was sie wollen [0:33–0:34].",
    "📌 Die Frage sei, wie man jemandem aus der eigenen Verwicklung heraushilft – er sei ja nicht absichtlich hineingeraten [0:34–0:35]."]),
 A("🦋 Verwickeln, entwickeln, entfalten – und zwei Arten der Verwicklung", "0:35", "0:41", "objekt", [
    "Erst verwickle man sich, dann müsse man sich „auswickeln“, um sich entfalten zu können – wie eine Raupe, aus deren Puppe sonst kein Schmetterling kommt [seine Sicht].",
    "📌 Nötig sei ein Erlebnis, das innerlich berührt und die eigene Lebendigkeit und „Subjekthaftigkeit“ wieder spüren lässt [0:35–0:37].",
    "📌 Würde heiße: sich selbst nicht zum Objekt machen und dann auch andere nicht; Fotos mit Fremden, die ein Selfie mit ihm wollen, empfindet er als „würdelos“ [0:37–0:38].",
    "📌 Zweite Verwicklung: übernommene Vorstellungen, wie man zu sein hat – aufgeräumt, mit Ellenbogen oder devot; daran klebe man „wie mit Ketten“ [0:39–0:40].",
    "📌 Beispiele: Streit ums Aufräumen in der Partnerschaft, ein Kontrollzwang, der ein ganzes Team kaputtmache [0:40]."]),
 A("🧭 Anliegen statt Ziel", "0:41", "0:46", "objekt", [
    "**Gastgeber:** Der zweite Kompass im Buch sei die Sinnfrage – manche merkten mit Anfang 40, dass der Job sie nicht glücklich macht.",
    "📌 Hüther: In der Not greife man zur schnellen Lösung („der Spatz in der Hand“); das Wirtschaftssystem dränge ständig dazu [0:41–0:42].",
    "📌 Beispiel Medizinstudent: Wer ein fernes Ziel hat, halte die Mühen vor der Klausur aus; ist das Ziel erreicht, falle man oft zurück [0:42–0:44].",
    "📌 Besser sei ein **Anliegen**, das man nie ganz erreicht – etwa ein friedfertiger oder liebevoller Mensch zu sein. Wer das hat, sei „nicht mehr verführbar“ [0:44–0:45].",
    "📌 Wer an Gott glaube, habe eine Führung; fehle sie, unterwerfe man sich Experten, Politikern, Vorgesetzten, Eltern, Lehrern [0:45–0:46]."]),
 A("🐀 Denken und Fühlen getrennt – die Rattenhirne", "0:46", "0:50", "objekt", [
    "**Gastgeber:** Das Buch zitiert Kant – aber wie ist der Mut zum eigenen Verstand gemeint? Hüther holt aus: Kinder lernten, Denken, Fühlen und Handeln zu trennen [seine Sicht].",
    "📌 Kleine Kinder seien „alles eins“; später lernten sie, Gefühle zu verbergen und Betroffenheit durch Erklärungen zu überwinden [0:47–0:48].",
    "📌 So sei er selbst Hirnforscher geworden, der Ratten töten und ihre Gehirne in Scheiben schneiden konnte – mit der Erklärung, es diene der Wissenschaft und künftigen Medikamenten fürs serotonerge System [0:48–0:49].",
    "📌 Kinder schlügen Ratten nur tot, wenn sie es irgendwo gesehen haben; die Trennung von Denken, Fühlen und Handeln zu überwinden, sei die eigentliche Herausforderung [0:49–0:50]."]),
 A("💡 Kant, der nackte Verstand und der Mut", "0:50", "0:55", "objekt", [
    "Seit der Aufklärung gelte der Verstand als das, was den Menschen ausmacht; damit sei man bis zum Mond geflogen – aber auch Mafiabosse, Investmentbanker und Waffenhändler seien sehr klug [seine Sicht].",
    "📌 Der nackte Verstand sei ein Werkzeug; er brauche ein Regulativ: ob er mehr Leben und Vielfalt in die Welt bringt [0:51–0:52].",
    "📌 Kant: Aufklärung sei der Ausgang aus der selbstverschuldeten Unmündigkeit – es gehe um den Mut, sich seines Verstandes zu bedienen, nicht um Wissensübertragung [0:52–0:53].",
    "📌 Diesen Mut habe nur, wer mit sich und dem Leben verbunden ist; wer ohne Gefühl durch den Wald „klatscht“, werde ihn vernichten [0:53–0:54].",
    "📌 Eine Kultur, die das Bedürfnis nach Verbundenheit unterdrücken lässt, sei „hoch fragwürdig“ [0:54–0:55].",
    "🔗 Kants Wortlaut: " + SCHA + "."]),
 A("😨 Angst lähmt das Denken – und Informationsjunkies", "0:55", "1:01", "angst", [
    "**Gastgeber** erzählt: Bei einem Geografielehrer, der ihn sah, hatte er eine Eins; nach dem Schulwechsel war er im selben Fach versetzungsgefährdet. Welche Rolle spielen Gefühle?",
    "📌 Hüther: Angst sei ein inkohärenter Zustand im Frontalhirn. Ohne Lösung rutsche die Unruhe tiefer; man habe ein „Frontalhirndefizit“, könne nicht mehr planen, Folgen abschätzen, Impulse kontrollieren [0:56–0:57].",
    "📌 Dann falle man in Kindheitsmuster zurück (Türen schlagen); zuletzt übernehme der Hirnstamm, das „Reptilienhirn“: Angriff, Flucht oder Erstarrung [0:57–0:58].",
    "📌 Angst zu machen sei schlecht fürs Lernen, aber gut zum Dressieren; Führende hätten immer Feindbilder geschürt – „vor den bösen Russen, vor den bösen Juden“ [0:58–0:59].",
    "📌 Wer sich fast zwanghaft über alles informieren müsse, sei wohl stärker in Angst gefangen als frühere Generationen – wie ein Junkie, dem im Urlaub das Handy ins Wasser fällt [0:59–1:01].",
    "🔗 Stress und präfrontaler Kortex, Daten zu Nachrichteninteresse und -vermeidung: " + ABG + "."], [nachr]),
 A("💚 Gefühle als Boten: Eifersucht und Wut", "1:01", "1:05", "angst", [
    "Gefühle zeigten, ob ein Grundbedürfnis gestillt ist: Hunger für Nahrung, Eifersucht für verletzte Verbundenheit, Wut, Hass und Zorn für verletzte Autonomie [seine Sicht].",
    "📌 Statt Gefühle zu kontrollieren, solle man sie „in den Arm nehmen“ und fragen, was sie sagen wollen – etwa, dass man seit drei Jahren ein Leben führt, das krank macht [1:02–1:03].",
    "📌 Eifersucht verrate Abhängigkeit: Wer liebt, brauche den anderen nicht, sondern tue alles für seine Entfaltung; Liebe mit Gegenleistung sei ein „Deal“ [1:03–1:04].",
    "📌 Kleine Kinder „verschenken sich“; werde das Geschenk zurückgewiesen, höre das Kind damit auf und benutze andere wie Objekte [1:04–1:05]."]),
 A("📡 Information wirkt erst beim Empfänger", "1:05", "1:08", "angst", [
    "**Gastgeber:** Gefühle machen also Information erst bedeutsam? Hüther: Der Informationsbegriff komme aus der Technik – Sender, Empfänger, gleiche Frequenz.",
    "📌 Bei Menschen sei es Information erst, wenn sie beim anderen etwas bewirkt; je tiefer, desto nachhaltiger [1:06–1:07].",
    "📌 „Die Russen kommen“ versetze manche in Schockstarre, er selbst lache darüber – es hänge an den „Antennen“ des Empfängers [1:07].",
    "📌 Zu viele Menschen hätten zu viele Antennen ausgestreckt, aus Angst, unbedeutend zu sein oder nichts mehr im Griff zu haben [1:07–1:08]."]),
 A("🪑 Drei Vertrauensressourcen – und die Liebe", "1:08", "1:11", "angst", [
    "Früher habe er gesagt, das mächtigste Mittel gegen Angst sei Vertrauen – in die eigene Kompetenz, in andere, die helfen, und darauf, dass es wieder gut wird [seine Sicht].",
    "📌 Mit allen drei sitze man wie auf einem dreibeinigen Hocker; viele hätten nur noch ein Bein – „viele Freunde auf Facebook, aber wenn es mal ernst wird, ist keiner da“ [1:09–1:10].",
    "📌 Neu sei ihm: Springt man einem geliebten Menschen in einen reißenden Fluss nach, habe man keine Angst – vielleicht sei Liebe stärker als jede Angst [1:10–1:11].",
    "📌 Liebe erweitere die Möglichkeitsräume, Angst verenge sie; „Liebe mit Angst geht nicht“ [1:11].",
    "❓ Das stellt Hüther selbst als Vermutung vor."]),
 A("🐒 Rosa, Primaten und Kartoffeln waschende Affen", "1:11", "1:15", "gesch", [
    "**Gastgeber:** Der Soziologe Hartmut Rosa beschreibe den Steigerungszwang der Moderne; Hüther sehe den Beginn der Objektivierung schon vor 10.000 Jahren mit der Sesshaftwerdung.",
    "📌 Hüther: Primaten lebten in einer **individualisierten Gemeinschaft**, in der es auf jeden ankommt – anders als Büffelherde, Schmetterlingsschwarm oder Bienenstaat [1:13–1:14].",
    "📌 Beispiel: Eine ältere Äffin habe in einer Kolonie dreckige Kartoffeln im Fluss gewaschen; nach drei Tagen habe die ganze Horde es getan, über Generationen [1:14].",
    "📌 Auch Sprache, aufrechter Gang und Jagd seien solche Kulturleistungen [1:15].",
    "🔗 Was über die Japanmakaken auf Koshima belegt ist (Jungweibchen Imo, 1953): " + ABG + "."]),
 A("🏛️ Vom Jäger und Sammler zur Pyramide", "1:15", "1:19", "gesch", [
    "Von 100.000 Jahren Menschheitsgeschichte seien 90 % umherziehende, individualisierte Gemeinschaften gewesen; geführt habe, wer gerade am besten wusste, wo es langgeht [seine Sicht].",
    "📌 Mit Viehzucht und Ackerbau seien nicht mehr alle gleich wichtig gewesen – die Kräuterfrau verlor an Bedeutung; dazu kamen Überfälle und Kriegsführer [1:16–1:17].",
    "📌 Seit 10.000 Jahren lebten Menschen in Pyramiden-Gemeinschaften, in denen die Unteren Objekte der Oberen seien [1:17].",
    "📌 Das sei erfolgreich gewesen: Alle strengten sich an aufzusteigen, „vom Sklaven zum Freien“, und brachten immer mehr Erfindungen hervor [1:17–1:19].",
    "🔗 Wie alt der Homo sapiens laut Fossilfunden ist: " + ABG + "."], [zeitraum]),
 A("🔄 Die zweite große Wendezeit", "1:19", "1:22", "gesch", [
    "Die Welt sei so komplex geworden, dass Hierarchie nicht mehr funktioniere: Niemand überschaue sie noch [seine Sicht].",
    "📌 Nach der Sesshaftwerdung stehe nun die zweite große Wendezeit der Menschheit an – keine kleine „Zeitenwende“ [1:19–1:20].",
    "📌 Ohne innere Reife zur Selbstführung gehe es nicht; deshalb habe der Sozialismus nicht geklappt, und Demokratie brauche Bürger, die Verantwortung übernehmen [1:20].",
    "📌 Im alten Denken von Aufstieg und Wettbewerb ruiniere man den Planeten – Klimaproblematik, Artensterben [1:20–1:21].",
    "📌 Wer sich aus der selbstverschuldeten Unmündigkeit befreit, lasse sich weder unterdrücken noch verführen [1:21–1:22]."]),
 A("🏫 Zukunftsdialog – und warum Schule sich nicht ändert", "1:22", "1:25", "schule", [
    "**Gastgeber:** Hüther sei in einer Expertenkommission im Kanzleramt gewesen und dort wohl frustriert worden.",
    "📌 Hüther: Bei Merkels Zukunftsdialog sei er im Teil „Zukunft des Lernens“ einer von sechs Kernexperten gewesen [1:23].",
    "📌 Die Politik könne die Schule nicht ändern: Das „Wahlvolk“ kenne nur die Schule, durch die es selbst ging; wer Anwesenheitspflicht, Klassen, Lehrplan oder Zensuren abschaffe, sei „innerhalb von 14 Tagen“ seinen Posten los [1:23–1:24].",
    "📌 Schule spiegle die Gesellschaft (Kaiserreich, NS-Zeit); hätte sich die Reformschulbewegung der 1920er durchgesetzt, hätte Hitler mit solchen Menschen keinen Krieg führen können [seine Sicht] [1:24–1:25].",
    "🔗 Was der Bericht des Expertendialogs belegt: " + ABG + "."]),
 A("🤖 Wirtschaft, Automatisierung – und die Kunden", "1:25", "1:29", "schule", [
    "Intellektuelle und Künstler seien zu zersplittert; Hoffnung setze er auf die Verantwortlichen in der Wirtschaft [seine Sicht].",
    "📌 In 10, 20 Jahren habe sich dort viel verändert: Automatisierung, Roboter und KI ersetzten Menschen, die nur funktionieren; gebraucht würden Mitdenkende [1:26–1:27].",
    "📌 Planen, Folgen abschätzen, sich arrangieren könne man nicht unterrichten, nur durch eigene Erfahrung erwerben [1:27–1:28].",
    "📌 Das Dilemma: Als Mitarbeiter wünsche man sich bewusste Menschen, als Kunden eher nicht – sonst könne man Einkaufsstraßen und Onlineshops „zumachen“ [1:28–1:29].",
    "🔗 IAB-Daten zu ersetzbaren Tätigkeiten im Diagramm; mehr im " + ABG + "."], [iab]),
 A("🦇 Darwin, Wettbewerb und die fünfstrahlige Hand", "1:29", "1:35", "gesch", [
    "**Einwand des Gastgebers:** Manche argumentierten mit Darwin – der Kampf der Stärkeren sei tief in der Biologie verankert. Hüther: Mit Überzeugten streite er nicht; man könne nur einladen und den Blick öffnen.",
    "📌 Das Konkurrenzprinzip stamme eher von Adam Smith und anderen; Darwin habe nur von den besser Angepassten gesprochen, der „Kampf ums Dasein“ sei später daraus geworden [1:31–1:32].",
    "📌 Darwinismus beschreibe Spezialisierung: Aus der fünfstrahligen Extremitätenknospe würden Maulwurfshand, Delfinflosse, Fledermausflügel – eher eine „Verwicklung“ als eine Entwicklung [1:32–1:34].",
    "💬 Mit Wettbewerb bekomme man „Fachidioten und Leistungssportler“, aber keine umsichtigen, weltoffenen Menschen. [1:34]",
    "📌 Wie die Fünfstrahligkeit entstand, wisse niemand; wohl durch spielerisches Ausprobieren, das Leistungsdruck zerstöre [1:34–1:35].",
    "🔗 Darwins eigenes Kapitel „Struggle for Existence“ (1859): " + ABG + "."]),
 A("🌱 Akademie für Potentialentfaltung und das gemeinsame Anliegen", "1:35", "1:42", "akad", [
    "Vorträge und Bücher änderten wenig: Ein halbes Jahr später sei bei den Begeisterten alles wie vorher; das „Zeitalter der gegenseitigen Belehrung“ sei vorbei [seine Sicht].",
    "📌 Die Akademie wolle durch praktisches Tun herausfinden, was Menschen brauchen, um ihre Potenziale zu entfalten – und das gehe nur in Gemeinschaft [1:37–1:38].",
    "📌 Die bekannten Gemeinschaften – vom Sportverein bis zur EU – seien dafür „Mist“; nötig sei bedingungslose Zugehörigkeit und zugleich „Pfeffer“, nach drei, vier Wochen [1:38–1:40].",
    "📌 Es gebe keine Methode, nur eine Frage: Was wollen wir gemeinsam? Ist dieses Anliegen gefunden, „funktioniert der Laden“ – wie ein Haus mit geradem Fundament [1:40–1:42]."]),
 A("🚴 Fußball und Race Across America", "1:42", "1:45", "akad", [
    "**Frage des Gastgebers:** Gibt es ein Beispiel? Hüther: Im Sport sehe man es am besten – Teams, die ein Trainer „peitscht“, und Teams mit Freude am Spiel.",
    "📌 Island sei bei einer Europameisterschaft „wie Phönix aus der Asche“ aufgetaucht, ebenso Griechenland [1:43].",
    "📌 Die Akademie habe Rennradfahrer aus Thüringen begleitet, die das Race Across America fahren wollten – „6000 km“; eine einzige Frage habe genügt: gemeinsam durch Amerika oder Eigeninteressen? [1:43–1:44]",
    "📌 Das Team habe „mit 5 Stunden Vorsprung“ vor US-Profis gewonnen und gewusst, wann einer Hilfe braucht [1:44–1:45].",
    "🔗 Island 2016, Griechenland 2004 und die Streckenlänge: " + ABG + "."], [raam]),
 A("💃 Lebendigkeit statt langes Leben – Schlusswort", "1:45", "1:48", "r", [
    "So könne künftiges Zusammenleben in Städten und Gemeinden aussehen – vielleicht tanze man in 20 Jahren wieder unter dem Maibaum statt vor dem Monitor [seine Sicht].",
    "💬 „Lieber kurz und lebendig als lange und nicht lebendig.“ [1:46]",
    "📌 Manche seien „mit 16 schon halb tot“: angepasst, perfekt funktionierend, alle lebendigen Anteile unterdrückt [1:46].",
    "📌 Schluss an die Zuschauer: Ändern könne nur jeder sich selbst, und nur, wenn das Neue attraktiver ist – tanzend, singend, musizierend statt „wie im Hamsterrad“ [1:46–1:48]."]),
]
assert len(AB) == NAB, len(AB)
T = [(re.search(r"\[(\d:\d\d)–", b["titel"]).group(1), re.search(r"–(\d:\d\d)\]", b["titel"]).group(1), re.sub(r"^\S+\s|\s\[.*$", "", b["titel"]), b["th"]) for b in AB]
mi = lambda s: int(s.split(":")[0]) * 60 + int(s.split(":")[1])

FI = {"info": "📡", "objekt": "🎭", "hirn": "🧠", "angst": "😨", "gesch": "🐒", "schule": "🏫", "akad": "🌱"}
SATZ = {
 "info": ("Wer ständig Informationen sendet oder aufsaugt, ist für Hüther bedürftig – mehr Kontrolle helfe nicht [seine Sicht].", [
    "Zu viele Signale machen Information wertlos – bei Pflanzen wie bei Nervenzellen.",
    "Das Internet sei erstmals ein globales Kommunikationssystem.",
    "Algorithmen und Gehirn begünstigten Blasen – im Netz wie im politischen Berlin."]),
 "objekt": ("Wer als Kind zum Objekt gemacht wird, verwickelt sich – Würde und ein Anliegen helfen heraus [seine Sicht].", [
    "Zwei Notlösungen: andere zum Objekt machen oder sich selbst.",
    "Unterdrückte Bedürfnisse machen Menschen lenkbar.",
    "Kant: Mut, sich seines Verstandes zu bedienen – verbunden mit dem Leben."]),
 "hirn": ("Das Gehirn sucht den energiesparendsten Zustand und verankert jede Lösung, auch eine schlechte [seine Sicht].", [
    "Energiesparen als Grundprinzip alles Lebendigen – von Ameisen bis Kranichen.",
    "Probleme kosten Energie; Lösungen werden belohnt und gebahnt.",
    "Ein ungestilltes Grundbedürfnis ist die größte Inkohärenz."]),
 "angst": ("Angst lähmt das Denken; Gefühle sind Boten, und Liebe könnte das Gegenmittel zur Angst sein [seine Sicht].", [
    "Unter Angst fällt das Frontalhirn aus.",
    "Eifersucht und Wut zeigen verletzte Bedürfnisse an.",
    "Drei Vertrauensressourcen – und die Liebe als stärkere Kraft."]),
 "gesch": ("Seit der Sesshaftwerdung machten Hierarchien Menschen zu Objekten; jetzt stehe die zweite große Wende an [seine Sicht].", [
    "Primaten leben in individualisierten Gemeinschaften.",
    "90 % der Menschheitsgeschichte als Jäger und Sammler.",
    "Darwinismus beschreibe Spezialisierung, nicht Entwicklung."]),
 "schule": ("Schule lasse sich politisch nicht ändern; Bewegung komme eher aus der Wirtschaft [seine Sicht].", [
    "Zukunftsdialog der Kanzlerin: Politik scheitere am „Wahlvolk“.",
    "Automatisierung ersetze reine Funktionierer.",
    "Dilemma: mündige Mitarbeiter, aber konsumfreudige Kunden."]),
 "akad": ("Potentiale entfalten sich nur in Gemeinschaften mit einem gemeinsamen Anliegen [seine Sicht].", [
    "Belehrung wirke kaum – praktisches Tun schon.",
    "Bedingungslose Zugehörigkeit plus gegenseitiger Ansporn.",
    "Beispiele: Island, Griechenland, ein Radteam beim Race Across America."])}
felder = []
for th in ["info", "objekt", "hirn", "angst", "gesch", "schule", "akad"]:
    ab = [t for t in T if t[3] == th]
    felder.append({"k": th, "n": next(x["n"] for x in TH if x["k"] == th), "i": FI[th], "von": ab[0][0], "bis": ab[-1][1],
                   "min": sum(mi(b) - mi(a) for a, b, _, _ in ab), "satz": SATZ[th][0], "kern": SATZ[th][1], "st": zaehl(th)})
GES = sum(f["min"] for f in felder)
themen = {"typ": "themenfelder", "k": K, "titel": "🧭 Worum es geht – sieben Themen",
    "text": "Der Balken zeigt die Anteile an %d Minuten Gespräch (ohne Einstieg und Schluss). Karte antippen: Kernaussagen und Sprung ins Video." % GES,
    "felder": felder}

BT_TEXT = "Hier steht nur, ob Gesagtes und Daten übereinstimmen – kein Urteil darüber, wer Recht hat. Punkt antippen: Daten und Quelle."
bilanz = {"typ": "bilanz", "k": K, "titel": "⚖️ Abgleich auf einen Blick", "text": BT_TEXT, "punkte": P, "zeige": 8, "mehr": "Alle %d Punkte mit Quellen" % len(P)}

faden = abs_("Drei Leitgedanken", [
    "[seine Sicht] Wer als Kind nicht so angenommen wird, wie er ist, findet Notlösungen – andere oder sich selbst zum Objekt machen, angeben, Informationen horten. Das Gehirn verankert diese Lösungen, weil sie Ruhe bringen.",
    "[seine Sicht] Die Informationsflut ist ein Zeichen dieser Bedürftigkeit; Kontrolle hilft nicht, wohl aber Würde, ein Anliegen und Verbundenheit mit sich und dem Lebendigen.",
    "[seine Sicht] Seit der Sesshaftwerdung machen Hierarchien Menschen zu Objekten; in einer komplexen Welt braucht es mündige Menschen und Gemeinschaften mit einem gemeinsamen Anliegen. Was Daten dazu sagen, steht im Abgleich."])

hinweis = hin("**Gesundheit und Seele:** Was im Gespräch über Gehirn, Angst und Gefühle gesagt wird, ist als „[seine Sicht]“ gekennzeichnet; daneben steht, was Studien und Daten sagen. Das ist keine Empfehlung. Die Bewertung bleibt bei dir.")

steck = tab(["🗂 Steckbrief", ""],
    ["Titel", "Gerald Hüther: Glücklich und lebendig werden – Sich spüren lernen | Liebende | Potentialentfaltung"],
    ["Kanal", "PETER SAMUEL JOST (YouTube) – " + L("Video ansehen", URL)],
    ["Auch veröffentlicht", "auf Hüthers eigenem Kanal „Gerald Huether“ unter dem Titel „Was uns glücklich und lebendig macht | Interview: Wir informieren uns zu Tode“ – [Video ansehen](https://www.youtube.com/watch?v=qzimchJY67Y). Es ist dasselbe Gespräch: Die Transkripte beider Fassungen stimmen überein (verglichen am 03.12.2026); Vorspann und Länge weichen leicht ab."],
    ["Gastgeber", "vermutlich Peter Samuel Jost (Kanalinhaber); sein Name fällt im Transkript nicht ❓"],
    ["Gast", "Gerald Hüther, geboren 1951 in Emleben; Studium und Promotion in Leipzig, ab 1979 Max-Planck-Institut für experimentelle Medizin in Göttingen, seit 2015 Vorstand der Akademie für Potentialentfaltung – " + L("Kurzvita", VITA)],
    ["Art", "Gespräch (Interview) über das Buch „Wir informieren uns zu Tode“ (Herder 2022, mit Robert Burdy)"],
    ["Länge", "1 Std. 48 Min."],
    ["Datum", "nicht gefunden ❓ (gesucht am 03.12.2026); das Buch von 2022 wird als „das neueste Werk“ vorgestellt, also wohl 2022 oder später"],
    ["Ort", "Räume der Akademie für Potentialentfaltung (laut Gastgeber) [0:00]"],
    ["Grundlage", "automatisch erzeugte Untertitel; Hörfehler berichtigt (z. B. „Hüter“ → Hüther, „Burdi“ → Burdy, „amyktal“ → Amygdala, „Matte“ → Mathe); Unklares mit ❓"],
    ["Weggelassen", "nichts zu Privatpersonen nötig; Beispiele mit öffentlichen Personen (Trump, Merkel) stehen kurz und als seine Sicht"],
    ["Auch bei Hüther", UNG + " · " + SCH + " · " + MAT])

diagramme = {"typ": "diagramme", "titel": "📊 Die Zahlen auf einen Blick", "text": "Dunkelgrau: im Gespräch genannt. Farbig: Studien und amtliche Daten.",
    "tafeln": [{"n": "Nachrichten 2025", "b": nachr}, {"n": "Eingänge einer Zelle", "b": synapsen}, {"n": "Ersetzbare Tätigkeiten", "b": iab}]}
baum = {"typ": "baum", "titel": "🌳 Themenbaum des Gesprächs", "wurzel": "Glücklich und lebendig",
  "unter": "Gerald Hüther · Peter Samuel Jost ❓ · 1 Std. 48 Min.",
  "knoten": [
   {"t": "📡 Informationsflut", "k": [{"t": "Globales Nervensystem [0:04]"}, {"t": "Duftende Bäume, 500 Signale [0:06]"}, {"t": "Algorithmen und Blasen [0:24]"}]},
   {"t": "🎭 Objekt, Würde, Verwicklung", "k": [{"t": "Bedürftigkeit und Angeberei [0:11]"}, {"t": "Zwei Notlösungen [0:28]"}, {"t": "Würde und Anliegen [0:37]"}, {"t": "Kant und der Mut [0:50]"}]},
   {"t": "🧠 Gehirn und Lösungen", "k": [{"t": "Energie sparen, Kohärenz [0:18]"}, {"t": "Jede Lösung wird gebahnt [0:20]"}]},
   {"t": "😨 Angst, Gefühle, Liebe", "k": [{"t": "Angst lähmt das Denken [0:56]"}, {"t": "Eifersucht und Wut [1:01]"}, {"t": "Dreibeiniger Hocker [1:08]"}, {"t": "Liebe gegen Angst [1:10]"}]},
   {"t": "🐒 Menschheit und Evolution", "k": [{"t": "Kartoffel waschende Affen [1:14]"}, {"t": "Pyramiden seit 10.000 Jahren [1:17]"}, {"t": "Zweite Wendezeit [1:19]"}, {"t": "Darwin und Spezialisierung [1:31]"}]},
   {"t": "🏫 Schule und Wirtschaft", "k": [{"t": "Zukunftsdialog [1:23]"}, {"t": "Automatisierung [1:26]"}]},
   {"t": "🌱 Akademie und Gemeinschaft", "k": [{"t": "Gemeinsames Anliegen [1:40]"}, {"t": "Island, Radteam [1:43]"}]}]}
klapp = lambda t, u, *b: {"typ": "klapp", "titel": t, "unter": u, "bloecke": list(b)}
r1 = R(K, G + ": Überblick", kopf, kurz, themen, diagramme, bilanz, hinweis,
       klapp("🔦 Aus Hüthers Sicht – der rote Faden", "sein Standpunkt in drei Sätzen", faden),
       klapp("🌳 Themenbaum und Skizzen", "Gliederung des Gesprächs, zwei Zeichnungen", baum,
             {"typ": "illu", "id": "jost_verwicklung", "titel": "Skizze: Verwickeln – entwickeln – entfalten (Darstellung laut Hüther, schematisch)"},
             {"typ": "illu", "id": "jost_pflanzen", "titel": "Skizze: Wie Nachbarpflanzen auf Fraß reagierten (Versuch von 1983)"}),
       klapp("🗂 Steckbrief", "Kanal, Länge, Datum, Grundlage", steck))

# ---------- Reiter 2: Gespräch ----------
r2 = R(K + "ab", G + ": Gespräch",
       txt("Das Band zeigt die Themen im Zeitverlauf. Abschnitt antippen: Kernaussagen 📌, kurze Zitate 💬, Ergänzungen 📚 und Offenes ❓; Fragen und Einwände des Gastgebers sind fett markiert. Wo es passt, steht das Diagramm im Abschnitt. Zeitangaben springen ins Video."),
       {"typ": "gespraech", "dauer": "1:48", "themen": TH, "teile": [{"von": a, "bis": b, "t": t, "th": th} for a, b, t, th in T]},
       *AB)

# ---------- Reiter 3: Zeitachse und Verzeichnisse ----------
def Z(z, j, t, f="", e=False): return {"z": z, "j": j, "t": t, "f": ("[%s]" % f) if f else "", "e": e}
zeit = {"typ": "zeitachse", "titel": "🗓 Zeitachse – Ereignisse, die im Gespräch vorkommen", "eintraege": [
    Z("📚 vor rund 315.000 Jahren", -313000, "Älteste bekannte Funde des Homo sapiens in Jebel Irhoud, Marokko.", "1:15", True),
    Z("vor 100.000 Jahren", -98000, "Ausgangspunkt von Hüthers Rechnung: 90 % der Zeit danach lebten Menschen als Jäger und Sammler.", "1:15"),
    Z("vor rund 10.000 Jahren", -8000, "Sesshaftwerdung, Ackerbau und Viehzucht – laut Hüther Beginn der Pyramiden-Gemeinschaften und der „Objektivierung“ ❓.", "1:17"),
    Z("📚 1784", 1784, "Kant: „Beantwortung der Frage: Was ist Aufklärung?“ – im Buch zitiert.", "0:46", True),
    Z("📚 1859", 1859, "Darwin, „Die Entstehung der Arten“; Kapitel III heißt „Struggle for Existence“.", "1:31", True),
    Z("Kaiserreich", 1890, "Schule als Spiegel der Gesellschaft (laut Hüther).", "1:24"),
    Z("1920er", 1925, "Reformschulbewegung – sie habe sich nicht durchgesetzt.", "1:24"),
    Z("NS-Zeit", 1935, "Schule habe „brave Untertanen“ hervorgebracht (laut Hüther).", "1:25"),
    Z("1939–1945", 1939, "Zweiter Weltkrieg – laut Hüther mit Menschen aus Reformschulen nicht zu führen gewesen [seine Sicht].", "1:25"),
    Z("📚 15.02.1951", 1951, "Gerald Hüther wird in Emleben (Thüringen) geboren.", "", True),
    Z("📚 1953", 1953, "Auf Koshima beginnt das Jungweibchen Imo, Süßkartoffeln im Bach zu waschen.", "1:14", True),
    Z("📚 DDR-Jahre (ohne Jahre)", 1970, "Studium, Forschungsstudium und Promotion an der Universität Leipzig (Kurzvita).", "0:16", True),
    Z("„vor vielen Jahren“ ❓", 1978, "Hüther verlässt die DDR („abgehauen“) und fühlt sich unter Studenten im Westen fremd.", "0:16"),
    Z("📚 ab 1979", 1979, "Forschung am Max-Planck-Institut für experimentelle Medizin in Göttingen.", "0:48", True),
    Z("Jahre im Labor", 1985, "Hüther untersucht Rattenhirne, Schwerpunkt serotonerges System.", "0:48"),
    Z("📚 1983", 1983, "Baldwin und Schultz: unbeschädigte Nachbarpflanzen bilden mehr Phenole und Gerbstoffe.", "0:06", True),
    Z("📚 2003", 2003, "Zählung im menschlichen Neokortex: rund 7.000 Verbindungen je Nervenzelle (Pakkenberg u. a.).", "0:07", True),
    Z("📚 2004", 2004, "Griechenland wird als Außenseiter Europameister.", "1:43", True),
    Z("📚 2009", 2009, "Arnsten: Stress beeinträchtigt den präfrontalen Kortex.", "0:57", True),
    Z("📚 2010", 2010, "75 % der Menschen ab 10 Jahren in Deutschland nutzen das Internet.", "0:04", True),
    Z("📚 Mai 2011 – Mai 2012", 2011, "Expertendialog der Bundeskanzlerin mit 134 Fachleuten; Hüther im Expertenverzeichnis.", "1:23", True),
    Z("📚 2013", 2013, "Ein deutsches Viererteam gewinnt das Race Across America (rund 5.000 km); 15 % der Beschäftigten in leicht ersetzbaren Berufen.", "1:43", True),
    Z("📚 2014", 2014, "Studie zum V-Flug: Waldrappe nutzen den Aufwind des Vordermanns.", "0:18", True),
    Z("📚 seit 2015", 2015, "Hüther ist Vorstand der Akademie für Potentialentfaltung.", "1:36", True),
    Z("📚 2016", 2016, "Island erreicht als EM-Neuling das Viertelfinale.", "1:43", True),
    Z("📚 2017", 2017, "Neue Datierung der Funde von Jebel Irhoud (Hublin u. a.).", "1:15", True),
    Z("📚 2020", 2020, "90 % Internetnutzung in Deutschland; US-Wahl, in der der Feed-Versuch von Guess u. a. lief.", "0:24", True),
    Z("📚 2022", 2022, "„Wir informieren uns zu Tode“ erscheint bei Herder; 38 % der Beschäftigten in Berufen mit hohem Ersetzbarkeits-Potenzial.", "0:03", True),
    Z("2022 oder später ❓", 2022, "Aufnahme des Gesprächs in der Akademie für Potentialentfaltung.", "0:00"),
    Z("📚 2023", 2023, "Science-Studie: Chronologischer statt algorithmischer Feed ändert die Polarisierung nicht messbar.", "0:24", True),
    Z("📚 17.06.2025", 2025, "Digital News Report: 71 % meiden Nachrichten zumindest gelegentlich.", "0:59", True),
    Z("📚 03.12.2026", 2026, "Transkript abgerufen; Veröffentlichungsdatum des Videos nicht gefunden.", "", True),
    Z("„in 20 Jahren“", 2045, "Hüthers Wunschbild: Menschen tanzen wieder gemeinsam unter dem Maibaum.", "1:45")]}
zeit["eintraege"].sort(key=lambda e: e["j"])
personen = tab(["👤 Person", "Wer", "Im Gespräch", "Fundstelle"],
    ["Gerald Hüther", "Neurobiologe, Autor, Vorstand der Akademie für Potentialentfaltung", "Gast", "–"],
    ["Peter Samuel Jost ❓", "Kanalinhaber, vermutlich Gastgeber (Name fällt nicht)", "Fragen, Einwände, eigene Schul-Erfahrung", "[0:00]"],
    ["Robert Burdy", "Journalist aus Leipzig, Mitautor", "„Wir informieren uns zu Tode“", "[0:03]"],
    ["Donald Trump", "US-Präsident", "Beispiel für einen „Kommandeur“", "[0:31]"],
    ["Immanuel Kant", "Philosoph", "selbstverschuldete Unmündigkeit, Mut zum eigenen Verstand", "[0:46]"],
    ["Hartmut Rosa", "Soziologe, Jena und Erfurt – " + L("Lebenslauf", ROSA), "Steigerungszwang der Moderne (Gastgeber)", "[1:11]"],
    ["Angela Merkel", "damals Bundeskanzlerin", "Zukunftsdialog", "[1:23]"],
    ["Adolf Hitler", "NS-Diktator", "Krieg nur mit „braven Untertanen“ [seine Sicht]", "[1:25]"],
    ["Charles Darwin", "Naturforscher", "Evolution, „besser Angepasste“", "[1:29]"],
    ["Adam Smith", "Ökonom", "laut Hüther Quelle des Konkurrenzprinzips", "[1:31]"],
    ["Imo 📚", "Japanmakaken-Weibchen auf Koshima", "im Gespräch „eine ältere Äffin“", "[1:14]"])
studien = tab(["📚 Studie oder Schrift", "Worum es geht", "Fundstelle", "Link"],
    ["Hüther und Burdy 2022", "„Wir informieren uns zu Tode“ (Herder)", "[0:03]", L("Leipziger Internet Zeitung", LIZ)],
    ["Kant 1784", "„Was ist Aufklärung?“", "[0:46]", SCHA],
    ["Darwin 1859", "„On the Origin of Species“, Kapitel III", "[1:31]", L("darwin-online", DARW)],
    ["Baldwin und Schultz 1983 📚", "Reaktion unbeschädigter Nachbarpflanzen", "[0:06]", L("Science", BALD)],
    ["Pakkenberg u. a. 2003 📚", "Verbindungen je Nervenzelle im Neokortex", "[0:07]", L("BioNumbers", SYN)],
    ["Arnsten 2009 📚", "Stress und präfrontaler Kortex", "[0:57]", L("Nature Reviews Neuroscience", ARN)],
    ["Portugal u. a. 2014 📚", "V-Flug bei Waldrappen", "[0:18]", L("Nature", IBIS)],
    ["Hublin u. a. 2017 📚", "Jebel Irhoud und die Herkunft des Homo sapiens", "[1:15]", L("Nature", HUB)],
    ["Schofield u. a. 2018 📚", "60 Jahre Beobachtung der Koshima-Makaken", "[1:14]", L("Primates", KOSH)],
    ["Guess u. a. 2023 📚", "Feed-Algorithmen und politische Einstellungen", "[0:24]", L("Science", GUESS)],
    ["Expertendialog der Bundeskanzlerin 2012 📚", "Ergebnisbericht mit Expertenverzeichnis", "[1:23]", L("Bundesregierung", ZD)],
    ["IAB-Kurzbericht 5/2024 📚", "Ersetzbarkeit von Tätigkeiten", "[1:26]", L("IAB", IAB)],
    ["Digital News Report 2024 und 2025 📚", "Nachrichteninteresse und -vermeidung in Deutschland", "[0:59]", L("Leibniz-HBI 2025", DNR) + " · " + L("Arbeitspapier 72 (2024)", DNR24)],
    ["Destatis, IKT-Erhebung 📚", "Internetnutzung 2010–2020", "[0:04]", L("Destatis", IKT)])
begriffe = tab(["📖 Begriff", "Erklärung", "Fundstelle"],
    ["Informationsflut", "so viele Botschaften, dass Wichtiges von Unwichtigem nicht mehr zu trennen ist", "[0:07]"],
    ["Kortex", "Großhirnrinde", "[0:07]"],
    ["Amygdala, Hippocampus, Thalamus", "Hirnregionen; in den Untertiteln „amyktal“", "[0:17]"],
    ["Kohärenz / Inkohärenz", "bei Hüther: Zustand mit wenig oder viel Energieverbrauch im Gehirn [seine Begriffe]", "[0:19]"],
    ["Selbstorganisation", "Ordnung entsteht ohne Lenkung von außen", "[0:18]"],
    ["Belohnungszentrum", "Hirnregionen, die bei Erfolg angenehme Gefühle auslösen; bei Hüther im Mittelhirn", "[0:21]"],
    ["Neuroplastische Botenstoffe", "bei Hüther: Stoffe, die neue Verknüpfungen fördern („Dünger“)", "[0:21]"],
    ["Objekt / Subjekt", "bei Hüther: behandelt werden wie ein Ding – oder selbst gestalten [seine Begriffe]", "[0:28]"],
    ["Verwicklung", "bei Hüther: eingefahrene Notlösung, aus der man sich „auswickeln“ muss", "[0:32]"],
    ["Würde", "bei Hüther: sich selbst und andere nicht zum Objekt machen", "[0:37]"],
    ["Anliegen", "bei Hüther: etwas, worum man sich ein Leben lang bemüht, ohne es abzuhaken", "[0:44]"],
    ["Frontalhirn / präfrontaler Kortex", "vorderer Teil der Großhirnrinde; Planen, Impulskontrolle, Einfühlung", "[0:57]"],
    ["„Reptilienhirn“", "Bild für den Hirnstamm und einfache Reaktionen (Angriff, Flucht, Erstarrung)", "[0:58]"],
    ["Vertrauensressourcen", "bei Hüther: Vertrauen in sich, in andere und darauf, dass es gut wird", "[1:08]"],
    ["Individualisierte Gemeinschaft", "bei Hüther: Gemeinschaft, in der es auf jeden ankommt", "[1:13]"],
    ["Steigerungszwang", "Begriff aus Hartmut Rosas Soziologie der Beschleunigung", "[1:11]"],
    ["Substituierbarkeitspotenzial 📚", "Anteil der Tätigkeiten eines Berufs, die Computer oder Maschinen übernehmen könnten", "[1:26]"],
    ["Fünfstrahlige Extremitätenknospe", "Anlage der Gliedmaßen mit fünf Strahlen bei Wirbeltier-Embryonen", "[1:33]"],
    ["Potentialentfaltungsgemeinschaft", "bei Hüther: Gemeinschaft mit bedingungsloser Zugehörigkeit und gemeinsamem Anliegen", "[1:39]"],
    ["Race Across America", "Radrennen quer durch die USA", "[1:43]"])
_ST = {"g": "deckt sich", "t": "teils", "u": "Unterschied", "o": "offen ❓", "": "nicht geprüft"}
zahlen = tab(["📊 Zahl im Gespräch", "Angabe", "Stand im Abgleich", "Fundstelle"],
    *[[n, w, _ST[s], "[%s]" % f] for n, w, s, f in [
    ("Bücher Hüthers (Gastgeber)", "über 30", "o", "0:03"),
    ("Eingänge einer Kortex-Zelle (Bild)", "3, dann 500", "u", "0:07"),
    ("Monate im Mutterleib", "9", "", "0:12"),
    ("Alter, in dem es weh tut", "3, 4, 5 Jahre", "", "0:13"),
    ("Alter der Angeber", "30, 40, 50", "", "0:14"),
    ("Schnaps gegen den Chef", "„die halbe Flasche“", "", "0:20"),
    ("Note in Mathe", "Fünf", "", "0:31"),
    ("Sinnkrise „mit Anfang 40“", "40", "", "0:41"),
    ("Arten von Verwicklung", "zwei", "", "0:38"),
    ("Leben, das krank macht", "seit 3 Jahren", "", "1:02"),
    ("Vertrauensressourcen", "drei", "", "1:08"),
    ("Affen übernehmen das Waschen", "nach drei Tagen", "u", "1:14"),
    ("Menschheitsgeschichte", "100.000 Jahre, 90 % Jäger und Sammler", "t", "1:15"),
    ("erfolgreiches Modell", "90.000 Jahre", "t", "1:16"),
    ("Pyramiden-Gemeinschaften seit", "10.000 Jahren", "o", "1:17"),
    ("Kernexperten im Zukunftsdialog", "sechs", "t", "1:23"),
    ("Posten los nach", "14 Tagen", "", "1:24"),
    ("Reformschulbewegung", "1920er", "", "1:24"),
    ("Wandel in der Wirtschaft", "letzte 10, 20 Jahre", "t", "1:25"),
    ("Strahlen der Gliedmaßen-Anlage", "fünf (nicht 3, 8, 10)", "", "1:35"),
    ("„Pfeffer“ nach", "3, 4 Wochen", "", "1:39"),
    ("Bücher und Vorträge wirkungslos nach", "einem halben Jahr", "", "1:36"),
    ("Race Across America", "6.000 km", "u", "1:43"),
    ("Vorsprung vor US-Profis", "rund 5 Stunden", "u", "1:44"),
    ("Tanz unter dem Maibaum", "in 20 Jahren", "", "1:45"),
    ("„halb tot“ schon mit", "16 Jahren", "", "1:46")]])
r3 = R(K + "zeit", G + ": Zeitachse",
       txt("Oben die Ereignisse in zeitlicher Folge; Einträge mit 📚 sind Ergänzungen, die im Gespräch nicht oder ohne Datum vorkommen. Darunter vier Verzeichnisse zum Aufklappen."),
       zeit,
       klapp("👤 Personen", "%d Einträge" % len(personen["zeilen"]), personen),
       klapp("📚 Studien und Schriften", "mit Fundstelle und Link", studien),
       klapp("📖 Begriffe", "von Informationsflut bis Race Across America", begriffe),
       klapp("📊 Zahlen-Verzeichnis", "jede genannte Zahl mit dem Stand des Abgleichs", zahlen))

# ---------- Reiter 4: Abgleich ----------
diagr4 = {"typ": "diagramme", "titel": "📊 Diagramme zum Abgleich", "text": "Dunkelgrau: im Gespräch genannt. Farbig: Studien und amtliche Daten.",
    "tafeln": [{"n": "Nachrichten 2025", "b": nachr}, {"n": "Eingänge einer Zelle", "b": synapsen}, {"n": "Ersetzbare Tätigkeiten", "b": iab},
               {"n": "Wie lange gibt es uns?", "b": zeitraum}, {"n": "Race Across America", "b": raam}]}
PS = dict(pruefstand=True)
ps_text = dict(txt("**Gleicher Maßstab für beide Seiten.** Oben steht, was Daten und Studien zu den Aussagen sagen. Hier steht, was auf Seiten von Staat und Behörden belegt ist. Das Gespräch berührt den Staat nur am Rand (Zukunftsdialog, Schule); deshalb ist dieser Teil kurz. Nur Punkte mit geprüfter Quelle."), **PS)
ps_staat = dict(tab(["🏛️ Staat und Institutionen im Prüfstand", "Was belegt ist 📚", "Quelle"],
    ["Expertendialog der Bundeskanzlerin", "Von Mai 2011 bis Mai 2012 beriet die Bundeskanzlerin mit 134 Fachleuten in Arbeitsgruppen von mindestens sechs Personen; der Ergebnisbericht von 2012 führt Hüther im Expertenverzeichnis. Was aus den Vorschlägen zum Lernen wurde, ist im geöffneten Teil nicht beschrieben ❓.", L("Bundesregierung, Bericht 2012", ZD)]), **PS)
ps_daten = dict(tab(["📉 Daten, die nicht erhoben wurden", "Was dazu belegt ist 📚", "Quelle"],
    ["Nachrichtennutzung und Informationsüberlastung", "Eine amtliche Erhebung dazu wurde nicht gefunden. Die gefundenen Zahlen stammen aus der Online-Befragung des Reuters Institute, für Deutschland ausgewertet vom Leibniz-Institut für Medienforschung (2024: 2.012 Befragte, YouGov).", L("Leibniz-HBI, Arbeitspapier 72", DNR24)],
    ["Zeitreihe Internetnutzung", "Die geöffnete Destatis-Tabelle (Stand 11.08.2020) endet mit dem Jahr 2020; ob und wo sie fortgeführt wird, wurde hier nicht geprüft ❓.", L("Destatis, IKT-Zeitvergleich", IKT)]), **PS)
ps_fragen = dict(abs_("Fragen", [
    "Welche Empfehlungen des Expertendialogs von 2011/12 zum Thema Lernen wurden umgesetzt, und wo ist das dokumentiert?",
    "Gibt es eine amtliche Erhebung, die Nachrichtennutzung und das Gefühl der Überlastung durch Informationen über Jahre vergleichbar misst?"]), **PS)
ps_stand = dict(abs_("⚖️ Stand der Belege", [
    "Belegt ist, worauf sich mehrere Aussagen Hüthers stützen können: Pflanzen reagieren im Versuch auf beschädigte Nachbarn, Vögel im V-Flug nutzen den Aufwind, Stress mindert die Leistung des präfrontalen Kortex, einfache Tätigkeiten werden zunehmend ersetzbar, Island und Griechenland überraschten bei Europameisterschaften.",
    "Ebenso belegt ist, wo die Daten anders aussehen: Kortex-Zellen haben im Mittel rund 7.000 Verbindungen statt drei, das Kartoffelwaschen begann bei einem Jungtier, Darwin sprach selbst vom „Kampf ums Dasein“, die Strecke des Race Across America ist rund 5.000 km lang, und ein Algorithmus-Wechsel änderte die Polarisierung in einem großen Versuch nicht.",
    "Offen bleiben das Veröffentlichungsdatum, der Name des Gastgebers, Hüthers Rolle im Zukunftsdialog, das gemeinte Radteam, das Bild vom „Reptilienhirn“ und die Wirkung der Botenstoffe.",
    "Ein Urteil, wer Recht hat, steht hier nicht. Die Bewertung bleibt bei dir."]), **PS)
offen = abs_("❓ Offen geblieben", [
    "Veröffentlichungsdatum des Videos (nicht gefunden; wohl 2022 oder später).",
    "Name des Gastgebers: Er fällt im Transkript nicht; vermutlich der Kanalinhaber Peter Samuel Jost.",
    "„Über 30 Bücher“ und Spiegel-Bestseller: nicht belegt; der Verlag nennt „mehrere Bestseller“.",
    "Wann und wie Hüther die DDR verließ: in der Kurzvita nicht genannt.",
    "Rolle des Hirnstamms bei Angriff, Flucht, Erstarrung: nicht eigens geprüft (das Schichtenmodell selbst siehe Abgleich).",
    "Liebe als Gegenmittel zur Angst: von Hüther selbst als Vermutung genannt.",
    "Beginn der Sesshaftwerdung vor rund 10.000 Jahren: nicht eigens geprüft.",
    "Spätere ideologische Nutzung von Darwins Theorie: nicht eigens geprüft.",
    "Hüthers Rolle im Zukunftsdialog (Kernexperte, Gruppe „Lernen“): im geöffneten Teil nicht belegt.",
    "Welches Thüringer Radteam beim Race Across America gemeint ist und wann es fuhr: nicht gefunden."])
def _links(*objs):
    aus, seh = [], set()
    def lauf(o):
        if isinstance(o, str):
            for t, u in re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", o):
                if u not in seh and u != URL: seh.add(u); aus.append([t, u])
        elif isinstance(o, dict): [lauf(v) for v in o.values()]
        elif isinstance(o, (list, tuple)): [lauf(v) for v in o]
    lauf(objs); return aus
quellen4 = {"typ": "quellen", "eintraege": [[VT, URL]] + _links(P, diagr4, internet, ps_staat, ps_daten, studien, personen, steck)}
r4 = R(K + "abgleich", G + ": Abgleich",
       txt("Zuerst die Diagramme, dann alle %d Punkte nach Themen, dann der Prüfstand für Staat und Institutionen. Oben steht jeweils die Aussage aus dem Gespräch, darunter Daten und Quelle. **Keine Empfehlung.**" % len(P)),
       diagr4, internet,
       {"typ": "bilanz", "k": K, "titel": "⚖️ Alle Punkte", "text": BT_TEXT, "punkte": P, "filter": True, "zu": True, "gruppen": True},
       ps_text,
       dict(klapp("🏛️ Staat und Institutionen im Prüfstand", "1 belegter Punkt mit Quelle", ps_staat), **PS),
       dict(klapp("📉 Daten, die nicht erhoben wurden", "2 Lücken: Nachrichtennutzung, Internet-Zeitreihe", ps_daten), **PS),
       dict(klapp("❓ Offene Fragen an die Institutionen", "2 Fragen, aus den Punkten abgeleitet", ps_fragen), **PS),
       ps_stand,
       klapp("❓ Offen geblieben", "was nicht belegt oder nicht geprüft werden konnte", offen),
       hin("Im Gespräch geht es viel um Angst und seelische Not. Hilfe in seelischen Krisen gibt die Telefonseelsorge, 0800 111 0 111, kostenlos und rund um die Uhr."),
       klapp("🔗 Quellen", "alle Links dieses Abgleichs", quellen4))

# ---------- Einbau bei A-13 (huether) vor „web“ (wiederholbar) ----------
h = open(Q).read()
m = re.search(r'(<script type="application/json" id="daten">)(.*?)(</script>)', h, re.S); d = json.loads(m.group(2))
U = next(x for x in d['autoren'] if x['id'] == AUTOR); neu = [r1, r2, r3, r4]; ids = [r['id'] for r in neu]
U['reiter'] = [r for r in U['reiter'] if r['id'] not in ids]
i = next(n for n, r in enumerate(U['reiter']) if r['id'] == 'web'); U['reiter'][i:i] = neu
qr = next((r for r in U['reiter'] if r['id'] == 'quellen'), None)
if qr:
    qb = next((b for b in qr['bloecke'] if b.get('typ') == 'quellen'), None)
    if qb is not None and not any(e[1] == URL for e in qb['eintraege']): qb['eintraege'].insert(min(1, len(qb['eintraege'])), [VT, URL])
h = h[:m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + h[m.end(2):]
open(Q, 'w').write(h); print('eingebaut:', ids, '·', len(P), 'Punkte', {k: sum(1 for p in P if p['st'] == k) for k in 'gtuo'}, '·', len(AB), 'Abschnitte')
