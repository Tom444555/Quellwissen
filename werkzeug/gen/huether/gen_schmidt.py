"""Hüther-Video „Hirnforscher: Darum bist du so müde“ (Kanal Tobias Schmidt, Kürzel schmidt).
Stand 03.12.2026: neuer Folgen-Aufbau (Überblick mit Themenfeldern, Diagramm-Reitern, Abgleich-Bilanz; Diagramme in den Abschnitten).
Aufruf aus dem Repo-Hauptordner:  python3 werkzeug/gen/huether/gen_schmidt.py  → schreibt die vier Reiter bei A-13 (huether) vor „web“.
Andere Quelle zum Testen:  QW_Q=<pfad>/test.html python3 …/gen_schmidt.py"""
import json, os, re, sys
sys.path.insert(0, 'werkzeug')
from bausteine import *

K = "schmidt"; G = "Schmidt"; AUTOR = "huether"
Q = os.environ.get('QW_Q', 'quelle/gruenwissen.html')
URL = "https://www.youtube.com/watch?v=qUF-m3zKcp4"
SCHULTZ = "https://doi.org/10.31887/DCNS.2016.18.1/wschultz"
CHARB = "https://doi.org/10.1016/j.neuropharm.2013.08.028"
GHITZA = "https://doi.org/10.1016/j.neubiorev.2009.11.009"
HEIMLER = "https://doi.org/10.1016/j.neubiorev.2020.06.034"
BROBERG = "https://doi.org/10.1111/j.1651-2227.2000.tb03094.x"
FLAH = "https://doi.org/10.1016/j.pedhc.2010.02.005"
SPEKA = "https://www.spektrum.de/news/viele-ursprungsgebiete-fuer-den-ackerbau/1200404"
MONTI = "https://www.monticello.org/encyclopedia/pursuit-happiness"
VT = "Video: Hirnforscher: Darum bist du so müde (Prof. Dr. Gerald Hüther) – Kanal Tobias Schmidt"
L = lambda t, u: "[%s](%s)" % (t, u)
ABG = "{{a:huether-" + K + "abgleich|Abgleich}}"
UNG = "{{a:huether-ungeskriptet|Gespräch bei {ungeskriptet}}}"

VITA = "https://www.handwerk.de/sites/default/files/2022-06/Gerald%20H%C3%BCther_Kurzvita.pdf"
DBIO = "https://www.deutsche-biographie.de/pnd11579722X.html"
AFOR = "https://austria-forum.org/af/AEIOU/Lorenz,_Konrad"
NOBEL = "https://www.nobelprize.org/prizes/medicine/1973/lorenz/biographical/"
DUBI = "https://link.springer.com/doi/10.1007/s10802-007-9195-3"
RUV = "https://www.ruv.de/presse/aengste-der-deutschen/aengste-der-deutschen-langzeitvergleich"
RUVPDF = "https://www.ruv.de/dam/jcr:e2147ce0-e345-4c43-9888-c8ed95f159f1/ruv-aengste25-grafiken-langzeit.2025-09-05-12-15-55.pdf"
GPG = "https://www.destatis.de/DE/Presse/Pressemitteilungen/2025/12/PD25_453_621.html"
GPGT = "https://www.destatis.de/DE/Themen/Arbeit/Verdienste/Verdienste-GenderPayGap/_inhalt.html"
KITA = "https://www.bmbfsfj.bund.de/resource/blob/288270/6a94b1a0be0e0390be322df5c1320019/kindertagesbetreuung-kompakt-ausbaustand-und-bedarf-2025-data.pdf"
KITAD = "https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Soziales/Kindertagesbetreuung/Tabellen/betreuungsquote.html"
VG = "https://www.frontiersin.org/articles/10.3389/fevo.2022.963568"
MPG = "https://www.mpg.de/20584072/feral-genius"
BION = "https://bionumbers.hms.harvard.edu/bionumber.aspx?id=108621"
KAPLAN = "https://www.uaf.edu/anlc/research-and-resources/resources/archives/inuit_snow_terms.php"
KANT = "https://germanhistorydocs.ghi-dc.org/pdf/deu/12_EnlightPhilos_Doc.2_German.pdf"
IPBES = "https://www.ipbes.net/news/Media-Release-Global-Assessment"
LEDER = "https://www.doi.org/10.1038/nature10190"

# ---------- Abgleich-Punkte (g deckt sich · t teils · u Unterschied · o offen) ----------
P = [
 dict(th="hirn", f="0:18", st="t", top=1, a="Das Gehirn verknüpft sich immer so, dass möglichst wenig Energie verbraucht wird.",
      s="Belegt ist der hohe Energiebedarf: Das Gehirn macht rund 2 % des Körpergewichts aus, verbraucht aber rund 20 % des Ruheumsatzes. Dass Energiesparen das ordnende Prinzip der Vernetzung ist, ist Hüthers Modell; eine Studie dazu wurde hier nicht geprüft ❓.",
      q=L("BioNumbers, nach Attwell und Laughlin 2001", BION)),
 dict(th="hirn", f="0:23", st="t", a="Findet man eine Lösung, werden Botenstoffe frei, die ähnlich wie Kokain und Heroin wirken, dazu Stoffe, die das Wachstum neuer Verknüpfungen fördern.",
      s="Laut Übersichtsarbeit (Schultz 2016) melden die meisten Dopamin-Nervenzellen im Mittelhirn eine Belohnung, die besser ausfällt als erwartet; das ist grundlegend für Lernen, und Suchtmittel verstärken dieses Signal. Das körpereigene Opioid-System gehört zum Belohnungskreis; Morphin und Heroin wirken vor allem über dessen μ-Rezeptor (Charbogne u. a. 2014). Der Wachstumsfaktor BDNF ist auch bei Erwachsenen wichtig für Lernen, Gedächtnis und synaptische Plastizität (Ghitza u. a. 2010). Dass diese Stoffe gerade beim Lösen eines Problems frei werden, untersucht keine dieser Arbeiten eigens ❓.",
      q=L("Schultz, Dialogues in Clinical Neuroscience 2016", SCHULTZ) + " · " + L("Charbogne u. a., Neuropharmacology 2014", CHARB) + " · " + L("Ghitza u. a., Neurosci Biobehav Rev 2010", GHITZA)),
 dict(th="hirn", f="0:50", st="t", a="Das menschliche Gehirn ist zeitlebens veränderbar; alte Lösungen lassen sich durch neue überschreiben.",
      s="Eine Übersichtsarbeit (Heimler und Amedi 2020) beschreibt: Die Formbarkeit des Gehirns nimmt mit dem Alter ab, lässt sich aber über die ganze Lebensspanne wieder anstoßen; auch Erwachsene bildeten nach gezieltem Training typische Spezialisierungen der Hirnrinde aus. Das „Überschreiben“ alter Lösungen ist Hüthers Bild [seine Sicht].",
      q=L("Heimler und Amedi, Neurosci Biobehav Rev 2020", HEIMLER)),
 dict(th="hirn", f="0:04", st="t", a="Hüther war 20 oder 30 Jahre experimenteller Hirnforscher im Labor, sein Gebiet war das serotonerge System.",
      s="Die Kurzvita nennt Forschung am Max-Planck-Institut für experimentelle Medizin in Göttingen, die Habilitation an der Medizinischen Fakultät und eine Tätigkeit an der Psychiatrischen Klinik der Universität Göttingen. Dauer und Forschungsschwerpunkt stehen dort nicht ❓.",
      q=L("Kurzvita Gerald Hüther", VITA)),
 dict(th="kind", f="0:10", st="g", a="Konrad Lorenz war Verhaltensforscher und Nobelpreisträger.",
      s="Stimmt. Lorenz erhielt 1973 den Nobelpreis für Physiologie oder Medizin, zusammen mit Karl von Frisch und Nikolaas Tinbergen.",
      q=L("Austria-Forum", AFOR)),
 dict(th="kind", f="0:10", st="u", top=1, a="Lorenz’ Vater war Experte für Käferkunde und ließ den fünfjährigen Konrad den Junikäfer selbst im Buch suchen.",
      s="Der Vater, Adolf Lorenz, war ein bekannter orthopädischer Chirurg. In Lorenz’ eigenem Lebenslauf für das Nobelkomitee kommt die Käfergeschichte nicht vor; er erzählt dort von einem Regenwurm und von „Nils Holgersson“. Ob die Geschichte anderswo überliefert ist, bleibt offen ❓.",
      q=L("Austria-Forum", AFOR) + " · " + L("Lorenz, Lebenslauf beim Nobelpreis", NOBEL)),
 dict(th="kind", f="0:18", st="t", top=1, a="Kinder übernehmen die Ängste ihrer Eltern, etwa vor Spinnen und Schlangen.",
      s="Ein Versuch mit 71 Kleinkindern zeigt den Mechanismus: Reagierte die Mutter mit ängstlicher Miene auf ein Spielzeug, mieden die Kinder es danach eher – bei Gummispinne und -schlange ebenso wie bei Gummipilz und -blume. Es ging um kurzfristiges Lernen im Labor; wie oft eine dauerhafte Angst so entsteht, zeigt die Studie nicht.",
      q=L("Dubi u. a. 2008", DUBI)),
 dict(th="kind", f="0:32", st="t", a="Bindungsforscher wissen: Fehlt der sichere Hafen der Eltern, erlischt bei Kindern die Neugier.",
      s="Nach der Bindungstheorie (Bowlby, Ainsworth) dient die Bezugsperson dem Kind als sichere Basis, von der aus es die Welt erkundet; nicht alle Kinder können ihre Bezugsperson so nutzen (Broberg 2000). Sicher gebundene Kinder zeigen im Schnitt günstigere Verläufe in Denken, Sozialverhalten und Verhalten (Übersicht 2011). Dass die Neugier ohne sichere Basis ganz „erlischt“, sagen die geprüften Übersichten nicht ❓.",
      q=L("Broberg, Acta Paediatrica 2000", BROBERG) + " · " + L("Flaherty und Sadler, J Pediatr Health Care 2011", FLAH)),
 dict(th="angst", f="0:27", st="u", top=1, a="Das Ausmaß an Verunsicherung und Angst in unserer Gesellschaft war noch nie so stark.",
      s="Die jährliche R+V-Befragung zeigt keinen Höchststand: Der Angstindex lag 2025 bei 37 % und 2026 bei 38 %, die höchsten Werte gab es 2003 und 2016 (je 52 %). Die Umfrage misst aber geäußerte Sorgen; Hüther spricht ausdrücklich von Angst, die Menschen verdrängen und nicht mehr spüren – die erfasst keine Befragung.",
      q=L("R+V, Langzeitvergleich", RUV) + " · " + L("R+V, Grafiken 2025", RUVPDF)),
 dict(th="wett", f="0:41", st="t", a="Seit der Sesshaftwerdung vor wohl 10.000 Jahren will in jeder Generation einer dem anderen überlegen sein.",
      s="Laut Spektrum der Wissenschaft (2013) begannen Menschen vor gut 10.000 Jahren in Südwestasien, sich dauerhaft an einem Ort niederzulassen. Dass der Wettbewerb um Überlegenheit damit beginnt, ist seine Deutung [seine Sicht].",
      q=L("Spektrum der Wissenschaft, 2013", SPEKA)),
 dict(th="wett", f="0:42", st="o", a="Schulen und Kitas mit Gruppen eines Jahrgangs sind „Zuchtanstalten für Wettbewerb“; in altersgemischten Gruppen gebe es das Überlegen-sein-wollen nicht.",
      s="❓ Studien zu altersgemischtem Lernen wurden hier nicht geprüft. Die Aussage bleibt als seine Sicht stehen.",
      q="–"),
 dict(th="wett", f="0:47", st="o", a="In Familien mit wenig sozialer Anerkennung gibt es das meiste Plastikspielzeug, manchmal schon Alkohol mit 12.",
      s="❓ Daten dazu wurden nicht geprüft. Eine Erhebung zu Spielzeug nach sozialer Lage wurde nicht gesucht.",
      q="–"),
 dict(th="wett", f="0:48", st="g", top=1, a="Es gibt nicht genug Krippenplätze – so klagten viele (von Hüther als Beispiel für Schuldzuweisung an den Staat genannt).",
      s="Die Lücke ist belegt: 2025 besuchten 37,8 % der unter Dreijährigen eine Kita oder Tagespflege, gewünscht hatten das 49,3 % der Eltern – 11,5 Prozentpunkte Unterschied. 2006 lag die Quote erst bei 13,6 %.",
      q=L("Bundesfamilienministerium, Kindertagesbetreuung Kompakt 2025", KITA)),
 dict(th="wett", f="0:49", st="g", a="Frauen und Männer werden unterschiedlich bezahlt (im Gespräch: „Gender Gap“) – ebenfalls als Beispiel für Schuldzuweisung genannt.",
      s="Den Unterschied gibt es: 2025 verdienten Frauen je Stunde brutto 22,81 Euro, Männer 27,05 Euro – 16 % weniger. Bei vergleichbarer Tätigkeit, Qualifikation und Erwerbsbiografie bleiben 6 %.",
      q=L("Destatis, 16.12.2025", GPG)),
 dict(th="liebe", f="1:15", st="o", a="Die meisten Psychologen würden sagen: Wer Liebe nicht erfahren hat, kann sie nie erleben.",
      s="❓ Eine Umfrage oder Übersicht zur Haltung „der meisten Psychologen“ wurde nicht gefunden. Hüther widerspricht dieser Haltung [seine Sicht].",
      q="–"),
 dict(th="evo", f="1:19", st="t", top=1, a="Jäger und Sammler hatten ein größeres Gehirn als die Menschen der Neuzeit.",
      s="Darüber wird in der Fachwelt gestritten. Eine Arbeit von 2021 (DeSilva u. a.) sah eine Abnahme seit rund 3.000 Jahren. Eine Nachprüfung von 2022 fand keinen solchen Wendepunkt und beschreibt die Hirngröße des modernen Menschen über 300.000 Jahre als bemerkenswert stabil.",
      q=L("Villmoare und Grabowski 2022", VG)),
 dict(th="evo", f="1:19", st="t", top=1, a="Verwilderte Hausesel in Südamerika haben schon nach zwei, drei Generationen ein fast ein Drittel größeres Gehirn als ihre Artgenossen im Stall.",
      s="Den Domestikationseffekt gibt es: Zuchtnerze haben ein um 25 % kleineres Gehirn als wilde. Lange galt das als Einbahnstraße; verwilderte Nerze erreichten erst nach rund 50 Generationen wieder fast die Wildgröße. Daten zu verwilderten Eseln wurden nicht gefunden ❓.",
      q=L("Max-Planck-Gesellschaft, 05.07.2023", MPG)),
 dict(th="evo", f="1:30", st="t", a="Inuit können 35 verschiedene Sorten Schnee auseinanderhalten.",
      s="Die Zahl ist nicht belegt. Laut Alaska Native Language Center sind Zahlen wie neun oder hundert in Medien frei erfunden; Boas nannte 1911 vier Begriffe, für Zentral-Alaska-Yupik zählt man je nach Zählweise ein bis zwei Dutzend. Der Wortschatz für Schnee und Eis gilt dort zugleich als reich.",
      q=L("Kaplan, Alaska Native Language Center", KAPLAN)),
 dict(th="evo", f="1:34", st="g", a="„Selbstverschuldete Unmündigkeit“ hat Kant das genannt.",
      s="Stimmt. Der erste Satz von Kants Aufsatz von 1784 lautet: „Aufklärung ist der Ausgang des Menschen aus seiner selbst verschuldeten Unmündigkeit.“",
      q=L("Kant 1784, Volltext bei GHI", KANT)),
 dict(th="evo", f="1:33", st="g", top=1, a="Arten sterben; wir machen die Vielfalt und die Schönheit kaputt.",
      s="Der Weltbiodiversitätsrat schrieb 2019: Rund 1 Million Tier- und Pflanzenarten sind vom Aussterben bedroht, etwa 75 % der Landfläche und 66 % der Meeresfläche sind stark verändert. Wichtigste Ursache ist die Nutzung von Land und Meer.",
      q=L("IPBES, 06.05.2019", IPBES)),
 dict(th="hirn", f="0:19", st="u", a="„Pursuit of Happiness“ steht in der amerikanischen Verfassung.",
      s="Die Wendung „Life, Liberty and the pursuit of Happiness“ steht in der Unabhängigkeitserklärung der USA von 1776 (Thomas Jefferson Foundation, Monticello). Die Seite ordnet sie diesem Dokument zu, nicht der Verfassung.",
      q=L("Thomas Jefferson Foundation (Monticello): Pursuit of Happiness", MONTI)),
 dict(th="r", f="1:42", st="t", a="In großen Städten prasseln so viele Reize auf einen ein, dass man innerlich abstumpfen müsse.",
      s="Eine Hirnstudie von 2011 fand bei Stadtbewohnern eine stärkere Reaktion der Amygdala auf sozialen Stress; laut Studie sind Angst- und Stimmungsstörungen in Städten häufiger. Ob Menschen dort „abstumpfen“, untersucht sie nicht.",
      q=L("Lederbogen u. a. 2011", LEDER)),
 dict(th="r", f="1:39", st="g", a="„Du bist jetzt 75“, sagt der Gastgeber.",
      s="Passt: Hüther wurde 1951 in Emleben geboren. Damit wurde er 2026 75 Jahre alt [Ergänzung].",
      q=L("Deutsche Biographie", DBIO)),
 dict(th="r", f="1:44", st="o", a="Nonnen brachten den Wein ins Werratal; als die Reben eingingen, gab es Prämien für Süßkirschen.",
      s="❓ Nicht geprüft. Auch die Angaben zu den Brüdern Grimm in den Spinnstuben und zum Frau-Holle-Teich bleiben offen.",
      q="–"),
]
_RF = ["hirn", "kind", "angst", "wett", "aus", "liebe", "evo", "r"]
P.sort(key=lambda p: (_RF.index(p["th"]), int(p["f"].split(":")[0]) * 60 + int(p["f"].split(":")[1])))
zaehl = lambda th: {k: sum(1 for p in P if p["th"] == th and p["st"] == k) for k in "gtuo"}

# ---------- Diagramme ----------
hirnenergie = {"typ": "groessen", "titel": "🧠 Gehirn: Gewicht und Energie", "einheit": "%",
    "zeilen": [
     {"n": "Anteil am Körpergewicht", "w": 2, "wt": "rund 2 %", "art": "b"},
     {"n": "Anteil am Energieverbrauch in Ruhe", "w": 20, "wt": "rund 20 %", "art": "b", "u": "Hüther: Das Gehirn sucht deshalb den sparsamsten Weg [seine Sicht]"}],
    "quelle": L("BioNumbers, nach Attwell und Laughlin 2001", BION),
    "hinweis": "Werte für erwachsene Menschen. Dass das Gehirn sich nach dem Energiesparen ordnet, ist Hüthers Modell [0:18]."}
esel = {"typ": "groessen", "titel": "🫏 Hirngröße: Haus- und Wildtier", "einheit": "%",
    "zeilen": [
     {"n": "verwilderte Hausesel gegenüber Stall-Eseln (laut Hüther)", "w": 33, "wt": "fast ein Drittel", "art": "a", "u": "nach „zwei, drei Generationen“ [1:19]; ❓ Daten nicht gefunden"},
     {"n": "Zuchtnerze kleiner als wilde Nerze", "w": 25, "wt": "25 %", "art": "b", "u": "verwilderte Nerze: nach rund 50 Generationen fast wieder Wildgröße"}],
    "quelle": L("Max-Planck-Gesellschaft, 05.07.2023", MPG),
    "hinweis": "Laut Max-Planck-Gesellschaft galt die kleinere Hirngröße von Haustieren lange als nicht umkehrbar; der Nerz ist eine Ausnahme."}
schnee = {"typ": "groessen", "titel": "❄️ Wörter für Schnee", "einheit": "Wörter",
    "zeilen": [
     {"n": "„Sorten Schnee“ bei den Inuit laut Hüther", "w": 35, "wt": "35", "art": "a"},
     {"n": "in der Schweiz laut Hüther", "w": 3, "wt": "drei", "art": "a"},
     {"n": "Boas 1911, eine Inuktitut-Mundart", "w": 4, "wt": "4", "art": "b"},
     {"n": "Zentral-Alaska-Yupik, je nach Zählweise", "w": 18, "wt": "ein bis zwei Dutzend", "art": "b", "u": "Balken zeigt die Mitte der Spanne"},
     {"n": "höchste Zahl in Medien (frei erfunden)", "w": 100, "wt": "100", "art": "b"}],
    "quelle": L("Kaplan, Alaska Native Language Center", KAPLAN),
    "hinweis": "Wie viele „Wörter“ es sind, hängt davon ab, ob man Wurzeln oder abgeleitete Formen zählt."}
kita = {"typ": "groessen", "titel": "🧸 Kita-Plätze für unter 3-Jährige", "einheit": "%",
    "zeilen": [
     {"n": "betreut 2006", "w": 13.6, "wt": "13,6 %", "art": "b"},
     {"n": "betreut 2025", "w": 37.8, "wt": "37,8 %", "art": "b"},
     {"n": "betreut 2026 (Destatis, Stichtag 1. März)", "w": 37.2, "wt": "37,2 %", "art": "b"},
     {"n": "Bedarf der Eltern 2025", "w": 49.3, "wt": "49,3 %", "art": "b"}],
    "quelle": L("Bundesfamilienministerium, Kompakt 2025", KITA) + " · " + L("Destatis, Betreuungsquote", KITAD),
    "hinweis": "Anteil an allen Kindern unter 3 Jahren. Die Werte von 2025 und 2026 stammen aus zwei Veröffentlichungen und können auf verschiedenen Bevölkerungszahlen beruhen."}
lohn = {"typ": "groessen", "titel": "💶 Verdienstabstand 2025", "einheit": "%",
    "zeilen": [
     {"n": "unbereinigt (alle Frauen und Männer)", "w": 16, "wt": "16 %", "art": "b", "u": "22,81 gegen 27,05 Euro brutto je Stunde"},
     {"n": "bereinigt (vergleichbare Tätigkeit und Laufbahn)", "w": 6, "wt": "6 %", "art": "b"}],
    "quelle": L("Destatis, 16.12.2025", GPG),
    "hinweis": "Im Gespräch nur als Stichwort „Gender Gap“ genannt [0:49], ohne Zahl."}
natur = {"typ": "groessen", "titel": "🌍 Natur unter Druck (IPBES 2019)", "einheit": "%",
    "zeilen": [
     {"n": "Landfläche stark verändert", "w": 75, "wt": "etwa 75 %", "art": "b"},
     {"n": "Meeresfläche stark verändert", "w": 66, "wt": "etwa 66 %", "art": "b"},
     {"n": "Rückgang einheimischer Arten seit 1900 (meiste Landlebensräume)", "w": 20, "wt": "mindestens 20 %", "art": "b"}],
    "quelle": L("IPBES, 06.05.2019", IPBES),
    "hinweis": "Dazu rund 1 Million bedrohte Tier- und Pflanzenarten. Hüther: „Wir machen die Vielfalt kaputt“ [1:33]."}
angst = {"typ": "kurs", "id": "huether-" + K + "-angst", "titel": "📈 Angstindex der R+V-Befragung (%)",
    "reihen": [{"name": "Angstindex (Durchschnitt aller abgefragten Ängste)", "kurz": "Angstindex", "einheit": "%", "dez": 0, "hoeherGut": None,
                "punkte": [[1992, 38], [1994, 39], [1996, 45], [1998, 44], [2000, 41], [2002, 44], [2003, 52], [2004, 49], [2006, 46], [2008, 45],
                           [2010, 51], [2012, 45], [2014, 42], [2016, 52], [2018, 47], [2019, 39], [2020, 37], [2021, 36], [2022, 42], [2023, 45],
                           [2024, 42], [2025, 37], [2026, 38]]}],
    "hoeherGut": None, "vergleich": False,
    "quelle": L("R+V, Langzeit-Grafik 2025", RUVPDF) + " · " + L("R+V, Langzeitvergleich (Wert 2026)", RUV) + " – abgerufen 03.12.2026",
    "hinweis": "Bezug zum Gespräch [0:27]: Verunsicherung und Angst seien „noch nie so stark“ gewesen. Die Werte bis 2025 sind aus der Grafik der R+V übernommen; die Befragung ist privat finanziert und misst geäußerte Sorgen, keine Angsterkrankungen."}

# ---------- Reiter 1: Überblick ----------
NAB = 28
kopf = {"typ": "folge", "k": K, "kompakt": True, "art": "Gespräch", "kanal": "Tobias Schmidt",
    "titel": "Hirnforscher: Darum bist du so müde", "gast": "Gerald Hüther",
    "rolle": "Neurobiologe, Autor, Vorstand der Akademie für Potentialentfaltung – im Gespräch mit Tobias Schmidt",
    "datum": "2026 ❓", "dauer": "1 Std. 48 Min.", "url": URL,
    "thema": "Wie das Gehirn Lösungen speichert, warum Wettbewerb und verdrängte Angst müde machen, was Liebe für Hüther bedeutet – und wie man aus dem Hamsterrad herauskommt.",
    "kacheln": [["7", "Themen"], [str(len(P)), "Abgleich-Punkte"], ["7", "Diagramme"], [str(NAB), "Abschnitte"]],
    "wege": [[K + "ab", "📖", "Gespräch", "%d Abschnitte zum Aufklappen" % NAB], [K + "zeit", "🗓", "Zeitachse", "Ereignisse, Personen, Studien, Begriffe, Zahlen"], [K + "abgleich", "⚖️", "Abgleich", "alle Punkte, Diagramme, Prüfstand"]]}

kurz = abs_("⚡ In 30 Sekunden", [
    "**Gehirn:** Es sucht den sparsamsten Weg und speichert Lösungen, nicht Probleme [seine Sicht]. Daten: Es braucht rund 20 % der Energie in Ruhe.",
    "**Müde und gefangen:** Viele verdrängen ihre Angst, stecken im Hamsterrad aus Wettbewerb und Funktionieren; die Frage „Tut mir das gut?“ öffne den Blick [seine Sicht].",
    "**Liebe:** für Hüther das bedingungslose Interesse an der Entfaltung des anderen – alles andere sei Abhängigkeit oder Geschäft.",
    "**Abgleich:** Krippenlücke und Artensterben sind belegt; Angst auf Rekordhoch, 35 Schneewörter und Lorenz’ Käfer-Vater nicht."])

TH = [{"k": "hirn", "n": "Gehirn und Lernen"}, {"k": "kind", "n": "Kindheit und Bindung"}, {"k": "angst", "n": "Angst und Anpassung"},
      {"k": "wett", "n": "Wettbewerb und Schuld"}, {"k": "aus", "n": "Raus aus dem Hamsterrad"}, {"k": "liebe", "n": "Liebe"},
      {"k": "evo", "n": "Evolution und Menschheit"}, {"k": "r", "n": "Einstieg und Schluss"}]

def A(titel, von, bis, th, liste, dazu=None):
    liste = [re.sub(r"\s*\[\d:\d\d(?:–\d:\d\d)?\](?=[.!?]?$)", "", liste[0])] + liste[1:]   # Kopfzeile bekommt den Sprung von selbst
    b = {"typ": "abschnitt", "titel": "%s [%s–%s]" % (titel, von, bis), "th": th, "liste": liste}
    if dazu: b["dazu"] = dazu
    return b

AB = [
 A("🎬 Vorschau und Begrüßung", "0:00", "0:02", "r", [
    "Das Video beginnt mit Ausschnitten aus dem späteren Gespräch: Liebe und Abhängigkeit, Pippi Langstrumpf, ein möglicher großer Krieg, „lange lebendig bleiben“.",
    "📌 Tobias Schmidt stellt Hüther als Entwicklungsbiologen und Hirnforscher, Bestseller-Autor und Berater von Politik und Unternehmen vor; er beschäftige sich „seit über 75 Jahren mit dem Menschsein“ [0:02].",
    "📌 Hüther: Er möge Menschen, auch „die Querköpfe“ und „die Sonderbaren“ – für ihn eine „bunte Wiese“ [0:02].",
    "❓ Den Namen des Podcasts geben die automatischen Untertitel als „Pfadenbuch-Podcast“ wieder [unklar] [0:01]."]),
 A("🦋 Vielfalt, Rosinen und der ganze Kuchen", "0:02", "0:06", "evo", [
    "Aus dem Biologiestudium: Evolution sei darauf ausgelegt, Vielfalt zu erzeugen. Der Mensch lege aber selbst fest, wer als erfolgreich gilt – „als ob die Schmetterlinge selbst festlegen, wer der schönste ist“ [seine Sicht].",
    "📌 Er sei 20 oder 30 Jahre experimenteller Hirnforscher gewesen, fasziniert vom serotonergen System mit dem Nucleus raphe im Hirnstamm [0:04].",
    "📌 Wer sich in Einzelheiten verliert, werde zum „Rosinensammler“ und verliere den Kuchen aus dem Blick; ihm gehe es um das Zusammenwirken [0:05].",
    "🔗 Was die Kurzvita über seine Forschung sagt: " + ABG + "."]),
 A("🍎 Dorfkindheit und Spalierobst", "0:06", "0:10", "kind", [
    "Jeder Mensch komme mit zwei Grundbedürfnissen zur Welt: verbunden zu sein und zugleich autonom und frei zu werden – dazu Entdeckerfreude und Gestaltungslust [seine Sicht].",
    "📌 Er wuchs in den 1950er Jahren auf dem Dorf auf; ein alter Lehrer unterrichtete die Klassen 1 bis 4 in einem Raum, die Eltern mussten aufs Feld [0:07–0:08].",
    "📌 Ein Obstbauer in Südtirol nannte das Festbinden der Äste am Draht „Erziehung“, das Abschneiden abweichender Äste „Erziehungsschnitt“ [0:09].",
    "💬 „Was für ein Glück, dass in den 50er Jahren für Erziehung nicht so viel Zeit war.“ [0:09]",
    "📚 [Ergänzung] Laut Deutscher Biographie wurde Hüther 1951 in Emleben geboren."]),
 A("🪲 Konrad Lorenz und der Junikäfer", "0:10", "0:14", "kind", [
    "Hüther erzählt eine Geschichte über den fünfjährigen Konrad Lorenz: Der Vater, „ein Experte für Käferkunde“, schickt ihn mit dem Käfer zum Bestimmungsbuch, statt ihm die Antwort zu sagen.",
    "📌 Der Junge findet den Junikäfer und auch den lateinischen Namen [„Amphimallus solstitialis“, nach Gehör, unklar] – der Vater lobt ihn [0:11–0:12].",
    "💬 „Nicht dem Kind erzählen, was du weißt“ – sondern es selbst Antworten finden lassen. [0:12]",
    "📌 Wer mit Antworten auf nie gestellte Fragen abgefertigt werde, höre auf zu fragen und begnüge sich mit „zehn Rosinen“ [0:13–0:14].",
    "🔗 Der Vater war laut Austria-Forum orthopädischer Chirurg – mehr im " + ABG + "."]),
 A("🏚️ Kindergruppe, Nachkriegseltern und die eigene Bewertung", "0:14", "0:18", "kind", [
    "Die Kinder zogen altersgemischt los und entdeckten die Welt; es gab feste Regeln, etwa kein Feuer – im Dorf waren schon zweimal Scheunen durch zündelnde Kinder abgebrannt [0:15].",
    "📌 Die Nachkriegseltern seien „zutiefst enttäuscht und verängstigt und gedemütigt“ gewesen; er erinnert sich, dass sich im Dorf Menschen das Leben nahmen [0:16] (Hilfehinweis im Abgleich).",
    "📌 **Gegenfrage des Gastgebers:** Man könne dieselbe Kindheit auch als Grund erzählen, warum das Leben schlecht verlaufen sei – ihn scheine das nicht belastet zu haben [0:16].",
    "📌 Hüther: Genau darum gehe es – dieselbe Lage mache dem einen Angst, für den anderen sei sie eine Herausforderung; entscheidend sei die subjektive Bewertung [0:17].",
    "📌 Kinder mit Angst vor Spinnen oder Schlangen hätten meist ein Elternteil mit derselben Angst – sie übernähmen die Lösungen der Eltern [0:18].",
    "🔗 Ein Versuch mit 71 Kleinkindern dazu steht im " + ABG + "."]),
 A("🧠 Energiesparen, Kohärenz und gespeicherte Lösungen", "0:18", "0:24", "hirn", [
    "Das Gehirn baue Verknüpfungen immer so, dass möglichst wenig Energie verbraucht wird; am besten sei es, wenn Altes und Neues, Denken, Fühlen und Handeln zusammenpassen – Hüther nennt das **kohärent** [seine Sicht].",
    "📌 Einen Zustand völliger Kohärenz gebe es nicht – weder als „Pursuit of Happiness“ noch als Paradies oder Schlaraffenland; schon das Öffnen der Augen sei eine Störung [0:19–0:21].",
    "📌 Unerwartetes erzeuge Unruhe, die sich bis zur Amygdala ausbreite: Herzrasen, weiche Knie, Schweiß [0:21].",
    "📌 Findet man eine Lösung, werde Energie frei; Belohnungszentren springen an, Botenstoffe „so ähnlich wie Kokain und Heroin“ würden ausgeschüttet, dazu Stoffe, die neue Verknüpfungen „düngen“ [0:23].",
    "💬 „Das Hirn merkt sich nicht die Probleme. Es lernt, merkt sich die Lösungen.“ [0:24]",
    "📚 [Ergänzung] Das Gehirn macht rund 2 % des Körpergewichts aus und verbraucht rund 20 % der Energie in Ruhe (BioNumbers). Zu Botenstoffen und Plastizität: ❓ im " + ABG + " offen."], [hirnenergie]),
 A("🧭 Innere Haltung – und Trump als Beispiel", "0:24", "0:27", "angst", [
    "Aus der Erfahrung, dass „es irgendwie immer wieder geht“, entstehe eine innere Haltung; mit ihr könne er seine Kindheit schön nennen, die ein anderer als Trauma erzählen würde [seine Sicht].",
    "📌 Wer Problemen mit „oh Gott, oh Gott“ begegne, verliere eher; wer an sich glaube, stürze sich hinein [0:25–0:26].",
    "📌 Als Beispiel für jemanden, der an sein Gelingen glaubt, nennt Hüther Donald Trump; zu viel Glaube an sich sei „nicht immer nur gut“ [0:26].",
    "📌 **Widerspruch des Gastgebers:** Er hätte eher vermutet, Trump habe als Kind „oft auf die Mütze gekriegt“ und müsse es der Welt beweisen [0:27]. Hüther greift das im nächsten Abschnitt auf.",
    "❓ Beides sind Vermutungen im Gespräch; Hüthers weitergehende Deutung zu Trumps Kindheit ist hier weggelassen."]),
 A("😟 Verdrängte Angst und Kontrolle", "0:27", "0:31", "angst", [
    "Hüther: Es gebe heute ein Ausmaß an Verunsicherung und Angst, das „noch nie so stark gewesen“ sei – doch viele sagten, sie hätten keine Angst [seine Sicht].",
    "📌 Sie hätten Strategien gefunden, die Angst nicht zu spüren: verdrängen, sich einreden, alles kontrollieren – wie in der Corona-Zeit, als man versucht habe, alles im Griff zu haben [0:28].",
    "📌 Wer kontrolliert, bekomme die nächste Angst: vor denen, die sich der Kontrolle nicht anschließen [0:28–0:29].",
    "📌 Ein Kind, das nur gesehen wird, wenn es etwas leistet, finde eine „Kompensationslösung“: der Welt zeigen, was für ein toller Typ es ist. Das sei kein Zeichen einer glücklichen Kindheit [0:29–0:31].",
    "🔗 Was die jährliche R+V-Befragung zur Angst zeigt (Verlaufsdiagramm): " + ABG + "."]),
 A("⚓ Sicherer Hafen und Liebe als Interesse", "0:31", "0:34", "kind", [
    "„Kaum einer“ sei groß geworden, ohne zu spüren, dass er so, wie er ist, anderen nicht gefällt; deshalb seien alle ständig dabei, es anderen recht zu machen [seine Sicht].",
    "📌 Bindungsforscher wüssten: Fehlt der sichere Hafen der Eltern, erlösche bei Kindern die Neugier – wie ein Schiff, das weiß, dass hinten kein Hafen mehr ist [0:32–0:33].",
    "📌 Kluge Eltern nähmen ihr Kind an, wie es ist – das sei Liebe, das „unbedingte Interesse an der Entfaltung dieses Kindes“ –, und ließen es dann los: Ruder, Paddel, Kompass, „und jetzt fahr“ [0:33–0:34].",
    "❓ Die Aussage zur Bindungsforschung ist im " + ABG + " nicht geprüft."]),
 A("🧦 Pippi Langstrumpf, Vielfalt und das Gendern", "0:34", "0:39", "angst", [
    "Gegen „Rattenfänger“ und digitale Medien helfe kein Aufhalten, sondern nur: Kinder stark machen – „kleine Pippi Langstrumpfs“, die sich nicht unterkriegen lassen [seine Sicht].",
    "📌 Die Evolution brauche Vielfalt, also auch Menschen, die nicht mitlaufen [0:35].",
    "📌 Ein Beispiel nennt er zunächst nicht, aus Sorge vor einem „Shitstorm“; dann: Das Gendern mache seine Sprache unverständlich, „die ganze Poesie geht weg“ [0:36–0:37].",
    "📌 **Gegenfrage des Gastgebers:** Gebe es nicht längst eine Gegenbewegung? Hüther: „Gott sei Dank“ – und eigentlich sage er ohnehin, was er denke [0:37–0:38].",
    "📌 Ihn beschäftige ein „moralischer Imperativ“, mit dem geprüft werde, ob man noch dazugehört [0:38]."]),
 A("🏫 Wettbewerb seit der Sesshaftwerdung", "0:39", "0:44", "wett", [
    "Warum haben Menschen eine Kultur entwickelt, in der man ständig verletzt wird, statt einer Vertrauenskultur? Für Hüther eine Folge von Sesshaftwerdung und Besitz, „wahrscheinlich seit 10.000 Jahren“ [seine Sicht].",
    "📌 In altersgemischten Gruppen sei Angeben sinnlos: Ein Zwölfjähriger, der einem Fünfjährigen zeigt, dass er auf Bäume klettern kann, mache sich lächerlich [0:40–0:41].",
    "📌 Wettbewerb brauche man, wenn einem nicht die Menschen, sondern die Ergebnisse wichtig sind – wie beim Spalierobst die Äpfel [0:42].",
    "💬 Schulen mit Gruppen eines Alters seien „Zuchtanstalten für Wettbewerb“. [0:42]",
    "📌 Die Hälfte der Wähler glaube, ohne Wettbewerb und Druck gehe nichts; Zeugnisse seien „Flaschenhälse“, und man berufe sich auf Darwin [0:43–0:44].",
    "❓ Studien zu altersgemischtem Lernen sind im " + ABG + " nicht geprüft."]),
 A("🦌 Hirsche, Markt und Verlierer", "0:44", "0:47", "wett", [
    "**Gegenfrage des Gastgebers:** Kriegen Tiere das besser hin? Hüther: Tiere konkurrieren, aber nur mit Grund – Hirsche in der Brunft um die Hirschkuh; danach sei Schluss [0:44–0:45].",
    "📌 Wettbewerb entstehe bei knappen Gütern; für die Entfaltung des Menschen brauche man ihn nicht, wohl aber für den Markt und neue Produkte [seine Sicht] [0:45–0:46].",
    "📌 Der Markt brauche sogar Verlierer: Je mehr unglückliche Menschen, desto größer die Nachfrage nach „unsinnigen Sachen“ [0:46].",
    "📌 Beispiel: In Familien mit wenig sozialer Anerkennung gebe es das meiste Plastikspielzeug, Süßes, Freizeitpark, „vielleicht auch schon mal Alkohol mit 12“ [0:46–0:47]. ❓ nicht geprüft"]),
 A("👩‍💼 Berufstätige Mütter und die Schuldfrage", "0:47", "0:50", "wett", [
    "**Frage des Gastgebers** aus Sicht einer berufstätigen Mutter: Die Theorie klinge gut – aber wie soll das heute gehen?",
    "📌 Hüther: Wer arbeiten gehen will oder muss, solle es tun – „aber bitte, hör auf, dich zu beschweren“; eine unzufriedene Mutter nütze dem Kind nicht [seine Sicht] [0:48].",
    "📌 Man suche die Schuld woanders: beim Staat, weil es zu wenige Krippenplätze gebe, beim „Gender Gap“, bei den Männern [0:48–0:49].",
    "📌 So laufe die Wirtschaft: Danach brauche man einen Urlaub, „möglichst weit weg“ [0:49].",
    "📚 [Ergänzung] Die Krippenlücke ist belegt: 2025 waren 37,8 % der unter Dreijährigen betreut, 49,3 % der Eltern wünschten es (Diagramm). Zum Verdienstabstand: " + ABG + "."], [kita]),
 A("🌱 Lebenslang veränderbar – raus aus dem Schlamm", "0:50", "0:54", "aus", [
    "„Sind wir noch zu retten?“ – „Natürlich“: Das menschliche Gehirn sei zeitlebens veränderbar; neue Erfahrungen schaffen neue Vernetzungen, die alte Muster überschreiben [seine Sicht].",
    "📌 Er habe eine „Akademie für Entwicklungshilfe“ aufgebaut [so in den Untertiteln; gemeint ist wohl die Akademie für Potentialentfaltung ❓] [0:50].",
    "📌 Weil das Alte Energie spart, blieben viele in Partnerschaft oder Beruf „im Schlamm“ sitzen – am Ufer könnte es ja kalt sein [0:51–0:52].",
    "📌 Der Ausweg: den Blick öffnen, etwa nachmittags im Wald oder auf einer Wiese, und merken, dass man Teil des Ganzen ist [0:53].",
    "💬 „Aus diesem Hamsterrad … muss man einfach ab und zu mal raus.“ [0:54]"]),
 A("❓ „Tut mir das gut?“", "0:54", "0:57", "aus", [
    "Die einfachste Lösung, die er kenne: bei allem, was man tut, kurz fragen, ob es einem guttut [seine Sicht].",
    "📌 Man werde merken, wie viel man tut, was nicht guttut: Gespräche mit Menschen, die man nicht mag, „weißes Teigzeug“ vom Bäcker, Essen auf der Straße oder spät am Abend [0:55].",
    "📌 Das Gerät nicht automatisch einschalten – dann sei plötzlich der ganze Abend frei: spazieren, tanzen, Kerzen, Gespräche [0:55–0:56].",
    "📌 Wer sich ab und zu etwas Gutes tut, erlebe sich wieder als Gestalter seines Lebens – das sei der Ausbruch aus dem Hamsterrad [0:56–0:57]."]),
 A("🎪 Aufbauhilfe, Reisen und die innere rote Nase", "0:57", "1:03", "aus", [
    "Wem es gut geht, der brauche keine Bewunderung; Bestätigung brauche man nur als „Aufbauhilfe“, wenn es einem schlecht geht [seine Sicht].",
    "📌 Er hatte die Wahl, sich auf das Gespräch zu freuen oder sich darüber zu ärgern – er habe sich gefreut [0:58].",
    "📌 **Der Gastgeber** erzählt: Auf Reisen helfe ihm, in einer Abwärtsspirale kurz innezuhalten und durchzuatmen. Hüther: Das könne man nicht von jedem verlangen – wer nur schlechte Zugfahrten erlebt habe, sei „in diesem Film drin“ [0:59–1:00].",
    "📌 Doch eine gute Begegnung im Speisewagen könne die Haltung ändern – bis man vergisst auszusteigen und statt in Basel in Zürich ankommt [1:01].",
    "📌 Seine „rote Nase“ trage er innerlich: die Bereitschaft, sich für einen anderen Menschen zu interessieren; an jedem finde man etwas, das man mögen kann [1:02]."]),
 A("🤝 Niemanden verändern – nur einladen", "1:03", "1:05", "aus", [
    "Verändern könne man einen Menschen nicht, außer durch Dressur mit Belohnung und Strafe – und das halte nur, solange die Anreize wirken [seine Sicht].",
    "📌 Man könne ihn nur einladen, ermutigen und inspirieren, den Blick zu öffnen – und das gelinge nur, wenn man ihn mag [1:04].",
    "📌 Antrainierte Freundlichkeit, wie er sie in den USA erlebt habe, wirke nicht echt [1:04–1:05].",
    "💬 Den Mitarbeiter, der einem am meisten auf die Nerven geht, müsste man mögen: „Das ist Führungskunst.“ [1:05]"]),
 A("❤️ Liebe ist nicht Abhängigkeit", "1:05", "1:11", "liebe", [
    "**Frage des Gastgebers:** Was ist Liebe? Hüther: „das bedingungslose Interesse an der Entfaltung des anderen“ – beim Kind wie bei der Partnerin, notfalls auch, wenn sie dafür geht.",
    "💬 Bei Liedern wie „I can’t live any longer without you“: „Das ist keine Liebe, das ist Abhängigkeit.“ [1:06]",
    "📌 Wo verhandelt wird, was man vom anderen bekommt, sei es ein Geschäft; zwei völlig Gleiche aus einer Partnerbörse hätten einander wenig zu geben [1:07].",
    "📌 Liebe sei nicht Sexualität; deren „hohe Form“ heiße Erotik [1:08].",
    "📌 Lieben könne man nur Lebendiges, das sich entfalten kann – ein Gänseblümchen, einen Hund, nicht das eigene Auto. Liebe sei eine „Potential entfaltende Kraft“ [1:09–1:10].",
    "📌 Das Interesse müsse beim anderen auch ankommen [1:10–1:11]."]),
 A("🌳 Lebensfreude teilen – Wald und Schautafeln", "1:11", "1:15", "liebe", [
    "Wie zeigt man dieses Interesse? Indem man den anderen an der eigenen Lebensfreude teilhaben lässt – etwa an der Wiese, bis beide darin herumkriechen [seine Sicht].",
    "📌 Erklären bringe nichts: Schautafeln im Wald nennt er „reine Selbstbefriedigung“ der Waldpädagogen [1:12].",
    "📌 Wer den Wald nur nutzt – zum Baden oder Mountainbiken –, schütze ihn nicht; schützen werde ihn nur, wer sich in ihn verliebt [1:12–1:13].",
    "📌 **Frage des Gastgebers:** Bräuchten wir mehr Liebe? Als Schlagwort nicht; mehr Liebe komme nur durch Menschen, die mit sich selbst glücklich sind [1:13–1:14]."]),
 A("🤰 Neun Monate verbunden und frei", "1:15", "1:18", "liebe", [
    "**Frage des Gastgebers:** Kann man Liebe entwickeln, auch wenn man sie nie erlebt hat? Die meisten Psychologen würden das verneinen, sagt Hüther – aus der Tradition eines Fachs, das den Charakter für festgelegt hielt.",
    "📌 Er widerspricht: Jeder habe einen Zustand erlebt, in dem man zugleich verbunden und frei ist – neun Monate im Mutterleib [1:16–1:17].",
    "📌 Die einzige Beziehungsform, in der beide Grundbedürfnisse gestillt werden, sei Liebe – nicht Geschäft und nicht Abmachung [1:17].",
    "📌 Wissenschaft solle helfen, sich dessen bewusst zu werden [1:18]."]),
 A("🦴 Steinzeit-Hirn und verwilderte Esel", "1:18", "1:22", "evo", [
    "Jäger und Sammler hätten in einer „individualisierten Gemeinschaft“ gelebt, in der jeder gebraucht wurde – und ein größeres Gehirn gehabt als Menschen der Neuzeit [seine Sicht].",
    "📌 Verwilderte Hausesel in Südamerika hätten nach zwei, drei Generationen ein fast ein Drittel größeres Gehirn als Stall-Esel: der Domestizierungseffekt [1:19–1:20].",
    "📌 **Frage des Gastgebers:** Ist vorbestimmt, ob ein Esel Haus- oder Wildesel wird? In der freien Natur nicht; der Mensch baue sich mangels genetischer Programme eine Orientierung aus Vorstellungen [1:20–1:22].",
    "📌 Manche seien gut vorhersagbar: „einmal Fußballfan, Fußballfan“, ebenso der Parteigenosse [1:22].",
    "🔗 Hirngröße heute und früher, Nerz-Studie zum Domestikationseffekt: " + ABG + "."], [esel]),
 A("🔮 Bestimmung, Spiritualität und Einreden", "1:22", "1:25", "evo", [
    "**Frage des Gastgebers:** Gibt es einen Seelenplan? Es gebe eine Bestimmung, der man folgen sollte – aber nicht esoterisch gemeint [seine Sicht].",
    "📌 Der Mensch sei ein spirituelles Wesen und brauche das Gefühl, in etwas Höheres eingebettet zu sein; Stühle mit Gedanken rücken oder die Zukunft vorhersagen könne man nicht [1:23].",
    "📌 Man könne aber Verhalten wahrscheinlich machen, indem man es jemandem einredet – das täten Medien, Politik und Werbung, etwa mit der Faltencreme [1:23–1:24].",
    "📌 Was einen schützt: sich als Teil der großen lebendigen Gemeinschaft zu sehen, mit Bakterien, Viren, Gänseblümchen und Grashüpfern [1:25]."]),
 A("🐛 Vom Regenwurm zum Gehirn", "1:25", "1:30", "evo", [
    "Wer sich gegen das lebendige Ganze wende, gefährde sich selbst; als Teil davon sei man geschützt [seine Sicht].",
    "📌 Der Mensch habe als Form ein Gehirn, mit dem er sich etwas vorstellen und Zukunft gestalten kann; mit anderen zusammen wachse die Kapazität – „fünfmal so viel Hirn“ [1:27–1:28].",
    "📌 Zur Entfaltung gehöre Bewegung: Mit ihr entstehe ein Vorne und Hinten, das Nervensystem rücke nach vorn – vom Frontalganglion des Regenwurms über Insekten zum formbaren Gehirn [1:28–1:30]."]),
 A("❄️ Inuit-Schnee und „Erkenne dich selbst“", "1:30", "1:33", "evo", [
    "Jedes Gehirn strukturiere sich nach den eigenen Erfahrungen anders; die Inuit etwa könnten „35 verschiedene Sorten von Schnee“ unterscheiden, in der Schweiz reichten drei [seine Angabe].",
    "📌 Die gefundenen Lösungen würden zu Vorstellungen, mit denen man die Welt gestaltet – in 100 Jahren anders als heute [1:31].",
    "📌 Über Generationen entstehe ein Erkenntnisprozess; das „Erkenne dich selbst“ von Delphi würde er heute als „werde dich dessen bewusst, was dich als Mensch ausmacht“ fassen [1:32].",
    "🔗 Wie viele Wörter für Schnee belegt sind: " + ABG + "."], [schnee]),
 A("💥 Mission verfehlt? Artensterben und Krieg", "1:33", "1:36", "evo", [
    "Vielleicht habe das Leben den Menschen hervorgebracht, damit er ihm zur Entfaltung hilft – stattdessen sterben Arten, „wir machen die Vielfalt kaputt“ [seine Sicht].",
    "📌 Formen, die das Ganze gefährden, scheide das Leben aus, „beim Krebs genauso“; notfalls fange es „bei den Würmern“ neu an [1:33–1:34].",
    "📌 Kant habe das „selbstverschuldete Unmündigkeit“ genannt [1:34].",
    "📌 Ihn sorge, dass zwei Weltkriege offenbar nicht gereicht hätten; „es rufen sogar schon die ersten wieder Hurra“ [1:35].",
    "📌 Wer mit denselben Lösungen immer wieder scheitere, trete im Kreis – bis ein Krieg komme, nach dem die Übrigen verstanden hätten, „dass es so nicht gehen kann“ [1:36]. Der Gastgeber erinnert an Endzeit-Vorstellungen der Bibel.",
    "📚 [Ergänzung] Laut Weltbiodiversitätsrat (2019) sind rund 1 Million Arten vom Aussterben bedroht (Diagramm)."], [natur]),
 A("💭 Lohnt sich das Nachdenken?", "1:36", "1:39", "r", [
    "**Einwand des Gastgebers:** Der Großteil der Menschen mache sich darüber noch keine Gedanken. Hüther: Jeder könnte es; aber die Lebensbedingungen gewöhnten es ihnen ab [seine Sicht].",
    "📌 **Frage des Gastgebers:** Hat es sich rentiert? „Rentiert schon gleich gar nicht“ – es sei denn, man verkauft es [1:37].",
    "📌 Der Nutzen liege für ihn darin, im Gespräch zu lernen, wie man andere einlädt, ermutigt und inspiriert; verändern könne er niemanden [1:38–1:39].",
    "📌 Nachplappern spare Energie und vermeide Unruhe – auch das erkläre, warum viele nicht nachdenken [1:39]."]),
 A("🌅 Mit 75: Rückblick, Städte, lebendig bleiben", "1:39", "1:44", "r", [
    "„Du bist jetzt 75“, sagt der Gastgeber. Hüther: Es sei viel Mist und Schmerz dabei gewesen, aber er würde nichts missen wollen.",
    "📌 Glücklich sein könne man nur, wenn man auch Unglück kennt [1:41].",
    "📌 Das Gespräch findet im Garten eines alten Klosters statt, in dem Ort, wo er mit Frau und Familie lebt [1:41].",
    "📌 In große Städte wie Berlin, Köln, Basel oder München gehe er nicht mehr gern: Enge, Hetze, Reize – man müsse dort „innerlich sozusagen halbtot“ werden [seine Sicht] [1:42–1:43].",
    "💬 „Nicht darum …, möglichst lange zu leben, sondern möglichst lange lebendig zu bleiben.“ [1:43]",
    "🔗 Was eine Hirnstudie zu Stadtleben und Stress fand: " + ABG + "."]),
 A("🍒 Werratal: Kloster, Kirschen und Märchen", "1:44", "1:48", "r", [
    "Zum Schluss erzählt Hüther vom Ort: Das Gespräch fand unter einer alten Kastanie statt, dem „Baum der Erkenntnis“.",
    "📌 Das Kloster sei jahrhundertelang ein Nonnenkloster gewesen; die Nonnen hätten im Mittelalter den Wein ins Werratal gebracht. Als die Reben eingingen, habe es Prämien für Süßkirschen gegeben – daher das „Kirschblütental“ [1:44–1:46].",
    "📌 Es sei Mitte Juni, Ende Juni seien die Kirschen reif; viele alte Bäume würden nicht mehr abgeerntet [1:46].",
    "📌 Die Brüder Grimm hätten hier in den Spinnstuben Märchen mitgeschrieben; es gebe die Deutsche Märchenstraße und den Frau-Holle-Teich [1:46–1:47].",
    "❓ Die Angaben zur Ortsgeschichte sind nicht geprüft."])]
assert len(AB) == NAB, len(AB)
T = [(re.search(r"\[(\d:\d\d)–", b["titel"]).group(1), re.search(r"–(\d:\d\d)\]", b["titel"]).group(1), re.sub(r"^\S+\s|\s\[.*$", "", b["titel"]), b["th"]) for b in AB]
mi = lambda s: int(s.split(":")[0]) * 60 + int(s.split(":")[1])

# Themenfelder aus den Abschnitten (Minuten je Thema)
FI = {"hirn": "🧠", "kind": "🧒", "angst": "😟", "wett": "🏁", "aus": "🚪", "liebe": "❤️", "evo": "🌍"}
SATZ = {
 "hirn": ("Das Gehirn spart Energie und speichert Lösungen, nicht Probleme [seine Sicht].", [
    "Ziel des Gehirns sei Kohärenz: Altes und Neues, Denken, Fühlen und Handeln passen zusammen.",
    "Störungen kosten Energie; eine Lösung setzt Belohnung und „Dünger“ für neue Verknüpfungen frei.",
    "Zeitlebens veränderbar: neue Erfahrungen überschreiben alte Muster."]),
 "kind": ("Kinder brauchen Freiraum, einen sicheren Hafen und Erwachsene, die sie selbst fragen lassen [seine Sicht].", [
    "Seine Dorfkindheit der 1950er: wenig Erziehung, altersgemischte Kindergruppe.",
    "Die Lorenz-Geschichte: Antworten selbst finden lassen statt belehren.",
    "Kinder übernehmen die Lösungen – und Ängste – ihrer Eltern."]),
 "angst": ("Viele verdrängen ihre Angst und gleichen sie mit Kontrolle oder Angeberei aus [seine Sicht].", [
    "Verunsicherung und Angst seien so stark wie nie – nur spüre man sie nicht.",
    "Kompensation: dem Umfeld ständig beweisen, was für ein toller Typ man ist.",
    "Gegen Gleichförmigkeit helfen starke, eigensinnige Kinder wie Pippi Langstrumpf."]),
 "wett": ("Wettbewerb diene dem Markt, nicht dem Menschen – und Schulen züchteten ihn [seine Sicht].", [
    "Seit der Sesshaftwerdung wolle einer dem anderen überlegen sein.",
    "Der Markt brauche Verlierer, die Unsinniges kaufen.",
    "Schuld suche man gern beim Staat – Krippenplätze, Verdienstabstand."]),
 "aus": ("Den Blick öffnen und fragen „Tut mir das gut?“ – so komme man aus dem Hamsterrad [seine Sicht].", [
    "Viele blieben aus Energiespar-Gründen „im Schlamm“ sitzen.",
    "Wer sich Gutes tut, erlebt sich wieder als Gestalter.",
    "Verändern kann man niemanden – nur einladen, ermutigen, inspirieren, und das nur, wenn man ihn mag."]),
 "liebe": ("Liebe ist für Hüther das bedingungslose Interesse an der Entfaltung des anderen.", [
    "„Ich kann nicht ohne dich leben“ sei Abhängigkeit, nicht Liebe.",
    "Lieben könne man nur Lebendiges, das sich entfaltet.",
    "Jeder kenne Verbundenheit und Freiheit zugleich – aus neun Monaten im Mutterleib."]),
 "evo": ("Der Mensch könnte dem Leben zur Entfaltung helfen – und verfehle gerade diese Aufgabe [seine Sicht].", [
    "Steinzeitmenschen hätten größere Gehirne gehabt; Haltung im Stall verkleinere das Gehirn.",
    "Vom Regenwurm bis zum Menschen: das Gehirn wird immer formbarer.",
    "Artensterben und neue Kriegsbereitschaft machen ihm Sorgen."])}
felder = []
for th in ["hirn", "kind", "angst", "wett", "aus", "liebe", "evo"]:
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
    "[seine Sicht] Das Gehirn speichert, was einmal geholfen hat – auch Notlösungen wie Kontrolle, Angeberei oder Anpassung. Das kostet auf Dauer Kraft und hält im Hamsterrad.",
    "[seine Sicht] Gesellschaft, Schule und Markt belohnen Wettbewerb statt Entfaltung; daraus entstehen Verunsicherung und Bedürftigkeit.",
    "[seine Sicht] Ändern kann sich jeder, solange er lebt – aber nur durch neue Erfahrungen, nicht durch Belehrung. Dazu braucht es Menschen, die einen mögen und einladen. Was Daten dazu sagen, steht im Abgleich."])

hinweis = hin("**Gesundheit und Seele:** Was im Gespräch gesagt wird, ist als „[seine Sicht]“ gekennzeichnet; daneben steht, was Studien und Daten sagen. Das ist keine Empfehlung. Die Bewertung bleibt bei dir.")

steck = tab(["🗂 Steckbrief", ""],
    ["Titel", "Hirnforscher: Darum bist du so müde (Prof. Dr. Gerald Hüther)"],
    ["Kanal", "Tobias Schmidt (YouTube) – " + L("Video ansehen", URL)],
    ["Gastgeber", "Tobias Schmidt (Kanalinhaber; sein Name fällt im Transkript nicht); den Podcast-Namen geben die Untertitel als „Pfadenbuch-Podcast“ wieder [unklar] ❓"],
    ["Gast", "Gerald Hüther, geboren 1951 in Emleben – " + L("Deutsche Biographie", DBIO) + "; Studium und Promotion in Leipzig, Forschung in Göttingen, seit 2015 Vorstand der Akademie für Potentialentfaltung – " + L("Kurzvita", VITA)],
    ["Länge", "1 Std. 48 Min."],
    ["Datum", "2026 ❓ – Veröffentlichungsdatum nicht gefunden (abgerufen am 03.12.2026); laut Gespräch Mitte Juni aufgenommen [1:46], als Hüther 75 war"],
    ["Ort", "Garten eines alten Klosters im Werratal, Nordhessen (laut Hüther) [1:41, 1:46]"],
    ["Grundlage", "automatisch erzeugte Untertitel; Hörfehler berichtigt (z. B. „Gerhard“ → Gerald, „Paspalierobst“ → Spalierobst); Unklares mit ❓"],
    ["Weggelassen", "die Art, wie sich Menschen im Dorf das Leben nahmen [0:16], und Hüthers weitergehende Deutung zu Donald Trumps Kindheit und Mutter [0:29–0:31]"],
    ["Auch bei Hüther", UNG])

diagramme = {"typ": "diagramme", "titel": "📊 Die Zahlen auf einen Blick", "text": "Dunkelgrau: im Gespräch genannt. Farbig: Studien und amtliche Daten.",
    "tafeln": [{"n": "Gehirn und Energie", "b": hirnenergie}, {"n": "Haus- und Wildtier", "b": esel}, {"n": "Wörter für Schnee", "b": schnee}]}
baum = {"typ": "baum", "titel": "🌳 Themenbaum des Gesprächs", "wurzel": "Darum bist du so müde",
  "unter": "Gerald Hüther · Tobias Schmidt · 2026 ❓ · 1 Std. 48 Min.",
  "knoten": [
   {"t": "🧠 Gehirn und Lernen", "k": [{"t": "Energiesparen und Kohärenz [0:18]"}, {"t": "Amygdala und Unruhe [0:21]"}, {"t": "Lösungen statt Probleme [0:24]"}]},
   {"t": "🧒 Kindheit und Bindung", "k": [{"t": "Dorf und Spalierobst [0:07]"}, {"t": "Lorenz und der Junikäfer [0:10]"}, {"t": "Übernommene Ängste [0:18]"}, {"t": "Sicherer Hafen [0:32]"}]},
   {"t": "😟 Angst und Anpassung", "k": [{"t": "Innere Haltung, Trump [0:25]"}, {"t": "Verdrängte Angst [0:27]"}, {"t": "Pippi und das Gendern [0:35]"}]},
   {"t": "🏁 Wettbewerb und Schuld", "k": [{"t": "Seit 10.000 Jahren [0:41]"}, {"t": "Hirsche und Markt [0:44]"}, {"t": "Mütter, Krippen, Staat [0:47]"}]},
   {"t": "🚪 Raus aus dem Hamsterrad", "k": [{"t": "Raus aus dem Schlamm [0:51]"}, {"t": "„Tut mir das gut?“ [0:54]"}, {"t": "Innere rote Nase [1:02]"}, {"t": "Einladen statt ändern [1:03]"}]},
   {"t": "❤️ Liebe", "k": [{"t": "Liebe oder Abhängigkeit [1:06]"}, {"t": "Wald und Schautafeln [1:12]"}, {"t": "Neun Monate [1:17]"}]},
   {"t": "🌍 Evolution und Menschheit", "k": [{"t": "Steinzeit-Hirn, Esel [1:19]"}, {"t": "Bestimmung [1:22]"}, {"t": "Inuit-Schnee [1:30]"}, {"t": "Artensterben, Krieg [1:33]"}]}]}
klapp = lambda t, u, *b: {"typ": "klapp", "titel": t, "unter": u, "bloecke": list(b)}
r1 = R(K, G + ": Überblick", kopf, kurz, themen, diagramme, bilanz, hinweis,
       klapp("🔦 Aus Hüthers Sicht – der rote Faden", "sein Standpunkt in drei Sätzen", faden),
       klapp("🌳 Themenbaum und Skizzen", "Gliederung des Gesprächs, zwei Zeichnungen", baum,
             {"typ": "illu", "id": "schmidt_kohaerenz", "titel": "Skizze: Von der Störung zur gespeicherten Lösung (Darstellung laut Hüther, schematisch)"},
             {"typ": "illu", "id": "schmidt_energie", "titel": "Skizze: Das Gehirn – klein, aber energiehungrig (belegte Werte)"}),
       klapp("🗂 Steckbrief", "Kanal, Länge, Datum, Grundlage", steck))

# ---------- Reiter 2: Gespräch ----------
r2 = R(K + "ab", G + ": Gespräch",
       txt("Das Band zeigt die Themen im Zeitverlauf. Abschnitt antippen: Kernaussagen 📌, kurze Zitate 💬, Ergänzungen 📚 und Offenes ❓; Fragen und Einwände des Gastgebers sind fett markiert. Wo es passt, steht das Diagramm im Abschnitt. Zeitangaben springen ins Video."),
       {"typ": "gespraech", "dauer": "1:48", "themen": TH, "teile": [{"von": a, "bis": b, "t": t, "th": th} for a, b, t, th in T]},
       *AB)

# ---------- Reiter 3: Zeitachse und Verzeichnisse ----------
def Z(z, j, t, f="", e=False): return {"z": z, "j": j, "t": t, "f": ("[%s]" % f) if f else "", "e": e}
zeit = {"typ": "zeitachse", "titel": "🗓 Zeitachse – Ereignisse, die im Gespräch vorkommen", "eintraege": [
    Z("Steinzeit", -20000, "Jäger und Sammler in „individualisierten Gemeinschaften“ – laut Hüther mit größerem Gehirn als heute.", "1:19"),
    Z("vor rund 10.000 Jahren", -8000, "Sesshaftwerdung und Besitz – laut Hüther Beginn des Wettbewerbs um Überlegenheit.", "0:41"),
    Z("Antike", -500, "„Erkenne dich selbst“ in Delphi – Hüther deutet es neu.", "1:32"),
    Z("Mittelalter", 1200, "Laut Hüther bringen Nonnen den Weinbau ins Werratal ❓.", "1:44"),
    Z("📚 30.09.1784", 1784, "Kant datiert seinen Aufsatz „Beantwortung der Frage: Was ist Aufklärung?“ – „selbst verschuldete Unmündigkeit“.", "1:34", True),
    Z("19. Jh. ❓", 1810, "Laut Hüther schreiben die Brüder Grimm im Werra-Gebiet Märchen aus den Spinnstuben mit.", "1:46"),
    Z("📚 07.11.1903", 1903, "Konrad Lorenz wird in Wien geboren, Sohn des orthopädischen Chirurgen Adolf Lorenz.", "0:10", True),
    Z("um 1908", 1908, "Laut Hüther: Der fünfjährige Lorenz bestimmt einen Junikäfer im Buch des Vaters ❓.", "0:10"),
    Z("📚 1911", 1911, "Franz Boas nennt vier Wörter für Schnee in einer Inuktitut-Mundart.", "1:30", True),
    Z("1914–1945", 1914, "Zwei Weltkriege – sie hätten „gereicht haben“ sollen, sagt Hüther.", "1:35"),
    Z("Nachkriegszeit", 1946, "Eltern der Nachkriegsgeneration: enttäuscht, verängstigt, gedemütigt (laut Hüther).", "0:15"),
    Z("📚 1951", 1951, "Gerald Hüther wird in Emleben (Thüringen) geboren.", "0:02", True),
    Z("1950er", 1956, "Kindheit auf dem Dorf: ein Lehrer für vier Klassen, altersgemischte Kindergruppe.", "0:07"),
    Z("mit etwa sechs", 1957, "„Wir hätten alles hingekriegt“ – Ursprung seiner inneren Haltung.", "0:24"),
    Z("📚 DDR-Jahre ❓", 1972, "Biologiestudium, Forschungsstudium und Promotion an der Universität Leipzig (Kurzvita, ohne Jahre).", "0:02", True),
    Z("📚 1973", 1973, "Nobelpreis für Lorenz, von Frisch und Tinbergen.", "0:10", True),
    Z("📚 Göttingen (Jahre ❓)", 1985, "Forschung am Max-Planck-Institut für experimentelle Medizin, Habilitation, Psychiatrische Uniklinik.", "0:04", True),
    Z("20 oder 30 Jahre", 1990, "Hüther als experimenteller Hirnforscher; Schwerpunkt serotonerges System.", "0:04"),
    Z("📚 27.02.1989", 1989, "Konrad Lorenz stirbt in Altenberg.", "", True),
    Z("📚 2001", 2001, "Attwell und Laughlin: Energiebudget des Gehirns (rund 20 % des Ruheumsatzes).", "0:18", True),
    Z("📚 2003", 2003, "R+V-Angstindex bei 52 % – einer der Höchstwerte.", "0:27", True),
    Z("📚 2006", 2006, "13,6 % der unter Dreijährigen sind in Kita oder Tagespflege.", "0:48", True),
    Z("📚 2008", 2008, "Versuch mit 71 Kleinkindern: Angst wird über die Miene der Mutter gelernt.", "0:18", True),
    Z("📚 2011", 2011, "Hirnstudie: Stadtleben und Stressverarbeitung (Lederbogen u. a.).", "1:42", True),
    Z("📚 seit 2015", 2015, "Hüther ist Vorstand der Akademie für Potentialentfaltung.", "0:50", True),
    Z("📚 2016", 2016, "R+V-Angstindex wieder bei 52 %.", "0:27", True),
    Z("📚 06.05.2019", 2019, "Weltbiodiversitätsrat: rund 1 Million Arten bedroht.", "1:33", True),
    Z("Corona-Zeit", 2020, "Laut Hüther der Versuch, „alles im Griff“ zu haben, um keine Angst zu spüren.", "0:28"),
    Z("📚 2021", 2021, "DeSilva u. a.: Hirngröße seit rund 3.000 Jahren gesunken; Angstindex bei 36 %.", "1:19", True),
    Z("📚 2022", 2022, "Nachprüfung (Villmoare und Grabowski): kein Wendepunkt, Hirngröße stabil.", "1:19", True),
    Z("📚 05.07.2023", 2023, "Max-Planck-Studie: Verwilderte Nerze erreichen fast wieder die Hirngröße wilder Tiere.", "1:19", True),
    Z("📚 2025", 2025, "Kita-Quote der unter Dreijährigen 37,8 %, Bedarf der Eltern 49,3 %.", "0:48", True),
    Z("📚 16.12.2025", 2025, "Destatis: Verdienstabstand 2025 unverändert bei 16 %.", "0:49", True),
    Z("Mitte Juni 2026 ❓", 2026, "Aufnahme im Klostergarten im Werratal; Hüther ist 75.", "1:46"),
    Z("📚 2026", 2026, "R+V-Angstindex bei 38 %.", "0:27", True),
    Z("📚 03.12.2026", 2026, "Transkript abgerufen; Veröffentlichungsdatum des Videos nicht gefunden.", "", True)]}
zeit["eintraege"].sort(key=lambda e: e["j"])
personen = tab(["👤 Person", "Wer", "Im Gespräch", "Fundstelle"],
    ["Gerald Hüther", "Neurobiologe, Autor, Vorstand der Akademie für Potentialentfaltung", "Gast", "–"],
    ["Tobias Schmidt", "Gastgeber und Betreiber des Kanals", "Fragen, Einwände, eigene Reise-Erfahrung", "[0:01]"],
    ["Konrad Lorenz", "Verhaltensforscher (1903–1989), Nobelpreis 1973", "Geschichte vom Junikäfer", "[0:10]"],
    ["Adolf Lorenz 📚", "orthopädischer Chirurg, Vater von Konrad Lorenz", "im Gespräch als „Experte für Käferkunde“ ❓", "[0:10]"],
    ["Donald Trump", "US-Präsident", "Beispiel für starken Glauben an sich selbst", "[0:26]"],
    ["Pippi Langstrumpf", "Romanfigur", "Vorbild für starke, eigensinnige Kinder", "[0:34]"],
    ["Charles Darwin", "Naturforscher", "auf ihn berufe man sich, um Wettbewerb als Naturgesetz zu sehen", "[0:44]"],
    ["Immanuel Kant", "Philosoph", "„selbstverschuldete Unmündigkeit“", "[1:34]"],
    ["Brüder Grimm", "Märchensammler", "Märchen aus den Spinnstuben des Werra-Gebiets", "[1:46]"],
    ["Karl von Frisch, Nikolaas Tinbergen 📚", "Verhaltensforscher", "teilten 1973 den Nobelpreis mit Lorenz", "–"])
studien = tab(["📚 Studie oder Schrift", "Worum es geht", "Fundstelle", "Link"],
    ["Kant 1784", "„Beantwortung der Frage: Was ist Aufklärung?“", "[1:34]", L("Volltext bei GHI", KANT)],
    ["Lorenz, Lebenslauf beim Nobelpreis", "Kindheit in Altenberg; keine Käfergeschichte", "[0:10]", L("nobelprize.org", NOBEL)],
    ["Attwell und Laughlin 2001", "Energiebudget des Gehirns", "[0:18]", L("BioNumbers", BION)],
    ["Dubi u. a. 2008 📚", "Kleinkinder lernen Angst an der Miene der Mutter", "[0:18]", L("Springer", DUBI)],
    ["Lederbogen u. a. 2011 📚", "Stadtleben und Stressverarbeitung im Gehirn", "[1:42]", L("Nature", LEDER)],
    ["Villmoare und Grabowski 2022 📚", "Nachprüfung zur Hirngröße in den letzten 300.000 Jahren", "[1:19]", L("Frontiers", VG)],
    ["Pohle u. a. 2023 📚", "Hirngröße verwilderter Nerze", "[1:19]", L("Max-Planck-Gesellschaft", MPG)],
    ["Kaplan, Inuit Snow Terms 📚", "Wie viele Schnee-Wörter es wirklich gibt", "[1:30]", L("Alaska Native Language Center", KAPLAN)],
    ["IPBES 2019 📚", "Globaler Bericht zur Artenvielfalt", "[1:33]", L("IPBES", IPBES)],
    ["R+V, Die Ängste der Deutschen 📚", "jährliche Befragung seit 1992", "[0:27]", L("R+V", RUV)],
    ["Kindertagesbetreuung Kompakt 2025 📚", "Kita-Quote und Bedarf", "[0:48]", L("Bundesfamilienministerium", KITA)],
    ["Destatis, Gender Pay Gap 2025 📚", "Verdienstabstand", "[0:49]", L("Destatis", GPG)],
    ["Bücher von Hüther", "im Gespräch ohne Titel erwähnt („ich schreibe gelegentlich Bücher“)", "[0:36]", "–"])
begriffe = tab(["📖 Begriff", "Erklärung", "Fundstelle"],
    ["Serotonerges System, Nucleus raphe", "Nervenzellen, die den Botenstoff Serotonin bilden; ihre Kerne liegen im Hirnstamm", "[0:04]"],
    ["Spalierobst, Erziehungsschnitt", "Obstbäume, deren Äste an Drähten gezogen werden; Fachwort der Obstbauern", "[0:08]"],
    ["Kohärenz / Inkohärenz", "bei Hüther: alles passt zusammen und braucht wenig Energie – oder es ist durcheinander und kostet Energie [seine Begriffe]", "[0:19]"],
    ["Amygdala", "Mandelkern; Hirnregion, die an Angstreaktionen beteiligt ist", "[0:21]"],
    ["Belohnungszentrum", "Hirnregionen, die bei Erfolg angenehme Gefühle auslösen", "[0:23]"],
    ["Neurotrophe Stoffe", "Wachstumsstoffe, die Nervenzellen zu neuen Fortsätzen anregen; im Gespräch „neurotrope Wirkstoffe“", "[0:23]"],
    ["Pursuit of Happiness", "„Streben nach Glück“ – amerikanische Wendung", "[0:19]"],
    ["Kompensationslösung", "bei Hüther: Ersatzstrategie, mit der man ein ungestilltes Bedürfnis überdeckt", "[0:30]"],
    ["Sicherer Hafen", "Bild der Bindungsforschung: Eltern als Ort, von dem aus das Kind die Welt erkundet", "[0:32]"],
    ["Altersgemischte Gruppe", "Kinder verschiedenen Alters lernen und spielen zusammen", "[0:40]"],
    ["Akademie für Potentialentfaltung", "von Hüther geleitete Einrichtung; in den Untertiteln „Akademie für Entwicklungshilfe“ ❓", "[0:50]"],
    ["Gender Pay Gap", "Verdienstabstand zwischen Frauen und Männern, unbereinigt oder bereinigt", "[0:49]"],
    ["Betreuungsquote", "Anteil der Kinder einer Altersgruppe in Kita oder Tagespflege", "[0:48]"],
    ["Domestizierungseffekt", "Haustiere haben meist ein kleineres Gehirn als ihre wilden Verwandten", "[1:20]"],
    ["Individualisierte Gemeinschaft", "bei Hüther: jeder wird gebraucht, aber es geht nur gemeinsam weiter", "[1:19]"],
    ["Frontalganglion", "Nervenknoten am Vorderende einfacher Tiere wie des Regenwurms", "[1:29]"],
    ["Sessil", "festsitzend, etwa Polypen oder Pflanzen", "[1:28]"],
    ["Angstindex", "Durchschnitt aller Ängste in der R+V-Befragung, in Prozent", "–"],
    ["Werratal", "Tal der Werra in Nordhessen und Thüringen; im Gespräch Ort der Aufnahme", "[1:44]"])
_ST = {"g": "deckt sich", "t": "teils", "u": "Unterschied", "o": "offen ❓", "": "nicht geprüft"}
zahlen = tab(["📊 Zahl im Gespräch", "Angabe", "Stand im Abgleich", "Fundstelle"],
    *[[n, w, _ST[s], "[%s]" % f] for n, w, s, f in [
    ("Beschäftigung mit dem Menschsein", "über 75 Jahre", "g", "0:02"),
    ("Jahre als Laborforscher", "20 oder 30", "t", "0:04"),
    ("Alter in der Lorenz-Geschichte und bei Hüther", "5 Jahre", "", "0:07"),
    ("Klassen in einem Raum", "1 bis 4", "", "0:07"),
    ("abgebrannte Scheunen im Dorf", "zweimal", "", "0:15"),
    ("Alter, in dem „wir alles hingekriegt“ hätten", "6 Jahre", "", "0:24"),
    ("Mutter „schon tot“ (Gedankenbeispiel)", "20 Jahre", "", "0:30"),
    ("Kinder in der Gruppe", "3, 5 und 12 Jahre", "", "0:40"),
    ("Wettbewerb seit der Sesshaftwerdung", "rund 10.000 Jahre", "o", "0:41"),
    ("Anteil der Wähler, die an Wettbewerb glauben", "„die Hälfte“", "", "0:43"),
    ("Alkohol schon mit", "12 Jahren", "o", "0:47"),
    ("Gesprächsdauer laut Hüther", "„eine Stunde“", "", "0:58"),
    ("Zeit im Mutterleib", "9 Monate", "", "1:17"),
    ("Generationen der verwilderten Esel", "zwei, drei", "t", "1:19"),
    ("größeres Gehirn verwilderter Esel", "fast ein Drittel", "t", "1:20"),
    ("vorhersehbare Zeit beim Heuschreckenschwarm", "10 Tage", "", "1:21"),
    ("fünf Leute zusammen", "fünfmal so viel Hirn", "", "1:28"),
    ("Sorten Schnee: Inuit / Schweiz", "35 / drei", "t", "1:30"),
    ("andere Vorstellungen vor und in", "100 Jahren", "", "1:31"),
    ("Weltkriege im letzten Jahrhundert", "zwei", "", "1:35"),
    ("Alter Hüthers", "75", "g", "1:39"),
    ("Kirschen reif", "Mitte bis Ende Juni", "o", "1:46")]])
r3 = R(K + "zeit", G + ": Zeitachse",
       txt("Oben die Ereignisse in zeitlicher Folge; Einträge mit 📚 sind Ergänzungen, die im Gespräch nicht oder ohne Datum vorkommen. Darunter vier Verzeichnisse zum Aufklappen."),
       zeit,
       klapp("👤 Personen", "%d Einträge" % len(personen["zeilen"]), personen),
       klapp("📚 Studien und Schriften", "mit Fundstelle und Link", studien),
       klapp("📖 Begriffe", "von Amygdala bis Werratal", begriffe),
       klapp("📊 Zahlen-Verzeichnis", "jede genannte Zahl mit dem Stand des Abgleichs", zahlen))

# ---------- Reiter 4: Abgleich ----------
diagr4 = {"typ": "diagramme", "titel": "📊 Diagramme zum Abgleich", "text": "Dunkelgrau: im Gespräch genannt. Farbig: Studien und amtliche Daten.",
    "tafeln": [{"n": "Gehirn und Energie", "b": hirnenergie}, {"n": "Haus- und Wildtier", "b": esel}, {"n": "Wörter für Schnee", "b": schnee},
               {"n": "Kita-Plätze", "b": kita}, {"n": "Verdienstabstand", "b": lohn}, {"n": "Natur unter Druck", "b": natur}]}
PS = dict(pruefstand=True)
ps_text = dict(txt("**Gleicher Maßstab für beide Seiten.** Oben steht, was Daten und Studien zu den Aussagen sagen. Hier steht, was auf Seiten von Staat und Behörden belegt ist. Das Gespräch berührt den Staat nur am Rand (Krippenplätze, Verdienstabstand); deshalb ist dieser Teil kurz. Nur Punkte mit Quelle; die Bewertung bleibt bei dir."), **PS)
ps_staat = dict(tab(["🏛️ Staat und Institutionen im Prüfstand", "Was belegt ist 📚", "Quelle"],
    ["Betreuungsplätze für unter Dreijährige", "Das Bundesfamilienministerium weist für 2025 eine Betreuungsquote von 37,8 % und einen Elternbedarf von 49,3 % aus – 11,5 Prozentpunkte Lücke. Zugleich stieg die Quote seit 2006 (13,6 %) auf fast das Dreifache; für 2026 nennt der Bericht rund 189.000 zusätzlich nötige Plätze.", L("Bundesfamilienministerium, Kompakt 2025", KITA)],
    ["Verdienstabstand", "Destatis meldet für 2025 einen unbereinigten Abstand von 16 % und einen bereinigten von 6 %; gegenüber 2024 unverändert.", L("Destatis, 16.12.2025", GPG)]), **PS)
ps_daten = dict(tab(["📉 Daten, die nicht erhoben wurden", "Was dazu belegt ist 📚", "Quelle"],
    ["Jährlicher Verdienstabstand bis 2021", "Bis zum Berichtsjahr 2021 beruhte der Wert auf einer Erhebung alle vier Jahre (zuletzt 2018); für die Jahre dazwischen wurde er fortgeschätzt. Erst seit 2022 wird er jährlich aus der neuen Verdiensterhebung berechnet.", L("Destatis, Gender Pay Gap", GPGT)],
    ["Angst in der Bevölkerung über die Zeit", "Eine amtliche Zeitreihe zu Sorgen oder Ängsten der Bevölkerung wurde nicht gefunden; die längste gefundene Reihe ist die private R+V-Befragung seit 1992.", L("R+V, Langzeitvergleich", RUV)]), **PS)
ps_fragen = dict(abs_("Fragen", [
    "Bis wann soll die Lücke von 11,5 Prozentpunkten zwischen Betreuungsbedarf und Betreuungsquote bei unter Dreijährigen geschlossen sein?",
    "Lassen sich die fortgeschätzten Werte des Verdienstabstands vor 2022 nachträglich mit der neuen Erhebung vergleichbar machen?",
    "Gibt es eine amtliche Erhebung, die Sorgen und Ängste der Bevölkerung über Jahre vergleichbar misst?"]), **PS)
ps_stand = dict(abs_("⚖️ Stand der Belege", [
    "Belegt ist, worauf sich mehrere Aussagen Hüthers stützen können: der hohe Energiebedarf des Gehirns, das Lernen von Angst über die Reaktion der Eltern, der Domestikationseffekt auf die Hirngröße, das Artensterben, die Krippenlücke und Kants Satz von der selbst verschuldeten Unmündigkeit.",
    "Ebenso belegt ist, wo die Daten anders aussehen: Der Angstindex der R+V liegt nicht auf einem Höchststand, Lorenz’ Vater war Chirurg, eine feste Zahl von 35 Schneewörtern gibt es nicht, und ob das Gehirn seit der Steinzeit geschrumpft ist, ist in der Fachwelt offen.",
    "Offen bleiben viele Aussagen, weil die Fachdatenbank PubMed in dieser Sitzung nicht erreichbar war: Botenstoffe und Plastizität, Bindungsforschung, altersgemischtes Lernen. Ebenso offen: Daten zu verwilderten Eseln, die Ortsgeschichte des Werratals und das Veröffentlichungsdatum.",
    "Ein Urteil, wer Recht hat, steht hier nicht. Die Bewertung bleibt bei dir."]), **PS)
offen = abs_("❓ Offen geblieben", [
    "Veröffentlichungsdatum des Videos und genauer Name des Podcasts („Pfadenbuch“ in den Untertiteln).",
    "Ausschüttung der Botenstoffe gerade beim Lösen eines Problems: in den Übersichtsarbeiten nicht eigens untersucht.",
    "Erlöschen der Neugier ohne sicheren Hafen: in den geprüften Übersichten nicht belegt.",
    "Altersgemischtes Lernen und Wettbewerb in Schulen: nicht geprüft.",
    "Hirngröße verwilderter Esel in Südamerika: keine Daten gefunden.",
    "Herkunft der Käfergeschichte über Konrad Lorenz: nicht gefunden.",
    "Plastikspielzeug und Alkohol mit 12 nach sozialer Lage: nicht geprüft.",
    "Weinbau, Süßkirschen-Prämien und Grimm-Märchen im Werratal: nicht geprüft.",
    "Haltung „der meisten Psychologen“ zur Liebesfähigkeit: nicht gefunden."])
def _links(*objs):
    aus, seh = [], set()
    def lauf(o):
        if isinstance(o, str):
            for t, u in re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", o):
                if u not in seh and u != URL: seh.add(u); aus.append([t, u])
        elif isinstance(o, dict): [lauf(v) for v in o.values()]
        elif isinstance(o, (list, tuple)): [lauf(v) for v in o]
    lauf(objs); return aus
quellen4 = {"typ": "quellen", "eintraege": [[VT, URL]] + _links(P, diagr4, angst, ps_staat, ps_daten, studien, steck)}
r4 = R(K + "abgleich", G + ": Abgleich",
       txt("Zuerst die Diagramme, dann alle %d Punkte nach Themen, dann der Prüfstand für Staat und Institutionen. Oben steht jeweils die Aussage aus dem Gespräch, darunter Daten und Quelle. **Keine Empfehlung.**" % len(P)),
       diagr4, angst,
       {"typ": "bilanz", "k": K, "titel": "⚖️ Alle Punkte", "text": BT_TEXT, "punkte": P, "filter": True, "zu": True, "gruppen": True},
       ps_text,
       dict(klapp("🏛️ Staat und Institutionen im Prüfstand", "2 belegte Punkte mit Quelle", ps_staat), **PS),
       dict(klapp("📉 Daten, die nicht erhoben wurden", "2 Lücken: Verdienstabstand vor 2022, Angst über die Zeit", ps_daten), **PS),
       dict(klapp("❓ Offene Fragen an die Institutionen", "3 Fragen, aus den Punkten abgeleitet", ps_fragen), **PS),
       ps_stand,
       klapp("❓ Offen geblieben", "was nicht belegt oder nicht geprüft werden konnte", offen),
       hin("Im Gespräch kommt Suizid kurz vor [0:16]. Hilfe in seelischen Krisen gibt die Telefonseelsorge, 0800 111 0 111, kostenlos und rund um die Uhr."),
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
