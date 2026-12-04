"""Generator: Rainer Mausfeld – Die Angst der Machteliten vor dem Volk (Vortrag, Kanal ApolutEcho) – vier Reiter bei A-14 (mausfeld).
Stand 03.12.2026: neuer Folgen-Aufbau (Überblick mit Themenfeldern, Diagramm-Reitern, Abgleich-Bilanz; Diagramme in den Abschnitten).
Aufruf aus dem Repo-Hauptordner:  python3 werkzeug/gen/mausfeld/gen_machteliten.py  → schreibt die vier Reiter bei A-14 (mausfeld) vor „web“.
Andere Quelle zum Testen:  QW_Q=<pfad>/test.html python3 …/gen_machteliten.py"""
import json, os, re, sys
sys.path.insert(0, 'werkzeug')
from bausteine import *

K = "machteliten"; G = "Machteliten"; AUTOR = "mausfeld"
Q = os.environ.get('QW_Q', 'quelle/gruenwissen.html')
URL = "https://www.youtube.com/watch?v=3SBV6WzidLc"
VT = "Video: Prof. Dr. Rainer Mausfeld: Die Angst der Machteliten vor dem Volk – Kanal ApolutEcho"
L = lambda t, u: "[%s](%s)" % (t, u)
ABG = "{{a:mausfeld-" + K + "abgleich|Abgleich}}"
KFM = "{{a:mausfeld-kenfm|KenFM-Gespräch}}"

# ---------- geprüfte Links (selbst geöffnet, Stand 03.12.2026) ----------
KIEL = "https://www.gshdl.uni-kiel.de/the-graduate-school/people/?pid=79"
FREITAG = "https://www.freitag.de/autoren/flegel/die-angst-der-machteliten-vor-dem-volk"
FHW = "https://freedomhouse.org/report/freedom-world/2016/anxious-dictators-wavering-democracies-global-freedom-under-pressure"
GALLUP = "https://www.gallup-international.com/fileadmin/user_upload/surveys_and_news/2025/Are_you_ruled_by_the_will_of_people/Press_Release_March_102025_Final.pdf"
GALLR = "https://www.gallup-international.com/fileadmin/user_upload/surveys_and_news/2025/Are_you_ruled_by_the_will_of_people/Region_Wise_Results_Q_6.1_and_6.2.pdf"
HIB = "https://www.bundestag.de/webarchiv/presse/hib/2018_09/569536-569536"
TICHY = "https://www.tichyseinblick.de/kolumnen/bettina-roehl-direkt/die-verbloedung-der-eliten-teil-1/"
TRAUB = "https://coreyrobin.com/2016/06/29/the-second-time-around-james-traub-on-neoliberal-technocracy/"
THUK = "https://fgh.perseids.org/read/greekLit/tlg0003/tlg001/1st1K-eng1/5.112.1-5.114.1"
UNIFR = "https://www.unifr.ch/universitas/de/ausgaben/2021-2022/la-verite/ist-die-wahrheit-allen-menschen-zumutbar.html"
NARAGON = "https://users.manchester.edu/FacStaff/SSNaragon/Kant/Helps/AcadPrize.htm"
JUNCK = "https://barrypopik.com/blog/when_it_becomes_serious_you_have_to_lie"
STRAUSS = "https://www.revistaensinosuperior.gr.unicamp.br/artigos/what-is-liberal-educationij"
JACKSON = "https://avalon.law.yale.edu/imt/jack44.asp"
CHOMSKY = "https://chomsky.info/1990____-2/"
BPB = "https://www.bpb.de/themen/medien-journalismus/krieg-in-den-medien/130697/was-ist-propaganda"
CIA = "https://www.cia.gov/resources/csi/studies-in-intelligence/archives/vol-38-no-5/origins-of-the-congress-for-cultural-freedom-1949-1950"
NULAND = "https://www.politifact.com/factchecks/2014/mar/19/facebook-posts/united-states-spent-5-billion-ukraine-anti-governm"
PPS23 = "https://history.state.gov/historicaldocuments/frus1948v01p2/d4"
KENNAN97 = "https://www.govinfo.gov/content/pkg/CREC-1998-03-03/html/CREC-1998-03-03-pt1-PgS1283-3.htm"
SIPRI = "https://sipri.org/sites/default/files/2025-04/2504_fs_milex_2024.pdf"
RDA = "https://www.govinfo.gov/content/pkg/PLAW-107publ246/html/PLAW-107publ246.htm"
GILENS = "https://www.cambridge.org:443/core/journals/perspectives-on-politics/article/testing-theories-of-american-politics-elites-interest-groups-and-average-citizens/62327F513959D0A304D4893B382B992B"
MISES = "https://mises.org/library/mises-fascism"
BBK = "https://www.bundesbank.de/de/aufgaben/themen/monatsbericht-vermoegensungleichheit-in-deutschland-hat-sich-leicht-reduziert-bleibt-aber-hoch-894480"
BPB_FH = "https://www.bpb.de/kurz-knapp/zahlen-und-fakten/globalisierung/52838/verbreitung-demokratischer-staaten/"
JAY = "https://archive.org/details/lifeofjohnjaywit01jaywuoft"

# ---------- Abgleich-Punkte (g deckt sich · t teils · u Unterschied · o offen) ----------
P = [
 # Demokratie und Umfragen
 dict(th="dem", f="0:04", st="g", a="Freedom House zählt laut Mausfeld unter 195 Staaten 125 Demokratien, zumindest Wahldemokratien.",
      s="Die bpb führt nach Freedom House für 2014 und 2015 je 125 Wahldemokratien, 64 % aller Staaten; 2016 waren es 123. Die Regionalzahlen der Tabelle ergeben zusammen 195 Staaten [eigene Addition]. Die geöffnete Seite zum Bericht „Freedom in the World 2016“ selbst nennt nur Veränderungen: 72 Länder mit Rückgang der Freiheit, 43 mit Gewinnen.",
      q=L("bpb, Zahlen und Fakten nach Freedom House, Stand 2017", BPB_FH) + " · " + L("Freedom House, Freedom in the World 2016", FHW)),
 dict(th="dem", f="0:10", st="t", top=1, a="Nach einer Gallup-Umfrage sagen in Westeuropa 56 %, der Grundgedanke der Volkssouveränität sei nicht erfüllt.",
      s="Die von Mausfeld gezeigte Umfrage wurde nicht gefunden ❓. In der neueren Erhebung von Gallup International (2024/25, rund 44.000 Befragte in 43 Ländern) sagen auf die Frage, ob ihr Land nach dem Willen des Volkes regiert wird, in Deutschland 39 %, in Österreich 38 % und in Spanien 39 % „ja“, in der Schweiz 69 % und in Finnland 72 %. Zugleich halten in Westeuropa 77 % die Wahlen in ihrem Land für frei und fair.",
      q=L("Gallup International, Pressemitteilung 13.03.2025", GALLUP) + " · " + L("Gallup International, Ergebnisse nach Regionen", GALLR)),
 dict(th="dem", f="0:11", st="t", a="Die Regierenden hätten 50 Milliarden Volksvermögen in die Bankenrettung gesteckt.",
      s="Laut Antwort der Bundesregierung (Drucksache 19/4243, Bericht vom 19.09.2018) kostete die Rettung privater Banken in der Finanzkrise rund 30 Milliarden Euro: 21 Milliarden Fehlbetrag der Finanzmarktstabilisierungsanstalt bis Ende 2017 und 9,3 Milliarden für die IKB. Ein Endergebnis gebe es erst nach Ende aller Maßnahmen (Commerzbank, Hypo Real Estate, frühere WestLB). Wie Mausfeld auf 50 Milliarden kommt, sagt er nicht ❓.",
      q=L("Bundestag, hib 678/2018", HIB)),
 dict(th="dem", f="0:12", st="t", a="Gauck habe gesagt: Die Eliten seien gar nicht das Problem, die Bevölkerungen seien im Moment das Problem.",
      s="Eine Kolumne vom 05.07.2016 gibt die Äußerung sinngemäß wieder und ordnet sie in die Zeit nach der Brexit-Abstimmung ein. Wortlaut, Datum und Anlass aus einer Primärquelle wurden nicht gefunden ❓. Dass Gauck „zum Personal der Machteliten“ gehöre, ist Mausfelds Deutung [seine Sicht].",
      q=L("Tichys Einblick, 05.07.2016", TICHY)),
 dict(th="dem", f="0:13", st="g", a="Die Zeitschrift Foreign Policy blase zur Revolte der Eliten gegen das ignorante Volk.",
      s="James Traub schrieb am 28.06.2016 in Foreign Policy den Beitrag „It’s Time for the Elites to Rise Up Against the Ignorant Masses“, kurz nach der Brexit-Abstimmung. Darin heißt es sinngemäß, Aufgabe der Führung sei es, getäuschte Menschen aufzuklären. Der Titel deckt sich mit Mausfelds Wiedergabe.",
      q=L("Corey Robin über Traubs Beitrag, 29.06.2016", TRAUB)),
 # Harte und weiche Macht
 dict(th="macht", f="0:16", st="t", a="Melos sei seit 700 Jahren neutral gewesen; Athen habe nur die Wahl zwischen Unterwerfung und Vernichtung gelassen.",
      s="Bei Thukydides (Buch 5, Kap. 112) sagen die Melier, sie wollten einer Stadt, die „seit siebenhundert Jahren bewohnt“ ist, nicht die Freiheit nehmen. Von 700 Jahren Neutralität ist dort nicht die Rede; die Zahl bezieht sich auf das Bestehen der Stadt. Das Ende von Melos steht im selben Buch etwas später; diese Stelle wurde nicht geöffnet ❓.",
      q=L("Thukydides 5.112 (engl. Übersetzung, Perseids)", THUK)),
 dict(th="macht", f="0:19", st="o", a="Harold Lasswell: Meinungsmanagement sei billiger als Gewalt, Bestechung oder andere Kontrolltechniken.",
      s="Lasswell (1902–1978) gilt als Begründer der Propagandaforschung. Der genaue Wortlaut und die Fundstelle des Satzes konnten nicht geprüft werden; zwei Volltexte ließen sich nicht öffnen ❓.",
      q=""),
 # Hirten und Herde
 dict(th="bild", f="0:30", st="t", top=1, a="Bei der Preisfrage der Berliner Akademie 1780 („Darf man das Volk täuschen?“) hätten von 42 Arbeiten zwei Drittel Nein gesagt; der Preis sei geteilt worden.",
      s="Friedrich II. ließ die Frage auf Anregung d’Alemberts 1779 stellen, Frist war der 01.01.1780. Eine Übersicht zu den Preisfragen nennt 42 Einsendungen, von denen 33 gewertet wurden: 20 verneinten, 13 bejahten. Der Preis wurde zwischen Castillon (Ja) und Rudolf Zacharias Becker (Nein) geteilt. Ein Beitrag der Universität Freiburg (Schweiz) beschreibt die Mehrheit dagegen als eher täuschungsfreundlich (etwa 3 : 2) – die Quellen weichen hier voneinander ab.",
      q=L("Naragon, Preisfragen der Berliner Akademie", NARAGON) + " · " + L("Universität Freiburg (CH), universitas 2021/22", UNIFR)),
 dict(th="bild", f="0:32", st="g", a="Juncker habe gesagt: Wenn es ernst wird, muss man lügen.",
      s="Jean-Claude Juncker sagte „When it becomes serious, you have to lie“ am 20.04.2011 auf einer Konferenz zur wirtschaftlichen Steuerung der EU; berichtet hat EUObserver am 21.04.2011. Den Zusammenhang (Euro-Krise) hat Mausfeld nicht genannt.",
      q=L("Barry Popik, Nachweis des Zitats", JUNCK)),
 # Geist und Sprache
 dict(th="geist", f="0:35", st="u", top=1, a="Leo Strauss sage, Wahlapathie sei zwar nicht das Salz der Erde, aber das Salz der Demokratie: Bürger, die nur Sport- und Comicseiten lesen.",
      s="Die Sätze stehen in Strauss’ Rede „What Is Liberal Education?“ vom 06.06.1959. Strauss gibt dort aber eine damals in der Politikwissenschaft vorherrschende Ansicht wieder, nicht seine eigene; er setzt ihr die liberale Bildung entgegen. Mausfeld legt die Sätze Strauss selbst in den Mund.",
      q=L("Strauss 1959, Volltext", STRAUSS)),
 # Imperium
 dict(th="imp", f="0:48", st="g", a="Nürnberg-Ankläger Robert Jackson habe gesagt, die dort entwickelten Rechtsgrundsätze gälten auch für die USA.",
      s="Bei der Londoner Konferenz am 23.07.1945 sagte Jackson über Vertragsbrüche: Sie seien Verbrechen, ob die USA oder Deutschland sie begingen. Das deckt sich mit Mausfelds Wiedergabe; ob er genau diese Stelle meint, sagt er nicht.",
      q=L("Avalon Project, Protokoll 23.07.1945", JACKSON)),
 dict(th="imp", f="0:49", st="g", a="Chomsky: Nach den Nürnberger Rechtsgrundsätzen hätte jeder US-Nachkriegspräsident gehängt werden müssen.",
      s="Der Satz steht in Chomskys Vortrag „If the Nuremberg Laws were Applied…“ (um 1990) auf seiner eigenen Seite. Es ist Chomskys Wertung, keine gerichtliche Feststellung.",
      q=L("chomsky.info, um 1990", CHOMSKY)),
 dict(th="imp", f="1:02", st="g", top=1, a="Ein Jahr nach einem US-Planungspapier habe es in Deutschland den CIA-Kongress für kulturelle Freiheit gegeben – ein flächendeckendes Propagandaprogramm.",
      s="Laut CIA-eigener Geschichtsschreibung ging der Kongress für kulturelle Freiheit aus einer Konferenz im Titania-Palast in West-Berlin hervor (Beginn 26.06.1950). Der verdeckte Arm der CIA (Office of Policy Coordination) plante und bezahlte sie (Projekt-Budget 50.000 $); 1966 trennte sich die CIA, 1967 wurde die Förderung bekannt. Wie groß die Wirkung auf die Bevölkerung war, belegt die Quelle nicht [seine Sicht].",
      q=L("CIA, Studies in Intelligence: Origins of the Congress for Cultural Freedom", CIA)),
 dict(th="imp", f="1:05", st="t", a="Victoria Nuland stehe für „5 Milliarden für die Ukraine“ zur Vorbereitung eines Systemwechsels.",
      s="Nuland sagte im Dezember 2013 vor der U.S.-Ukraine Foundation, die USA hätten seit 1991 über 5 Milliarden Dollar in die Unterstützung der Ukraine investiert. Laut US-Außenministerium flossen rund 5,1 Milliarden Dollar seit 1992 in Programme zu Demokratie, Sicherheit, Wirtschaft und humanitärer Hilfe. Dass dies der Vorbereitung eines Systemwechsels diente, ist Mausfelds Deutung [seine Sicht]; ein Faktencheck verneinte, dass das Geld Proteste bezahlte.",
      q=L("PolitiFact, 19.03.2014", NULAND)),
 dict(th="imp", f="1:08", st="g", top=1, a="Kennan: Die USA besäßen 50 % des Reichtums der Welt, stellten aber nur 6,3 % ihrer Bevölkerung; dafür müsse man auf Sentimentalitäten und Tagträume verzichten.",
      s="Das Planungspapier PPS/23 des Policy Planning Staff vom 24.02.1948 enthält wörtlich: „about 50% of the world’s wealth but only 6.3% of its population“ und „dispense with all sentimentality and day-dreaming“. Dass damit „Gewalt“ gemeint sei, ist Mausfelds Lesart [seine Sicht].",
      q=L("US-Außenministerium, FRUS 1948, PPS/23", PPS23)),
 dict(th="imp", f="1:08", st="g", a="Kennan habe 1997 vor einer NATO-Osterweiterung gewarnt – aus realpolitischen Gründen.",
      s="Kennan schrieb am 05.02.1997 in der New York Times, eine Erweiterung der NATO wäre „der folgenschwerste Fehler der amerikanischen Politik“ seit Ende des Kalten Krieges. Der Kongress druckte den Beitrag am 03.03.1998 ab.",
      q=L("Congressional Record, 03.03.1998", KENNAN97)),
 dict(th="imp", f="1:10", st="u", top=1, a="Die USA übertreffen bei den Rüstungsausgaben praktisch die gesamte Welt.",
      s="Laut SIPRI gaben die USA 2024 rund 997 Milliarden Dollar aus, 37 % der weltweiten Militärausgaben (2.718 Milliarden). Das ist mehr als jedes andere Land (China rund 314 Milliarden), aber weniger als der Rest der Welt zusammen. Innerhalb der NATO entfielen 66 % auf die USA.",
      q=L("SIPRI Fact Sheet, April 2025", SIPRI)),
 dict(th="imp", f="1:16", st="g", a="Im Rahmen des Russian Democracy Act hätten die USA Russland mit 65.000 NGOs überzogen.",
      s="Der Russian Democracy Act (Gesetz 107-246 vom 23.10.2002) stellt selbst fest, US-Programme hätten seit 1992 zur Gründung von „mehr als 65.000“ Nichtregierungsorganisationen geführt. Für 2003 sah er 50 Millionen Dollar für Demokratie, unabhängige Medien und Rechtsstaat vor. Die Zahl stammt also aus dem Gesetz; als „Überziehen“ wertet sie Mausfeld [seine Sicht].",
      q=L("US-Gesetz 107-246 (govinfo)", RDA)),
 # Medien und Schule
 dict(th="medien", f="0:57", st="t", top=1, a="Nach der Faustregel der Bundeszentrale für politische Bildung seien 90 % der Leitmedien Propaganda.",
      s="Die bpb schreibt (01.10.2011), Propaganda lege die verschiedenen Seiten einer Thematik nicht dar und vermische Meinung und Information – das deckt sich. Die 90 % sind Mausfelds Einschätzung; eine Untersuchung, die das misst, nennt er nicht ❓, und die bpb selbst wendet ihr Merkmal nicht so auf die Leitmedien an.",
      q=L("bpb: Was ist Propaganda?", BPB)),
 # Repräsentative Demokratie
 dict(th="rep", f="1:19", st="t", a="Die Gründerväter der USA hätten gesagt: Wem das Land gehört, der soll es auch regieren.",
      s="In der Biografie seines Sohnes William Jay (1833) heißt es, es sei „eine Lieblingsmaxime“ von John Jay gewesen, „that those who own the country ought to govern it“ – im Zusammenhang mit der Verfassung des Staates New York von 1777, die das Wahlrecht teils auf Grundbesitzer beschränkte. Belegt ist damit die Zuschreibung an einen der Gründerväter durch seinen Sohn, kein von Jay selbst geschriebener Satz und keine gemeinsame Aussage der Gründerväter.",
      q=L("William Jay: The Life of John Jay, Band 1, 1833", JAY)),
 dict(th="rep", f="1:28", st="t", top=1, a="Gewählt werde nur unter vorausgewählten Eliten; die eigentlichen Zentren der Macht würden von Wahlen nicht mehr berührt.",
      s="Für die USA fanden Gilens und Page (2014) in 1.779 Sachfragen der Jahre 1981–2002: Wirtschaftseliten und Wirtschaftsverbände hatten erheblichen eigenen Einfluss auf die Politik, Durchschnittsbürger kaum eigenen. Die Autoren nennen Grenzen: geringe Erklärungskraft des Modells, nur die USA, nur Fragen aus Umfragen. Für Deutschland wurde keine vergleichbare Studie geprüft ❓. Mausfeld nennt die Studie nicht.",
      q=L("Gilens/Page 2014, Perspectives on Politics", GILENS)),
 # Neoliberalismus und Aufklärung
 dict(th="neo", f="0:54", st="t", a="Nach Jahrzehnten massiver Umverteilung von unten nach oben werde behauptet, die Schwachen profitierten davon („Trickle-down“).",
      s="Laut Bundesbank besaßen die vermögendsten 10 % der Haushalte in Deutschland 2009–2021 im Mittel mehr als die Hälfte des Nettovermögens. Der Anteil der unteren Hälfte stieg von 0,2 % (2009) auf über 1,2 % (2021); die Ungleichheit ging leicht zurück, blieb aber hoch. Ob es über vier Jahrzehnte eine Umverteilung gab, zeigt diese Reihe nicht ❓.",
      q=L("Deutsche Bundesbank, Monatsbericht Juli 2022", BBK)),
 dict(th="neo", f="1:31", st="o", a="Bei Hayek und den Gründervätern des Neoliberalismus finde sich ausdrücklich ein Hass auf 1789.",
      s="Eine Stelle bei Hayek wurde nicht genannt und nicht geprüft ❓.",
      q=""),
 dict(th="neo", f="1:34", st="t", a="Ludwig von Mises: Der Faschismus sei voll von den besten Absichten; sein Verdienst werde in der Geschichte ewig fortleben.",
      s="Die Sätze stehen in Mises’ Buch „Liberalismus“ (1927, S. 51). Das Mises Institute ordnet sie in einem eigenen Beitrag in ihren Zusammenhang ein; die umgebenden Sätze wurden hier nicht geprüft ❓.",
      q=L("Mises Institute: Mises on Fascism", MISES)),
]
_RF = ["bild", "dem", "macht", "geist", "medien", "imp", "rep", "neo"]
P.sort(key=lambda p: (_RF.index(p["th"]), int(p["f"].split(":")[0]) * 60 + int(p["f"].split(":")[1])))
zaehl = lambda th: {k: sum(1 for p in P if p["th"] == th and p["st"] == k) for k in "gtuo"}

# ---------- Diagramme ----------
kennan = {"typ": "groessen", "titel": "🌍 Kennan 1948: Reichtum und Bevölkerung", "einheit": "%",
    "zeilen": [
     {"n": "US-Anteil am Reichtum der Welt (laut Mausfeld)", "w": 50, "wt": "50 %", "art": "a", "u": "[1:08]"},
     {"n": "US-Anteil am Reichtum der Welt (PPS/23)", "w": 50, "wt": "„about 50%“", "art": "b"},
     {"n": "US-Anteil an der Weltbevölkerung (laut Mausfeld)", "w": 6.3, "wt": "6,3 %", "art": "a", "u": "[1:08]"},
     {"n": "US-Anteil an der Weltbevölkerung (PPS/23)", "w": 6.3, "wt": "6,3 %", "art": "b"}],
    "quelle": L("FRUS 1948, PPS/23 vom 24.02.1948", PPS23) + " – abgerufen 03.12.2026",
    "hinweis": "Schätzungen des Planungsstabs von 1948, keine heutigen Daten. Die Folgerung „Gewalt“ ist Mausfelds Lesart [seine Sicht]."}
ruestung = {"typ": "groessen", "titel": "🛡 Militärausgaben 2024", "einheit": "Mrd. US-$",
    "zeilen": [
     {"n": "Welt insgesamt", "w": 2718, "wt": "2.718", "art": "b"},
     {"n": "USA", "w": 997, "wt": "997 (37 %)", "art": "b", "u": "Mausfeld [1:10]: „übertreffen praktisch die gesamte Welt“"},
     {"n": "China (geschätzt)", "w": 314, "wt": "314 (12 %)", "art": "b"},
     {"n": "Russland (geschätzt)", "w": 149, "wt": "149 (5,5 %)", "art": "b"},
     {"n": "Deutschland", "w": 88.5, "wt": "88,5 (3,3 %)", "art": "b"},
     {"n": "Indien", "w": 86.1, "wt": "86,1 (3,2 %)", "art": "b"}],
    "quelle": L("SIPRI Fact Sheet „Trends in World Military Expenditure, 2024“, April 2025", SIPRI),
    "hinweis": "Laufende US-Dollar; Werte für China und Russland sind SIPRI-Schätzungen. Mausfeld nennt keine Zahl und kein Jahr."}
volkswille = {"typ": "groessen", "titel": "🗳 Regiert der Volkswille?", "einheit": "%",
    "zeilen": [
     {"n": "Westeuropa: „nicht erfüllt“ (laut Mausfeld, Gallup)", "w": 56, "wt": "56 % nein", "art": "a", "u": "[0:10]; Jahr und Umfrage ❓"},
     {"n": "Deutschland: „ja“", "w": 39, "wt": "39 %", "art": "b"},
     {"n": "Österreich: „ja“", "w": 38, "wt": "38 %", "art": "b"},
     {"n": "Vereinigtes Königreich: „ja“", "w": 45, "wt": "45 %", "art": "b"},
     {"n": "Italien: „ja“", "w": 47, "wt": "47 %", "art": "b"},
     {"n": "Schweiz: „ja“", "w": 69, "wt": "69 %", "art": "b"},
     {"n": "Finnland: „ja“", "w": 72, "wt": "72 %", "art": "b"},
     {"n": "Westeuropa: Wahlen frei und fair", "w": 77, "wt": "77 % Zustimmung", "art": "b"}],
    "quelle": L("Gallup International 2024/25, Pressemitteilung", GALLUP) + " · " + L("Ergebnisse nach Regionen", GALLR),
    "hinweis": "Die b-Werte stammen aus der Erhebung 2024/25 und zeigen den Anteil „ja“; Mausfelds Wert ist ein Nein-Anteil aus einer älteren Umfrage ❓ – nicht direkt vergleichbar."}
preis = {"typ": "groessen", "titel": "⚖️ Preisfrage 1780", "einheit": "Arbeiten",
    "zeilen": [
     {"n": "Einsendungen (laut Mausfeld)", "w": 42, "wt": "42", "art": "a", "u": "[0:30]; davon „zwei Drittel“ nein"},
     {"n": "Einsendungen", "w": 42, "wt": "42", "art": "b"},
     {"n": "davon gewertet", "w": 33, "wt": "33", "art": "b"},
     {"n": "Antwort: nein, nicht täuschen", "w": 20, "wt": "20", "art": "b"},
     {"n": "Antwort: ja, täuschen nützt", "w": 13, "wt": "13", "art": "b"}],
    "quelle": L("Naragon, Preisfragen der Berliner Akademie", NARAGON) + " · " + L("Universität Freiburg (CH)", UNIFR),
    "hinweis": "Fünf Arbeiten kamen zu spät, vier wurden ausgeschlossen. Eine zweite Quelle beschreibt die Mehrheit als eher täuschungsfreundlich (etwa 3 : 2)."}
banken = {"typ": "groessen", "titel": "🏦 Kosten der Bankenrettung", "einheit": "Mrd. €",
    "zeilen": [
     {"n": "Bankenrettung laut Mausfeld", "w": 50, "wt": "50", "art": "a", "u": "[0:11]"},
     {"n": "Rettung privater Banken bis Ende 2017", "w": 30, "wt": "rund 30", "art": "b"},
     {"n": "davon Fehlbetrag der FMSA", "w": 21, "wt": "21", "art": "b"},
     {"n": "davon IKB", "w": 9.3, "wt": "9,3", "art": "b"}],
    "quelle": L("Bundestag, hib 678/2018 zu Drucksache 19/4243", HIB),
    "hinweis": "Laut Bundesregierung noch kein Endergebnis; Landesbanken sind in den rund 30 Milliarden nicht enthalten ❓."}
vermoegen = {"typ": "groessen", "titel": "💶 Vermögen in Deutschland", "einheit": "% des Nettovermögens",
    "zeilen": [
     {"n": "obere 10 % der Haushalte (Mittel 2009–2021)", "w": 50, "wt": "über 50 %", "art": "b"},
     {"n": "untere 50 % (2009)", "w": 0.2, "wt": "0,2 %", "art": "b"},
     {"n": "untere 50 % (Mittel 2009–2021)", "w": 0.6, "wt": "0,6 %", "art": "b"},
     {"n": "untere 50 % (2021)", "w": 1.2, "wt": "über 1,2 %", "art": "b"}],
    "quelle": L("Deutsche Bundesbank, Monatsbericht Juli 2022 (22.07.2022)", BBK),
    "hinweis": "Bezug [0:54]: Mausfeld spricht von „jahrzehntelanger massiver Umverteilung von unten nach oben“ und den „oberen 1 %“; Zahlen nennt er nicht. Einen Wert für das oberste 1 % enthält die geöffnete Seite nicht ❓."}
NDIA = 6

# ---------- Reiter 1: Überblick ----------
NAB = 24
kopf = {"typ": "folge", "k": K, "kompakt": True, "art": "Vortrag", "kanal": "ApolutEcho",
    "titel": "Die Angst der Machteliten vor dem Volk", "gast": "Rainer Mausfeld",
    "rolle": "Psychologe und Kognitionsforscher, früher Professor für Allgemeine Psychologie an der Universität Kiel – Vortrag auf Einladung einer Hamburger IPPNW-Gruppe",
    "datum": "2016 ❓", "dauer": "1 Std. 38 Min.", "url": URL,
    "thema": "Wie Eliten das Volk als unmündig darstellen, Demokratie auf den Wahlakt verkürzen und Meinungen lenken – und warum Veränderung nach Mausfeld nur von unten kommen kann.",
    "kacheln": [["8", "Themen"], [str(len(P)), "Abgleich-Punkte"], [str(NDIA), "Diagramme"], [str(NAB), "Abschnitte"]],
    "wege": [[K + "ab", "📖", "Vortrag", "%d Abschnitte zum Aufklappen" % NAB], [K + "zeit", "🗓", "Zeitachse", "Ereignisse, Personen, Schriften, Begriffe, Zahlen"], [K + "abgleich", "⚖️", "Abgleich", "alle Punkte, Diagramme, Prüfstand"]]}

kurz = abs_("⚡ In 30 Sekunden", [
    "**Hirten und Herde:** Die Rede vom unmündigen Volk, das Führung braucht, sei eine Rechtfertigung der Herrschenden – von Platon bis heute [seine Sicht].",
    "**Illusion von Demokratie:** Das angeborene Freiheitsbedürfnis werde mit Wahlen abgespeist; Meinungsmanagement, Angst, Hass und Kampfbegriffe hielten die Kritik von den Zentren der Macht fern.",
    "**Imperium und Neoliberalismus:** Das Bild der USA als wohlwollende Macht sei tief eingeprägt; der Neoliberalismus richte sich gegen die Ideen von 1789. Veränderung könne nur von unten kommen.",
    "**Abgleich:** Kennan 1948, CIA und Kulturkongress, 65.000 NGOs, Jackson und Juncker decken sich; Preisfrage, Bankenrettung, Gallup und bpb nur teils; Strauss-Zitat und US-Rüstung „wie die ganze Welt“ weichen ab."])

TH = [{"k": "bild", "n": "Hirten und Herde"}, {"k": "dem", "n": "Illusion von Demokratie"}, {"k": "macht", "n": "Harte und weiche Macht"},
      {"k": "geist", "n": "Mentalvergiftung und Sprache"}, {"k": "medien", "n": "Medien und Schule"}, {"k": "imp", "n": "Das wohlwollende Imperium"},
      {"k": "rep", "n": "Repräsentative Demokratie"}, {"k": "neo", "n": "Neoliberalismus und Aufklärung"}]

def A(titel, von, bis, th, liste, dazu=None):
    liste = [re.sub(r"\s*\[\d:\d\d(?:–\d:\d\d)?\](?=[.!?]?$)", "", liste[0])] + liste[1:]   # Kopfzeile bekommt den Sprung von selbst
    b = {"typ": "abschnitt", "titel": "%s [%s–%s]" % (titel, von, bis), "th": th, "liste": liste}
    if dazu: b["dazu"] = dazu
    return b

AB = [
 A("🐑 Lämmer, Hirten und der Herdenbesitzer", "0:00", "0:04", "bild", [
    "Mausfeld dankt der Hamburger IPPNW-Gruppe für die Einladung. Den Obertitel mit den Lämmern behalte er auf Wunsch der Veranstalter; nun nehme er die Metapher selbst unter die Lupe.",
    "📌 Hirte und Herde seien schon früh ein Bild für Staatsmann und Volk; bei Platon gebe es bereits Zweifel, ob der Hirte an das Wohl der Schafe denkt oder an Mahlzeit und Verkauf [0:01–0:02].",
    "📌 Das Bild verdecke den Herdenbesitzer, dem der Hirte eigentlich verpflichtet sei. Es mache das Volk erst zum unmündigen Gegenüber einer Führungselite – und dieser Gegensatz sei das Fundament unserer heutigen Demokratievorstellung [0:03] [seine Sicht].",
    "💬 „Man kann die Lämmer nicht zum Sprechen bringen.“ [0:00]",
    "📚 [Ergänzung] Der Titel spielt auf seinen früheren Vortrag „Warum schweigen die Lämmer?“ an; dazu im Kompendium das " + KFM + "."]),
 A("🗽 Freiheitsbedürfnis und die Illusion von Demokratie", "0:04", "0:08", "dem", [
    "Freedom House zähle von 195 Staaten 125 Demokratien, zumindest Wahldemokratien. Mausfeld fragt, was Demokratie so anziehend macht – von unten und von oben gesehen.",
    "📌 Von unten: Menschen hätten von Natur aus ein Freiheitsbedürfnis. Étienne de La Boétie habe das 1549 als junger Mann ausgedrückt, Chomsky spreche vom angeborenen „instinct for freedom“ [0:04–0:05].",
    "📌 Von oben: nichts, denn Demokratie beschränke die Macht der Herrschenden. Die Spannung habe sich oft in Revolutionen entladen [0:05–0:06] [seine Sicht].",
    "📌 Ausweg der Herrschenden sei ein Ersatz: die Illusion von Demokratie – durch eine Rechtfertigungsideologie, eine auf den Wahlakt verkürzte Demokratie und fortlaufendes „Demokratiemanagement“ [0:06–0:07].",
    "📌 Ein „Kissinger-Berater“ (Name nicht genannt ❓) beschreibe demokratische Rhetorik als „Legitimationshülle“ für strategische Ziele [0:08].",
    "🔗 Zur Zahl von Freedom House im " + ABG + ": offen ❓."]),
 A("📊 Volkswille unerfüllt – und doch Zufriedenheit", "0:08", "0:12", "dem", [
    "Eine Briefmarke erinnert an die Volkssouveränität. Nach einer Gallup-Umfrage sagten in Westeuropa 56 %, dieser Grundgedanke sei nicht erfüllt.",
    "📌 Zugleich sei die Mehrheit mit den Regierenden weitgehend zufrieden; 68 % würden wieder die Parteien wählen, die für die Lage verantwortlich seien [0:10–0:11].",
    "📌 Das überrasche, denn die „Hirten“ hätten den Sozialstaat abgebaut, „50 Milliarden Volksvermögen“ in die Bankenrettung gesteckt, Überwachung, Militarisierung der EU und NATO-Erweiterung vorangetrieben [0:11–0:12] [seine Sicht].",
    "🔗 Im " + ABG + ": Gallup 2024/25 zeigt niedrige Ja-Anteile in mehreren Ländern (teils); die Bankenrettung kostete laut Bundesregierung bis 2017 rund 30 Milliarden (teils).",
    "❓ Welche Umfrage die 68 % ergab, sagt er nicht."], dazu=[volkswille, banken]),
 A("😠 Die Unzufriedenheit der Eliten", "0:12", "0:15", "dem", [
    "Nicht das Volk, sondern die Eliten seien unzufrieden. Gauck habe gesagt, nicht die Eliten, sondern die Bevölkerungen seien das Problem.",
    "📌 Gauck gehöre nicht zu den Machteliten, sondern zu ihrem „Personal“ [0:12] [seine Sicht].",
    "📌 In Foreign Policy und im Wall Street Journal finde sich der Ruf, die Eliten müssten gegen das „ignorante Volk“ zurückschlagen – nach „mindestens vier Jahrzehnten“ Klassenkampf von oben [0:13–0:14] [seine Sicht].",
    "💬 „Das Volk ist mit seinen Führungseliten zufrieden. Die Eliten sind aber nicht mit dem Volk zufrieden.“ [0:14]",
    "🔗 Foreign Policy 2016 deckt sich, Gauck nur aus zweiter Hand belegt – siehe " + ABG + "."]),
 A("⚔️ Harte Macht: der Melierdialog", "0:15", "0:18", "macht", [
    "Herrschende sicherten ihre Macht auf zwei Wegen: psychisch über Ideologie und Meinungsmanagement oder physisch über Gewalt.",
    "📌 Bei Thukydides fordert das demokratische Athen von der kleinen Insel Melos, die neutral bleiben wollte, Unterwerfung; sonst Vernichtung. Recht gelte nur zwischen Gleichstarken [0:15–0:17].",
    "💬 „Tue der Starke, was er könne. Und erleide der Schwache, was er müsse.“ [0:17]",
    "📌 Das sei das erste Beispiel für Realpolitik; Imperien kennten keine moralischen Kategorien. Harte Macht (Militär, wirtschaftlicher Druck) wecke aber Widerstand und koste [0:17–0:18] [seine Sicht].",
    "🔗 Thukydides spricht von 700 Jahren Bestehen der Stadt, nicht von Neutralität – " + ABG + "."]),
 A("🧲 Weiche Macht: billiger als Gewalt", "0:18", "0:22", "macht", [
    "Deshalb habe man „Soft Power“ entwickelt: Medien, Schulen, Stiftungen, Thinktanks – Techniken, die das psychische Immunsystem unterlaufen.",
    "📌 Harold Lasswell: Meinungsmanagement sei billiger als Gewalt oder Bestechung [0:19].",
    "📌 Ein einflussreicher Politikberater habe ein Buch mit dem Titel „Soft Power“ geschrieben; Thaler und Sunstein beschrieben mit „Nudge“ das „Schubsen“ der angeblich irrationalen Menschen [0:19–0:21].",
    "📌 Schon C. Wright Mills habe festgestellt, der öffentliche Diskurs sei durch psychologische Kriegsführung ersetzt [0:21] [seine Sicht].",
    "❓ Lasswells Satz konnte nicht am Original geprüft werden; der Name des Soft-Power-Autors fällt nicht (vermutlich Joseph Nye ❓)."]),
 A("🔬 Wissen über die Psyche als Machtmittel", "0:22", "0:24", "macht", [
    "Die Eliten wüssten über Thinktanks und Wissenschaft viel mehr über die Schwachstellen unseres Geistes als wir selbst.",
    "📌 Psychologen hätten Hunderte Einflüsse auf Entscheidungen gefunden, die sich als Ansatzpunkte für Manipulation eigneten (gezeigt: eine Wikipedia-Liste) [0:22–0:23].",
    "📌 Ein Zitat von 1949 besage, die Blüte von Psychologie und Sozialwissenschaften in den USA verdanke sich der Erforschung solcher Techniken [0:23] [seine Sicht].",
    "❓ Quelle des Zitats von 1949 nicht genannt; nicht geprüft."]),
 A("👑 Geborene Hirten, geborene Schafe", "0:24", "0:29", "bild", [
    "Jede Herrschaft brauche eine Rahmenerzählung. Die wirksamste teile die Menschen in geborene Herrscher und geborene Diener – schon bei Aristoteles.",
    "📌 Wer diese Unterscheidung erfand, nenne sich selbst „Elite“: Elite stehe überall für Plus, Volk für Minus [0:25–0:26] [seine Sicht].",
    "📌 Friedrich II. schrieb an Voltaire, das gemeine Volk wate im Schlamm seiner Vorurteile; Voltaire wundere sich, dass das Volk wie Tiere beschrieben werde [0:26–0:27].",
    "📌 Volk wie Elite seien ideologische Konstruktionen; das Volk gelte als irrational, launisch, triebhaft, die Elite als verantwortlich und weise – eine Rechtfertigung, auf der alle späteren Demokratiekonzepte aufbauten [0:27–0:29] [seine Sicht].",
    "❓ Die Jahreszahl „1850“ für den neuen Volksbegriff [0:26] passt nicht zu Friedrich II. und Voltaire (18. Jh.); vermutlich Versprecher [unklar]."]),
 A("⚖️ Darf man das Volk täuschen?", "0:29", "0:32", "bild", [
    "Friedrich II. ließ die Berliner Akademie 1780 eine Preisfrage beantworten: ob es nützlich sei, das Volk zu täuschen.",
    "📌 Von 42 Arbeiten hätten zwei Drittel Nein gesagt, ein Drittel Ja; der Preis sei geteilt worden, unter anderem an den Volksaufklärer Rudolf Zacharias Becker [0:30–0:31].",
    "📌 Heute lebten wir in der „Gegenaufklärung“: Lügen gehöre zum Geschäft von Politik und Medien; er verweist auf ein Buch von Mearsheimer [0:31] [seine Sicht].",
    "💬 Juncker: „Wenn es ernst wird, muss man lügen.“ [0:32]",
    "🔗 Im " + ABG + ": 42 Einsendungen, 33 gewertet, 20 Nein, 13 Ja – die Quellen beschreiben die Mehrheit aber unterschiedlich (teils). Juncker deckt sich (2011)."], dazu=[preis]),
 A("😶 Apathie als Ziel", "0:32", "0:37", "geist", [
    "Am einfachsten hätten es die Hirten, wenn das Volk gar kein Interesse an der Wahrheit mehr habe.",
    "📌 Hannah Arendt: Ziel totalitärer Systeme sei nicht eine bestimmte Überzeugung, sondern Menschen ohne Fähigkeit zur Überzeugung [0:33].",
    "📌 Robert Michels (ehernes Gesetz der Oligarchie) und die Literatur der 1920er Jahre hätten offen von der passiven Wählerschaft als Ziel gesprochen [0:34–0:35].",
    "📌 Leo Strauss, „Hausphilosoph“ der Neokonservativen, nenne Wahlapathie das „Salz der Demokratie“ [0:35–0:36].",
    "📌 Die Eliten fürchteten nichts mehr als den mündigen Bürger [0:36] [seine Sicht].",
    "🔗 Strauss gibt die Ansicht in seiner Rede 1959 als vorherrschende Lehrmeinung wieder, nicht als eigene – Unterschied, siehe " + ABG + ".",
    "❓ Das Michels-Zitat zur „passiven Wählerschaft“ erinnert an Schumpeter; nicht geprüft."]),
 A("☠️ Mentalvergiftung: Hass, Angst, Falschwörter", "0:37", "0:41", "geist", [
    "Mausfeld nennt Manipulation, die das geistige Immunsystem lahmlegen soll, behelfsweise „Mentalvergiftung“ – affektiv oder kognitiv.",
    "📌 Affektiv: Hass auf „Sozialschmarotzer“, „Asylanten“ oder Putin lenke die Veränderungsenergie von den Zentren der Macht auf Ablenkziele; Lasswell habe in den 1920ern gesagt, die Medien müssten den Hass lenken [0:37–0:38] [seine Sicht].",
    "📌 Angst vor sozialem Abstieg blockiere das Denken; dazu Konsumismus [0:38].",
    "📌 Kognitiv: „orwellsche Falschwörter“ nutzten unseren Wortaberglauben. Jedes Wort sei ein „Päckchen“ ideologischer Vorannahmen, das man vor dem Gebrauch aufschnüren müsse [0:39–0:41].",
    "❓ Die Lasswell-Stelle zum Hass wurde nicht geprüft."]),
 A("🚧 Kampfbegriffe und gedankliche Sperrgebiete", "0:41", "0:46", "geist", [
    "Begriffe wie „Querfront“ und „Verschwörungstheorie“ hätten eine „Verklammerungslogik“: Kritik an den Zentren der Macht werde mit geächteten Themen verbunden.",
    "📌 So entstehe ein „gedankliches Sperrgebiet“; wer es betrete, zahle mit medialer Ächtung [0:42–0:43] [seine Sicht].",
    "📌 „Antiamerikanismus“ habe es als kulturellen Rassismus im Bildungsbürgertum gegeben (Beispiel Heidegger); heute diene der Begriff meist der Abwehr von Kritik [0:43–0:45].",
    "📌 Er beruft sich auf ein Buch des Historikers Friedman: Antiamerikanismus als Kampfbegriff zur Stütze des „amerikanischen Exzeptionalismus“ [0:45].",
    "📚 [Ergänzung] Gemeint ist vermutlich Max Paul Friedman, „Rethinking Anti-Americanism“ (2012) ❓ – nicht geöffnet."]),
 A("🦅 Exzeptionalismus und Nürnberg", "0:46", "0:50", "imp", [
    "Der Exzeptionalismus sei die „Hausideologie“ der USA: Sie seien so einzigartig, dass sie internationale Abkommen nur befolgten, wenn es ihnen nütze.",
    "📌 Das Prinzip der „moralischen Äquivalenz“ werde abgelehnt; die Taten der USA dürften nicht wie die anderer Staaten bewertet werden [0:47–0:48] [seine Sicht].",
    "📌 Der Nürnberger Hauptankläger Robert Jackson habe gesagt, die Nürnberger Grundsätze gälten auch für die USA; Chomsky: Danach hätte jeder US-Nachkriegspräsident gehängt werden müssen [0:48–0:49].",
    "📌 Obama und Hillary Clinton bekennten sich zum Exzeptionalismus, Cheney habe ein Buch „Exceptional“ geschrieben; in deutschen Medien komme das Thema nicht vor [0:49–0:50] [seine Sicht].",
    "🔗 Jackson (London, 23.07.1945) und Chomsky decken sich mit der Wiedergabe – " + ABG + ".",
    "❓ Das Cheney-Buch (Untertitel: „Shany“) wurde nur als Suchtreffer gesehen, nicht geöffnet."]),
 A("🗣 Populismus und „Elitenhasser“", "0:50", "0:55", "geist", [
    "„Populismus“ heiße eigentlich: vereinfachen, in der Sprache des Volkes sprechen – das täten auch die Volksparteien. Der Vorwurf ziele auf die Kritik an Eliten.",
    "📌 Der Rechtspopulismus wolle keine Elitenkritik, sondern andere, nationalistische Eliten für einen „ethnisch homogenen Volkskörper“ [0:51–0:52] [seine Sicht].",
    "📌 Das erlaube den Volksparteien wieder eine Verklammerung: Wer Eliten kritisiere, neige zum Rassismus [0:53].",
    "📌 Ein Leitartikel des Chefredakteurs der „Welt“ (Name nicht genannt ❓) setze linke und rechte „Elitenhasser“ gleich und sage, die Schwachen profitierten – für Mausfeld die „Urlüge“ des Trickle-down [0:53–0:55] [seine Sicht].",
    "🔗 Zur Vermögensverteilung in Deutschland im " + ABG + " (Bundesbank, teils)."], dazu=[vermoegen]),
 A("📰 Tagesaktuelle Indoktrination: die bpb-Faustregel", "0:55", "0:58", "medien", [
    "Mausfeld unterscheidet tagesaktuelle Indoktrination (Nachrichten) von Tiefenindoktrination, die ganze Denkmöglichkeiten unsichtbar mache.",
    "📌 Dass Medien ein angemessenes Bild der Lage liefern, sei seit über 100 Jahren auch empirisch widerlegt [0:56–0:57] [seine Sicht].",
    "📌 Die Bundeszentrale für politische Bildung nenne als Merkmal von Propaganda: Seiten eines Themas nicht darlegen, Meinung und Information vermischen [0:57–0:58].",
    "📌 Danach seien „90 % unserer Leitmedien Propaganda“ [0:58] [seine Sicht].",
    "🔗 Die bpb-Definition deckt sich; die 90 % sind seine Einschätzung ohne genannte Studie – " + ABG + "."]),
 A("🏫 Tiefenindoktrination in der Schule", "0:58", "1:01", "medien", [
    "Die Schulen seien für die Tiefenindoktrination wichtiger als die Medien, aber aus dem Blick geraten.",
    "📌 Die allgemeine Schulpflicht sei eingeführt worden, um gehorsame Staatsbürger und fromme Kirchgänger zu erziehen, nicht mündige Bürger [0:59] [seine Sicht].",
    "📌 Bertrand Russell (1922): Bildungssysteme sollten das Volk dem Willen der Herrschenden gefügig machen; ohne Täuschung in den Schulen ließe sich der Schein der Demokratie nicht wahren [0:59–1:00].",
    "📌 Als Beispiele kündigt er an: die Idee des wohlwollenden Imperiums und die repräsentative Demokratie [1:00–1:01].",
    "❓ Russells Text (vermutlich „Free Thought and Official Propaganda“, 1922 ❓) und die Geschichte der Schulpflicht wurden nicht geprüft."]),
 A("🎭 Das wohlwollende Imperium", "1:01", "1:05", "imp", [
    "Nach dem Zweiten Weltkrieg sei besonders in Deutschland systematisch die Idee eingepflanzt worden, es gebe moralisch gute Imperien – für Mausfeld so absurd wie „vegetarische Löwen“.",
    "📌 Ein US-Planungsprogramm für Information, Propaganda und Kultur sei gefolgt vom „CIA-Kongress für kulturelle Freiheit“, der die amerikanische Sicht tief eingeprägt habe [1:01–1:02] [seine Sicht].",
    "📌 Geplant habe das vor allem der Council on Foreign Relations, die „mächtigste NGO“; deutscher Ableger sei die Deutsche Gesellschaft für Auswärtige Politik [1:02–1:03].",
    "📌 Das Wort „Ubique“ im Logo deutet er als Anspruch auf eine Pax Americana nach dem Vorbild der Pax Romana, mit Verweis auf eine Münze Neros [1:03–1:04] [seine Sicht].",
    "🔗 Die CIA-Finanzierung des Kongresses ist durch die CIA selbst belegt (1950, bekannt 1967) – " + ABG + ".",
    "❓ Logo-Deutung und Nero-Münze nicht geprüft."]),
 A("🏛 Rom als Vorbild und Kennans Papier", "1:05", "1:10", "imp", [
    "US-Eliten bezögen sich immer wieder auf Rom: Robert Kagan (Ehemann von Victoria Nuland) spreche von größerer Macht als je eine Nation, Charles Krauthammer von einem „einzigartig wohlwollenden Imperium“.",
    "📌 Nuland verbindet er mit „5 Milliarden für die Ukraine“ als Vorbereitung eines Systemwechsels [1:05] [seine Sicht].",
    "📌 Tacitus lasse einen Feldherrn über Rom sagen: Wo sie eine Wüste schaffen, nennen sie es Frieden [1:07].",
    "📌 George F. Kennan, ein „echter Realpolitiker“, habe 1997 vor der NATO-Osterweiterung gewarnt und 1948 geschrieben: 50 % des Reichtums, 6,3 % der Bevölkerung – dafür müsse man auf Sentimentalitäten verzichten [1:07–1:09].",
    "📌 Für Eliten bedeute das Gewalt; Deutschland lebe ökologisch über seine Verhältnisse und folge derselben Logik („in Afrika verteidigt“) [1:09–1:10] [seine Sicht].",
    "🔗 Kennans Papier PPS/23 (1948) und der Zeitungsbeitrag 1997 decken sich; Nuland nur teils – " + ABG + ".",
    "❓ Die Tacitus-Stelle (Agricola) ließ sich nicht öffnen; Zitate von Kagan, Krauthammer und Clinton nicht geprüft."], dazu=[kennan]),
 A("🌐 Rüstung, Stützpunkte, Einkreisung", "1:10", "1:14", "imp", [
    "Für die „Benevolenz“ nennt er Rüstungsausgaben: Die USA übertreffen „praktisch die gesamte Welt“.",
    "📌 Die New York Times habe aus einem CIA-Bericht über die Unterstützung von Aufständischen in sechs Jahrzehnten berichtet; Chomsky folgert, die USA seien nach ihren eigenen Maßstäben ein führender „terroristischer Staat“ [1:10–1:11] [seine Sicht].",
    "📌 George Friedman habe gesagt, die USA kontrollierten alle Ozeane; keine Nation habe je so viele Militärstützpunkte gehabt [1:11–1:12].",
    "📌 Ein Zitat von 1957 (Untertitel: „Arn Schmitz“ ❓) frage, wer wen eingekreist habe – Stützpunkte von Norwegen bis zu den Kurilen [1:12].",
    "📌 Bei einer Konfrontation zwischen Russland und den USA werde Europa das atomare Schlachtfeld sein [1:13–1:14] [seine Sicht].",
    "🔗 SIPRI 2024: USA 37 % der weltweiten Militärausgaben – mehr als jedes Land, aber weniger als alle übrigen zusammen (Unterschied)."], dazu=[ruestung]),
 A("🤝 NGOs und der Russian Democracy Act", "1:14", "1:18", "imp", [
    "Mit Arundhati Roy spricht er von der „NGO-isierung des Widerstands“: Ein weltweites Netz von NGOs leiste teils humanitäre Arbeit, sei aber seinen Geldgebern verpflichtet.",
    "📌 Auch bekannte Organisationen wie Avaaz oder Human Rights Watch lenkten Empörung auf Ablenkthemen [1:15–1:16] [seine Sicht].",
    "📌 Im Rahmen des Russian Democracy Act hätten die USA Russland mit 65.000 NGOs „überzogen“ – umgekehrt wären schon 500 russische NGOs in den USA undenkbar [1:16–1:17].",
    "📌 Das Bild der USA als wohlwollendes Imperium sei die erfolgreichste Tiefenindoktrination der Geschichte nach religiösen [1:17–1:18] [seine Sicht].",
    "🔗 Die Zahl 65.000 steht im Gesetz von 2002 selbst – " + ABG + ".",
    "❓ Roys Text und die Rolle einzelner NGOs wurden nicht geprüft."]),
 A("🗳 Repräsentative Demokratie als Demokratieabwehr", "1:18", "1:22", "rep", [
    "Bis Mitte des 19. Jahrhunderts habe Demokratie als „Pöbelherrschaft“ gegolten. Die US-Gründerväter hätten eine Republik gewollt, keine Demokratie.",
    "📌 „Wem das Land gehört, der soll es auch regieren“; Ziel der Verfassung sei die Sicherung der Eigentumsordnung gewesen [1:18–1:19] [seine Sicht].",
    "📌 „Repräsentative Demokratie“ sichere die Herrschaft der Eliten; Schumpeter: Demokratie als Konkurrenzkampf um Wählerstimmen, also Elitendemokratie [1:19–1:20].",
    "📌 Kritik komme aus dem ganzen Spektrum: Hannah Arendt, ein früherer Richter am Bundesverfassungsgericht („kompetitive Oligarchie“, Name nicht genannt ❓), Ingeborg Maus („Refeudalisierung“), C. Wright Mills („organisierte Unverantwortlichkeit“) [1:20–1:21].",
    "❓ Der Satz der Gründerväter (oft John Jay zugeschrieben) und die genannten Zitate wurden nicht geprüft."]),
 A("🔄 Wahlen als Schauspiel – und Alternativen", "1:22", "1:28", "rep", [
    "Selbst das Wall Street Journal nenne Wahlen ein theatralisches Schauspiel; dass man das merke, werde dem „Russen“ zugeschrieben – etwa im Bericht „The Kremlin Playbook“ einer Denkfabrik.",
    "📌 Gerd Arntz habe die Parteien in den 1920er Jahren als „Wahldrehscheibe“ gezeichnet; Mussolini habe gespottet, wählen könne man bis zur Langeweile [1:23–1:24].",
    "💬 „Die Wahl ist der uninteressanteste Aspekt von Demokratie.“ [1:24]",
    "📌 Es gebe seit 100 Jahren ausgearbeitete Alternativen: Rätedemokratie, partizipatorische, deliberative Demokratie [1:25].",
    "📌 Die völkische Rechte kritisiere die repräsentative Demokratie ebenfalls, wolle aber vom Demos zum Ethnos und letztlich die Abschaffung der Demokratie im Sinne der Aufklärung; das werde wieder zur Verklammerung genutzt [1:25–1:27] [seine Sicht].",
    "📚 Als Lektüre nennt er Bücher von Daniela Dahn und Ellen Meiksins Wood sowie eines dritten Demokratietheoretikers (Name nicht verständlich ❓) [1:27].",
    "❓ WSJ-Zitat, Arntz-Bild und Mussolini-Zitat nicht geprüft."]),
 A("🌑 Unsichtbare Zentren der Macht", "1:28", "1:31", "rep", [
    "Der Vorteil der repräsentativen Demokratie für die Eliten: Die Veränderungsenergie verpuffe in der Wahl anderer Hirten aus dem Personal des Herdenbesitzers.",
    "📌 „Die im Dunkeln sieht man nicht“ – die eigentlichen Zentren der Macht seien unsichtbar; im Feudalismus habe man sie noch gesehen [1:28–1:29].",
    "📌 In den letzten Jahrzehnten habe es eine riesige Machtverschiebung von Regierungen zu Großkonzernen gegeben; ökonomische Macht werde in politische verwandelt [1:29–1:30] [seine Sicht].",
    "📌 Konzerne nennt er „totalitäre Strukturen“ ohne Rechenschaft; das Programm des Neoliberalismus sei eine „Verrechtlichung“ der Interessen der Besitzenden [1:30–1:31] [seine Sicht].",
    "🔗 Für die USA fanden Gilens und Page 2014 großen Einfluss wirtschaftlicher Eliten und kaum eigenen Einfluss der Durchschnittsbürger (teils, mit Grenzen) – " + ABG + ".",
    "❓ Das Bild nennt er „von Johannes Kepler“ (Untertitel); der Satz stammt aus Brechts „Dreigroschenoper“ ❓ [unklar]."]),
 A("🧩 Neoliberalismus, Faschismus und 1789", "1:31", "1:38", "neo", [
    "Zum Schluss vergleicht er Neoliberalismus und Faschismus. Bei Hayek und anderen Gründern des Neoliberalismus finde sich ein Hass auf 1789 – das Jahr der Menschen- und Bürgerrechte.",
    "📌 Neoliberalismus: Sozialdarwinismus, Elitenoligarchie, Mythos freier Markt – „Du bist nichts, der Markt ist alles“. Faschismus: Mythos Nation und Rasse – „Du bist nichts, dein Volk ist alles“. Es gebe wichtige Unterschiede, aber Strukturähnlichkeiten [1:31–1:33] [seine Sicht].",
    "📌 Goebbels habe gesagt, damit werde das Jahr 1789 aus der Geschichte gestrichen; Ludwig von Mises habe dem Faschismus „die besten Absichten“ bescheinigt [1:33–1:34].",
    "📌 1789 stehe für den mündigen Bürger und die Gleichwertigkeit aller Menschen – nicht Gleichheit; die Gegenaufklärung setze die eigene Gruppe vorn an [1:34–1:35].",
    "📌 Wir seien „entpolitisiert“, in Apathie getrieben und vom Besten der Ideengeschichte entwurzelt. Mehr als 50 Jahre Elitendemokratie hätten Zerstörung gebracht; Veränderung könne nur von unten kommen [1:36–1:38] [seine Sicht].",
    "💬 „Die notwendige Veränderungsenergie kann nur von unten kommen, von uns.“ [1:37]",
    "🔗 Mises 1927 deckt sich mit dem Wortlaut; Hayek und Goebbels offen ❓ – " + ABG + "."])]
assert len(AB) == NAB, len(AB)
T = [(re.search(r"\[(\d:\d\d)–", b["titel"]).group(1), re.search(r"–(\d:\d\d)\]", b["titel"]).group(1), re.sub(r"^\S+\s|\s\[.*$", "", b["titel"]), b["th"]) for b in AB]
mi = lambda s: int(s.split(":")[0]) * 60 + int(s.split(":")[1])

FI = {"bild": "🐑", "dem": "🗽", "macht": "⚔️", "geist": "☠️", "medien": "📰", "imp": "🦅", "rep": "🗳", "neo": "🧩"}
SATZ = {
 "bild": ("Das Bild vom Hirten und der unmündigen Herde rechtfertigt Herrschaft – seit Platon und Aristoteles [seine Sicht].", [
    "Der Herdenbesitzer bleibt unsichtbar.",
    "Elite und Volk als ideologische Konstruktionen.",
    "Preisfrage 1780: Darf man das Volk täuschen?"]),
 "dem": ("Das Freiheitsbedürfnis wird mit einer Illusion von Demokratie abgespeist [seine Sicht].", [
    "Freiheitsinstinkt von unten, kein Interesse von oben.",
    "Umfragen: Volkswille unerfüllt, aber Zufriedenheit.",
    "Die Eliten sind mit dem Volk unzufrieden."]),
 "macht": ("Harte Macht weckt Widerstand – weiche Macht ist billiger und unterläuft ihn [seine Sicht].", [
    "Melierdialog: Recht nur zwischen Gleichstarken.",
    "Lasswell, Soft Power, Nudge.",
    "Eliten wissen mehr über unsere Psyche als wir."]),
 "geist": ("Apathie, Hass, Angst und Kampfbegriffe sollen das Denken lahmlegen [seine Sicht].", [
    "Wahlapathie als Ziel.",
    "Wörter als Päckchen voller Vorannahmen.",
    "Verklammerung: Querfront, Verschwörungstheorie, Populismus."]),
 "medien": ("Medien und vor allem Schulen prägen Weltbilder, bis Alternativen undenkbar werden [seine Sicht].", [
    "bpb-Faustregel zur Propaganda.",
    "Schulpflicht für Gehorsam.",
    "Russell 1922."]),
 "imp": ("Das Bild der USA als wohlwollendes Imperium sei die erfolgreichste Tiefenindoktrination [seine Sicht].", [
    "Exzeptionalismus und Nürnberger Maßstäbe.",
    "Kulturkongress, Rom, Kennan 1948.",
    "Rüstung, Stützpunkte, NGOs."]),
 "rep": ("Repräsentative Demokratie diente von Anfang an der Abwehr echter Demokratie [seine Sicht].", [
    "Gründerväter, Schumpeter, Elitendemokratie.",
    "Wahl als uninteressantester Aspekt; Alternativen.",
    "Die Zentren der Macht sind unsichtbar."]),
 "neo": ("Neoliberalismus richtet sich gegen die Ideen von 1789; Veränderung kann nur von unten kommen [seine Sicht].", [
    "Strukturähnlichkeiten mit dem Faschismus.",
    "Gleichwertigkeit aller Menschen als Kern der Aufklärung.",
    "Aufruf zur Veränderung von unten."])}
felder = []
for th in _RF:
    ab = [t for t in T if t[3] == th]
    felder.append({"k": th, "n": next(x["n"] for x in TH if x["k"] == th), "i": FI[th], "von": ab[0][0], "bis": ab[-1][1],
                   "min": sum(mi(b) - mi(a) for a, b, _, _ in ab), "satz": SATZ[th][0], "kern": SATZ[th][1], "st": zaehl(th)})
GES = sum(f["min"] for f in felder)
themen = {"typ": "themenfelder", "k": K, "titel": "🧭 Worum es geht – acht Themen",
    "text": "Der Balken zeigt die Anteile an %d Minuten Vortrag. Karte antippen: Kernaussagen und Sprung ins Video." % GES,
    "felder": felder}

BT_TEXT = "Hier steht nur, ob Gesagtes und Daten übereinstimmen – kein Urteil darüber, wer Recht hat. Punkt antippen: Daten und Quelle."
bilanz = {"typ": "bilanz", "k": K, "titel": "⚖️ Abgleich auf einen Blick", "text": BT_TEXT, "punkte": P, "zeige": 8, "mehr": "Alle %d Punkte mit Quellen" % len(P)}

faden = abs_("Drei Leitgedanken", [
    "[seine Sicht] In allen Gesellschaften stehen wenige Herrschende vielen Beherrschten gegenüber. Weil Menschen ein angeborenes Freiheitsbedürfnis haben, sichern Herrschende ihre Stellung lieber mit weicher Macht als mit Gewalt – mit dem Bild vom unmündigen Volk, das Führung braucht.",
    "[seine Sicht] Demokratie wird dabei auf die Wahl verkürzt. Meinungsmanagement in Medien und Schulen, Angst, Hass und Kampfbegriffe lenken die Veränderungsenergie auf Ablenkziele; das Bild vom wohlwollenden US-Imperium und die repräsentative Demokratie gelten als selbstverständlich.",
    "[seine Sicht] Die eigentliche Macht liegt bei Konzernen und Besitzenden, für Wahlen unerreichbar. Gegen die neoliberale Gegenaufklärung stellt er die Ideen von 1789 – Mündigkeit und Gleichwertigkeit aller Menschen; Veränderung muss von unten kommen. Was Daten zu einzelnen Aussagen sagen, steht im Abgleich."])

hinweis = hin("**Politisches Thema:** Mausfelds Deutungen sind als „[seine Sicht]“ gekennzeichnet; daneben steht, was Dokumente, Studien und amtliche Daten sagen. Andere Sichtweisen auf Demokratie, Eliten und Medien gibt es; ein Urteil, wer Recht hat, steht hier nicht. Die Bewertung bleibt bei dir.")

steck = tab(["🗂 Steckbrief", ""],
    ["Titel", "Prof. Dr. Rainer Mausfeld: Die Angst der Machteliten vor dem Volk"],
    ["Kanal", "ApolutEcho (YouTube, Wiederveröffentlichung) – " + L("Video ansehen", URL)],
    ["Form", "Vortrag vor Publikum, ohne Fragerunde im Transkript; kein Gastgeber spricht"],
    ["Anlass", "Einladung einer Hamburger IPPNW-Gruppe [0:00] (Untertitel: „IBNW“); Ort, Tag und Saal nicht gefunden ❓. Er erwähnt seinen Lämmer-Vortrag „im letzten Jahr“. Eine erweiterte schriftliche Fassung erschien am 19.02.2017 – " + L("Freitag-Blog, 20.02.2017", FREITAG)],
    ["Redner", "Rainer Mausfeld, geboren 1949; seit 1993 Professor für Kognitionswissenschaft am Institut für Psychologie der Universität Kiel (auf der Seite der Kieler Graduiertenschule als ehemaliges Mitglied geführt); Schwerpunkt Wahrnehmungsforschung – " + L("Universität Kiel", KIEL)],
    ["Länge", "1 Std. 38 Min."],
    ["Datum", "❓ – Datum der Wiederveröffentlichung bei ApolutEcho und Datum des Vortrags nicht gefunden (Transkript abgerufen am 03.12.2026)"],
    ["Grundlage", "automatisch erzeugte Untertitel; Hörfehler berichtigt (z. B. „Leswell“ → Lasswell, „Schomski“ → Chomsky, „Leos Traus“ → Leo Strauss, „Shany“ → Cheney, „Ingeborgmaus“ → Ingeborg Maus, „Bahayek“ → Hayek, „Gürbels“ → Goebbels); Unklares mit ❓"],
    ["Weggelassen", "eine unbestimmte Andeutung über das Privatleben einer US-Diplomatin [1:05]"],
    ["Auch bei Mausfeld", KFM])

diagramme = {"typ": "diagramme", "titel": "📊 Die Zahlen auf einen Blick", "text": "Dunkelgrau: im Vortrag genannt. Farbig: Dokumente, Studien und amtliche Daten.",
    "tafeln": [{"n": "Kennan 1948", "b": kennan}, {"n": "Militärausgaben", "b": ruestung}, {"n": "Volkswille", "b": volkswille}]}
baum = {"typ": "baum", "titel": "🌳 Themenbaum des Vortrags", "wurzel": "Machteliten und Volk",
  "unter": "Rainer Mausfeld · Vortrag · 1 Std. 38 Min.",
  "knoten": [
   {"t": "🐑 Hirten und Herde", "k": [{"t": "Der Herdenbesitzer [0:03]"}, {"t": "Geborene Hirten [0:25]"}, {"t": "Preisfrage 1780 [0:30]"}]},
   {"t": "🗽 Illusion von Demokratie", "k": [{"t": "Freiheitsinstinkt [0:04]"}, {"t": "Umfragen [0:10]"}, {"t": "Unzufriedene Eliten [0:12]"}]},
   {"t": "⚔️ Harte und weiche Macht", "k": [{"t": "Melierdialog [0:15]"}, {"t": "Soft Power, Nudge [0:19]"}, {"t": "Wissen über die Psyche [0:22]"}]},
   {"t": "☠️ Mentalvergiftung", "k": [{"t": "Apathie [0:33]"}, {"t": "Hass und Angst [0:37]"}, {"t": "Kampfbegriffe [0:41]"}, {"t": "Populismus [0:50]"}]},
   {"t": "📰 Medien und Schule", "k": [{"t": "bpb-Faustregel [0:57]"}, {"t": "Schulpflicht, Russell [0:59]"}]},
   {"t": "🦅 Wohlwollendes Imperium", "k": [{"t": "Exzeptionalismus [0:46]"}, {"t": "Kulturkongress [1:02]"}, {"t": "Kennan 1948 [1:08]"}, {"t": "Rüstung, NGOs [1:10]"}]},
   {"t": "🗳 Repräsentative Demokratie", "k": [{"t": "Gründerväter [1:18]"}, {"t": "Alternativen [1:25]"}, {"t": "Unsichtbare Macht [1:28]"}]},
   {"t": "🧩 Neoliberalismus", "k": [{"t": "Vergleich mit Faschismus [1:32]"}, {"t": "Ideen von 1789 [1:34]"}, {"t": "Von unten [1:37]"}]}]}
klapp = lambda t, u, *b: {"typ": "klapp", "titel": t, "unter": u, "bloecke": list(b)}
r1 = R(K, G + ": Überblick", kopf, kurz, themen, diagramme, bilanz, hinweis,
       klapp("🔦 Aus Mausfelds Sicht – der rote Faden", "sein Standpunkt in drei Sätzen", faden),
       klapp("🌳 Themenbaum und Skizzen", "Gliederung des Vortrags, zwei Zeichnungen", baum,
             {"typ": "illu", "id": "machteliten_herde", "titel": "Skizze: Herdenbesitzer, Hirten, Herde (Darstellung laut Mausfeld, schematisch)"},
             {"typ": "illu", "id": "machteliten_ruestung", "titel": "Skizze: Anteile an den weltweiten Militärausgaben 2024 (Daten: SIPRI)"}),
       klapp("🗂 Steckbrief", "Kanal, Anlass, Redner, Grundlage", steck))

# ---------- Reiter 2: Vortrag ----------
r2 = R(K + "ab", G + ": Vortrag",
       txt("Das Band zeigt die Themen im Zeitverlauf. Abschnitt antippen: Kernaussagen 📌, kurze Zitate 💬, Ergänzungen 📚 und Offenes ❓; Mausfelds Deutungen tragen „[seine Sicht]“. Wo es passt, steht das Diagramm im Abschnitt. Zeitangaben springen ins Video."),
       {"typ": "gespraech", "dauer": "1:38", "themen": TH, "teile": [{"von": a, "bis": b, "t": t, "th": th} for a, b, t, th in T]},
       *AB)

# ---------- Reiter 3: Zeitachse und Verzeichnisse ----------
def Z(z, j, t, f="", e=False): return {"z": z, "j": j, "t": t, "f": ("[%s]" % f) if f else "", "e": e}
zeit = {"typ": "zeitachse", "titel": "🗓 Zeitachse – Ereignisse, die im Vortrag vorkommen", "eintraege": [
    Z("5. Jh. v. Chr.", -416, "Melierdialog bei Thukydides: Athen fordert von der neutralen Insel Melos Unterwerfung (Jahr ❓).", "0:15"),
    Z("4. Jh. v. Chr.", -340, "Aristoteles unterscheidet Menschen, die zum Herrschen, und solche, die zum Dienen geboren seien.", "0:25"),
    Z("1. Jh. n. Chr.", 60, "Münze Kaiser Neros mit „Ubique“ – laut Mausfeld Sinnbild der Pax Romana (nicht geprüft ❓).", "1:03"),
    Z("um 100 n. Chr.", 98, "Tacitus: „Wo sie eine Wüste schaffen, nennen sie es Frieden“ – einem Feldherrn in den Mund gelegt (Jahr ❓).", "1:07"),
    Z("1549", 1549, "Étienne de La Boétie schreibt seine Streitschrift über die freiwillige Knechtschaft.", "0:04"),
    Z("18. Jh.", 1750, "Friedrich II. an Voltaire über das „gemeine Volk“; im Vortrag „1850“ [unklar].", "0:26"),
    Z("📚 1779", 1779, "Friedrich II. lässt die Akademie auf Anregung d’Alemberts fragen, ob Täuschung dem Volk nützt; Frist 01.01.1780.", "", True),
    Z("1780", 1780, "Preisfrage entschieden: Preis geteilt zwischen Castillon (Ja) und Rudolf Zacharias Becker (Nein).", "0:30"),
    Z("1789", 1789, "Erklärung der Menschen- und Bürgerrechte – für Mausfeld Symbol der Aufklärung.", "1:31"),
    Z("Mitte 19. Jh.", 1850, "Bis dahin gilt Demokratie laut Mausfeld als „Pöbelherrschaft“.", "1:18"),
    Z("1920er", 1925, "Literatur zum „Demokratiemanagement“; Lasswell über gelenkten Hass; Gerd Arntz’ „Wahldrehscheibe“.", "0:35"),
    Z("1922", 1922, "Bertrand Russell: Bildungssysteme sollen das Volk gefügig machen.", "1:00"),
    Z("📚 1927", 1927, "Ludwig von Mises, „Liberalismus“: Satz über die „besten Absichten“ des Faschismus.", "1:34", True),
    Z("📚 23.07.1945", 1945, "Robert Jackson in London: Vertragsbrüche seien Verbrechen, ob die USA oder Deutschland sie begehen.", "0:48", True),
    Z("📚 24.02.1948", 1948, "Planungspapier PPS/23: „50 % des Reichtums, 6,3 % der Bevölkerung“.", "1:08", True),
    Z("1949", 1949, "Zitat über die Blüte der Sozialwissenschaften durch Soft-Power-Forschung (Quelle ❓).", "0:23"),
    Z("📚 1949", 1949, "Rainer Mausfeld geboren.", "", True),
    Z("📚 26.06.1950", 1950, "Konferenz im Titania-Palast West-Berlin, Beginn des Kongresses für kulturelle Freiheit; von der CIA geplant und bezahlt.", "1:02", True),
    Z("1957", 1957, "Zitat zur „Einkreisung“ durch US-Stützpunkte (Autor im Untertitel unklar ❓).", "1:12"),
    Z("📚 06.06.1959", 1959, "Leo Strauss, Rede „What Is Liberal Education?“ – gibt die Ansicht über Wahlapathie als vorherrschende Lehrmeinung wieder.", "0:35", True),
    Z("1960er", 1962, "C. Wright Mills: öffentlicher Diskurs durch psychologische Kriegsführung ersetzt.", "0:21"),
    Z("📚 1966/1967", 1967, "CIA trennt sich vom Kulturkongress (1966); die Förderung wird bekannt (1967).", "", True),
    Z("📚 1993", 1993, "Mausfeld wird Professor für Kognitionswissenschaft in Kiel.", "", True),
    Z("1997", 1997, "Kennan warnt in der New York Times (05.02.1997) vor der NATO-Osterweiterung.", "1:08"),
    Z("📚 23.10.2002", 2002, "Russian Democracy Act: US-Programme hätten mehr als 65.000 NGOs in Russland hervorgebracht.", "1:16", True),
    Z("📚 20.04.2011", 2011, "Juncker: „When it becomes serious, you have to lie.“", "0:32", True),
    Z("📚 01.10.2011", 2011, "bpb-Text „Was ist Propaganda?“ mit dem Merkmal: Seiten nicht darlegen, Meinung und Information vermischen.", "0:57", True),
    Z("📚 Dezember 2013", 2013, "Nuland: die USA hätten seit 1991 über 5 Mrd. Dollar in die Ukraine investiert.", "1:05", True),
    Z("📚 2014", 2014, "Gilens und Page: Einfluss von Wirtschaftseliten und Durchschnittsbürgern auf US-Politik.", "", True),
    Z("📚 28.06.2016", 2016, "James Traub in Foreign Policy: „It’s Time for the Elites to Rise Up Against the Ignorant Masses“.", "0:13", True),
    Z("📚 Juli 2016", 2016, "Gaucks Satz über die „Bevölkerungen“ als Problem wird in einer Kolumne zitiert.", "0:12", True),
    Z("📚 19.02.2017", 2017, "Erweiterte schriftliche Fassung des Vortrags erscheint.", "", True),
    Z("📚 22.07.2022", 2022, "Bundesbank: obere 10 % besitzen mehr als die Hälfte des Nettovermögens.", "", True),
    Z("📚 April 2025", 2025, "SIPRI: USA 37 % der weltweiten Militärausgaben 2024.", "1:10", True),
    Z("📚 13.03.2025", 2025, "Gallup International: Regiert der Volkswille? In Deutschland 39 % ja.", "0:10", True),
    Z("📚 03.12.2026", 2026, "Transkript abgerufen; Datum von Vortrag und Wiederveröffentlichung nicht gefunden.", "", True)]}
zeit["eintraege"].sort(key=lambda e: e["j"])
personen = tab(["👤 Person", "Wer", "Im Vortrag", "Fundstelle"],
    ["Rainer Mausfeld", "Psychologe, Kognitionsforscher, Universität Kiel", "Redner", "–"],
    ["Platon", "griechischer Philosoph", "Zweifel am guten Hirten", "[0:02]"],
    ["Étienne de La Boétie", "französischer Autor (16. Jh.)", "Freiheit und Trieb, sie zu verteidigen", "[0:04]"],
    ["Noam Chomsky", "Linguist, politischer Autor", "„instinct for freedom“, Nürnberg, Terrorstaat", "[0:05], [0:49], [1:11]"],
    ["Joachim Gauck", "Bundespräsident 2012–2017", "„die Bevölkerungen sind das Problem“", "[0:12]"],
    ["James Traub 📚", "Autor bei Foreign Policy", "Beitrag über die „Revolte der Eliten“ (Name im Vortrag nicht genannt)", "[0:13]"],
    ["Thukydides", "griechischer Geschichtsschreiber", "Melierdialog", "[0:15]"],
    ["Harold Lasswell", "US-Kommunikationsforscher", "Meinungsmanagement billiger als Gewalt; Hass lenken", "[0:19], [0:37]"],
    ["Richard Thaler, Cass Sunstein", "Verhaltensökonom und Jurist", "Buch „Nudge“", "[0:20]"],
    ["C. Wright Mills", "US-Soziologe", "psychologische Kriegsführung; organisierte Unverantwortlichkeit", "[0:21], [1:21]"],
    ["Aristoteles", "griechischer Philosoph", "geborene Herrscher und Diener", "[0:25]"],
    ["Friedrich II.", "König von Preußen", "Brief an Voltaire; Preisfrage", "[0:26], [0:29]"],
    ["Voltaire", "französischer Aufklärer", "Volk wie Tiere beschrieben", "[0:26]"],
    ["Rudolf Zacharias Becker", "Volksaufklärer", "Preisträger 1780", "[0:31]"],
    ["John Mearsheimer", "US-Politikwissenschaftler", "Buch über das Lügen (Titel nicht genannt ❓)", "[0:31]"],
    ["Jean-Claude Juncker", "früher Premier Luxemburgs, Präsident der EU-Kommission", "„muss man lügen“", "[0:32]"],
    ["Hannah Arendt", "Philosophin", "Totalitarismus; Kritik der Repräsentation", "[0:33], [1:20]"],
    ["Robert Michels", "Soziologe", "ehernes Gesetz der Oligarchie", "[0:34]"],
    ["Leo Strauss", "politischer Philosoph", "„Salz der Demokratie“", "[0:35]"],
    ["Martin Heidegger", "Philosoph", "Beispiel für kulturellen Antiamerikanismus", "[0:44]"],
    ["Friedman (Historiker)", "vermutlich Max Paul Friedman ❓", "Antiamerikanismus als Kampfbegriff", "[0:45]"],
    ["Robert H. Jackson", "US-Hauptankläger in Nürnberg", "Nürnberger Grundsätze auch für die USA", "[0:48]"],
    ["Barack Obama, Hillary Clinton", "US-Politiker", "Bekenntnis zum Exzeptionalismus", "[0:49], [1:06]"],
    ["Dick Cheney", "früher US-Vizepräsident", "Buch „Exceptional“", "[0:49]"],
    ["Bertrand Russell", "britischer Philosoph", "Bildungssysteme 1922", "[0:59]"],
    ["Robert Kagan", "US-Politikberater", "größere Macht als jede Nation", "[1:04]"],
    ["Victoria Nuland", "US-Diplomatin", "„5 Milliarden“ Ukraine", "[1:05]"],
    ["Charles Krauthammer", "US-Kommentator", "„wohlwollendes Imperium“", "[1:05]"],
    ["Tacitus", "römischer Geschichtsschreiber", "Rede über Rom", "[1:07]"],
    ["George F. Kennan", "US-Diplomat, Planungsstab", "PPS/23 1948; Warnung 1997", "[1:07]"],
    ["George Friedman", "US-Geostratege", "Kontrolle der Ozeane", "[1:11]"],
    ["Arundhati Roy", "indische Autorin", "NGO-isierung des Widerstands", "[1:14]"],
    ["Joseph Schumpeter", "Ökonom", "minimalistische Demokratie", "[1:19]"],
    ["Ingeborg Maus", "Demokratietheoretikerin", "„Refeudalisierung“", "[1:20]"],
    ["Gerd Arntz", "Holzschneider, politischer Künstler", "„Wahldrehscheibe“", "[1:23]"],
    ["Benito Mussolini", "italienischer Diktator", "Spott über Wahlen", "[1:23]"],
    ["Daniela Dahn, Ellen Meiksins Wood", "Autorinnen", "Literaturempfehlungen", "[1:27]"],
    ["Friedrich August von Hayek", "Ökonom", "„Hass auf 1789“ (laut Mausfeld)", "[1:31]"],
    ["Joseph Goebbels", "NS-Propagandaminister", "1789 „aus der Geschichte gestrichen“", "[1:33]"],
    ["Ludwig von Mises", "Ökonom", "Satz über den Faschismus 1927", "[1:33]"])
studien = tab(["📚 Studie oder Schrift", "Worum es geht", "Fundstelle", "Link"],
    ["Thukydides, Buch 5", "Melierdialog", "[0:15]", L("Perseids", THUK)],
    ["Preisfrage der Berliner Akademie 1780", "„Ist es nützlich, das Volk zu täuschen?“", "[0:29]", L("Naragon", NARAGON) + " · " + L("Uni Freiburg (CH)", UNIFR)],
    ["Strauss 1959", "„What Is Liberal Education?“", "[0:35]", L("Volltext", STRAUSS)],
    ["Konferenzprotokoll London, 23.07.1945", "Jackson zu Verbrechen der Siegermächte", "[0:48]", L("Avalon Project", JACKSON)],
    ["Chomsky um 1990", "„If the Nuremberg Laws were Applied…“", "[0:49]", L("chomsky.info", CHOMSKY)],
    ["bpb 2011", "„Was ist Propaganda?“", "[0:57]", L("bpb", BPB)],
    ["CIA, Studies in Intelligence", "Ursprünge des Kongresses für kulturelle Freiheit 1949–1950", "[1:02]", L("cia.gov", CIA)],
    ["PPS/23, 24.02.1948", "Planungspapier des US-Außenministeriums", "[1:08]", L("FRUS", PPS23)],
    ["Kennan 1997", "„A Fateful Error“, New York Times", "[1:08]", L("Congressional Record", KENNAN97)],
    ["SIPRI Fact Sheet 2025", "Militärausgaben 2024", "[1:10]", L("SIPRI", SIPRI)],
    ["Russian Democracy Act 2002", "Gesetz 107-246", "[1:16]", L("govinfo", RDA)],
    ["Mises 1927", "„Liberalismus“", "[1:33]", L("Mises Institute", MISES)],
    ["Traub 2016 📚", "Foreign Policy über Eliten und Massen", "[0:13]", L("über Corey Robin", TRAUB)],
    ["Gilens/Page 2014 📚", "Eliten, Interessengruppen, Durchschnittsbürger", "–", L("Cambridge", GILENS)],
    ["Gallup International 2025 📚", "Regiert der Volkswille?", "[0:10]", L("Pressemitteilung", GALLUP)],
    ["Bundesbank, Monatsbericht Juli 2022 📚", "Vermögensungleichheit", "–", L("Bundesbank", BBK)],
    ["Bundesregierung, Drucksache 19/4243 📚", "Kosten der Bankenrettung", "[0:11]", L("hib 678/2018", HIB)],
    ["Thaler/Sunstein „Nudge“, Nye „Soft Power“, Russell 1922, Cheney „Exceptional“, CSIS „The Kremlin Playbook“", "im Vortrag genannt", "[0:19]–[1:22]", "nicht geöffnet ❓"])
begriffe = tab(["📖 Begriff", "Bedeutung", "Fundstelle"],
    ["Herdenbesitzer", "Mausfelds Bild für die eigentlichen Machthaber hinter den „Hirten“", "[0:03]"],
    ["Wahldemokratie", "Staat mit freien Wahlen (Freedom-House-Begriff „electoral democracy“)", "[0:04]"],
    ["Realpolitik", "Politik nach Macht und Interessen statt nach Moral", "[0:17]"],
    ["Hard Power / Soft Power", "Macht durch Zwang bzw. durch Anziehung und Überzeugung", "[0:17]"],
    ["Nudge", "„Schubs“: kleine Lenkung von Entscheidungen", "[0:20]"],
    ["Rechtfertigungsideologie", "Erzählung, die Herrschaft als natürlich erscheinen lässt", "[0:28]"],
    ["Ehernes Gesetz der Oligarchie", "Michels: Organisationen neigen zur Herrschaft weniger", "[0:34]"],
    ["Mentalvergiftung", "Mausfelds Hilfsbegriff für Manipulation, die das Urteilsvermögen lahmlegt", "[0:36]"],
    ["Verklammerung", "Kritik mit geächteten Themen verbinden, um sie zu entwerten (Mausfelds Begriff)", "[0:41]"],
    ["Exzeptionalismus", "Vorstellung, die USA seien einzigartig und an andere Maßstäbe nicht gebunden", "[0:45]"],
    ["Moralische Äquivalenz", "gleicher moralischer Maßstab für alle Staaten", "[0:47]"],
    ["Trickle-down", "Annahme, Wohlstand der Reichen sickere nach unten durch", "[0:54]"],
    ["Aktual- und Tiefenindoktrination", "tagesaktuelle bzw. langfristige Prägung von Weltbildern (Mausfelds Begriffe)", "[0:55]"],
    ["Pax Romana / Pax Americana", "„Friede“ unter der Vorherrschaft Roms bzw. der USA", "[1:04]"],
    ["Repräsentative Demokratie", "Volk wählt Vertreter, die entscheiden", "[1:18]"],
    ["Partizipatorische, deliberative Demokratie", "Modelle mit mehr Beteiligung und öffentlicher Beratung", "[1:25]"],
    ["Demos / Ethnos", "Staatsvolk bzw. Abstammungsgemeinschaft", "[1:25]"],
    ["Gleichwertigkeit", "gleiche Würde aller Menschen (normativ), nicht Gleichheit", "[1:34]"])
_ST = {"g": "deckt sich", "t": "teils", "u": "Unterschied", "o": "offen ❓", "": "nicht geprüft"}
zahlen = tab(["📊 Zahl im Vortrag", "Angabe", "Stand im Abgleich", "Fundstelle"],
    *[[n, w, _ST[s], "[%s]" % f] for n, w, s, f in [
    ("Staaten / Demokratien laut Freedom House", "195 / 125", "o", "0:04"),
    ("La Boéties Streitschrift", "1549, „als 19-Jährige[r]“", "", "0:04"),
    ("Westeuropa: Volkswille nicht erfüllt", "56 %", "t", "0:10"),
    ("würden Regierungsparteien wieder wählen", "68 %", "", "0:10"),
    ("Bankenrettung", "50 Mrd.", "t", "0:11"),
    ("Klassenkampf von oben", "mindestens vier Jahrzehnte", "", "0:13"),
    ("Neutralität von Melos", "700 Jahre", "t", "0:16"),
    ("Zitat über die Sozialwissenschaften", "1949", "", "0:23"),
    ("Volksbegriff verschiebt sich", "„1850“", "", "0:26"),
    ("Preisfrage der Akademie", "1780", "t", "0:29"),
    ("eingereichte Arbeiten", "42", "t", "0:30"),
    ("Antworten nein / ja", "zwei Drittel / ein Drittel (66 : 33)", "t", "0:30"),
    ("Leitmedien als Propaganda", "90 %", "t", "0:58"),
    ("Medienbild widerlegt seit", "mehr als 100 Jahren", "", "0:56"),
    ("Russells Zitat", "1922", "", "1:00"),
    ("Nuland, Ukraine", "5 Mrd.", "t", "1:05"),
    ("US-Anteil am Reichtum der Welt (Kennan)", "50 %", "g", "1:08"),
    ("US-Anteil an der Weltbevölkerung (Kennan)", "6,3 %", "g", "1:08"),
    ("Kennans Warnung vor NATO-Erweiterung", "1997", "g", "1:08"),
    ("CIA-Unterstützung von Aufständischen", "sechs Jahrzehnte", "", "1:10"),
    ("Zitat zur Einkreisung", "1957", "", "1:12"),
    ("NGOs in Russland", "65.000", "g", "1:16"),
    ("hypothetische russische NGOs in den USA", "10.000 oder 500", "", "1:17"),
    ("Demokratie als Pöbelherrschaft bis", "Mitte des 19. Jh.", "", "1:18"),
    ("Wahlen", "alle vier Jahre", "", "1:21"),
    ("Arntz’ Wahldrehscheibe", "1920er Jahre", "", "1:23"),
    ("Alternativen diskutiert seit", "100 Jahren", "", "1:25"),
    ("Symboljahr der Aufklärung", "1789", "", "1:31"),
    ("Kampf für eine menschlichere Gesellschaft", "mehr als 2.000 Jahre", "", "1:35"),
    ("Elitendemokratie", "mehr als 50 Jahre", "", "1:37"),
    ("die oberen …", "1 %", "t", "0:54")]])
r3 = R(K + "zeit", G + ": Zeitachse",
       txt("Oben die Ereignisse in zeitlicher Folge; Einträge mit 📚 sind Ergänzungen, die im Vortrag nicht oder ohne Datum vorkommen. Darunter vier Verzeichnisse zum Aufklappen."),
       zeit,
       klapp("👤 Personen", "%d Einträge" % len(personen["zeilen"]), personen),
       klapp("📚 Studien und Schriften", "mit Fundstelle und Link", studien),
       klapp("📖 Begriffe", "von Herdenbesitzer bis Gleichwertigkeit", begriffe),
       klapp("📊 Zahlen-Verzeichnis", "jede genannte Zahl mit dem Stand des Abgleichs", zahlen))

# ---------- Reiter 4: Abgleich ----------
diagr4 = {"typ": "diagramme", "titel": "📊 Diagramme zum Abgleich", "text": "Dunkelgrau: im Vortrag genannt. Farbig: Dokumente, Studien und amtliche Daten.",
    "tafeln": [{"n": "Kennan 1948", "b": kennan}, {"n": "Militärausgaben", "b": ruestung}, {"n": "Volkswille", "b": volkswille},
               {"n": "Preisfrage 1780", "b": preis}, {"n": "Bankenrettung", "b": banken}, {"n": "Vermögen", "b": vermoegen}]}
PS = dict(pruefstand=True)
ps_text = dict(txt("**Gleicher Maßstab für beide Seiten.** Oben steht, was Dokumente und Daten zu den Aussagen sagen. Hier steht, was auf Seiten von Staaten und Institutionen belegt ist – aus deren eigenen Unterlagen. Nur Punkte mit Quelle; die Bewertung bleibt bei dir."), **PS)
ps_staat = dict(tab(["🏛️ Staat und Institutionen im Prüfstand", "Was belegt ist 📚", "Quelle"],
    ["CIA und Kongress für kulturelle Freiheit", "Laut CIA-eigener Darstellung plante und bezahlte ihr verdeckter Arm (OPC) die Berliner Konferenz vom Juni 1950 und förderte den Kongress danach weiter; 1966 trennte sich die CIA, 1967 wurde die Förderung öffentlich bekannt.", L("CIA, Studies in Intelligence", CIA)],
    ["Kosten der Bankenrettung", "Die Bundesregierung bezifferte 2018 die Kosten der Rettung privater Banken auf rund 30 Mrd. € (FMSA 21 Mrd., IKB 9,3 Mrd.) und erklärte, ein Endergebnis gebe es erst nach Ende aller Maßnahmen.", L("hib 678/2018", HIB)],
    ["US-Förderung von NGOs in Russland", "Der US-Kongress stellte im Russian Democracy Act (2002) selbst fest, US-Programme hätten seit 1992 zur Gründung von mehr als 65.000 NGOs geführt, und sah für 2003 weitere 50 Mio. $ vor.", L("Gesetz 107-246", RDA)],
    ["Interne Planung 1948", "Das Planungspapier PPS/23 nennt das Ziel, die Wohlstandsunterschiede zu erhalten, und den Verzicht auf „Sentimentalität“; es ist heute in der amtlichen Aktenedition FRUS veröffentlicht.", L("FRUS 1948", PPS23)],
    ["US-Mittel für die Ukraine", "Nach Angaben des US-Außenministeriums flossen seit 1992 rund 5,1 Mrd. $ in Programme für Demokratie, Sicherheit, Wirtschaft und humanitäre Hilfe; ein Faktencheck fand keinen Beleg, dass damit Proteste bezahlt wurden.", L("PolitiFact", NULAND)]), **PS)
ps_daten = dict(tab(["📉 Daten, die nicht erhoben wurden", "Was dazu belegt ist 📚", "Quelle"],
    ["Endgültige Kosten der Bankenrettung", "Die Bundesregierung erklärte 2018, das Endergebnis lasse sich erst nach Abschluss aller Stabilisierungsmaßnahmen bestimmen; Maßnahmen für Commerzbank, Hypo Real Estate und frühere WestLB liefen noch.", L("hib 678/2018", HIB)]), **PS)
ps_fragen = dict(abs_("Fragen", [
    "Wie hoch sind die Kosten der Bankenrettung nach Abschluss aller Maßnahmen – einschließlich der Landesbanken?",
    "Gibt es für Deutschland eine Untersuchung wie die von Gilens und Page, die misst, wessen Wünsche sich in Gesetzen wiederfinden?",
    "Wie wurde die Wirkung der US-Programme, die laut Gesetz mehr als 65.000 NGOs in Russland hervorbrachten, ausgewertet?"]), **PS)
ps_stand = dict(abs_("⚖️ Stand der Belege", [
    "Belegt ist, worauf sich mehrere Aussagen Mausfelds stützen: Kennans Planungspapier von 1948 mit den Zahlen 50 % und 6,3 %, Kennans Warnung 1997, die CIA-Finanzierung des Kongresses für kulturelle Freiheit, die 65.000 NGOs im Russian Democracy Act, Jacksons Satz von 1945, Juncker 2011, Traubs Beitrag in Foreign Policy und Mises’ Satz von 1927.",
    "Ebenso belegt ist, wo die Unterlagen anders aussehen: Strauss gibt die Ansicht über Wahlapathie als fremde Lehrmeinung wieder; die USA tragen 37 % der weltweiten Militärausgaben, nicht so viel wie die übrige Welt; die Bankenrettung kostete bis 2017 rund 30, nicht 50 Milliarden (ohne Endergebnis); Melos war laut Thukydides 700 Jahre bewohnt, von Neutralität ist an der Stelle nicht die Rede.",
    "Offen bleiben die Freedom-House-Zahlen, die genaue Gallup-Umfrage, Lasswells Wortlaut, der Gründerväter-Satz, Hayeks „Hass auf 1789“, Goebbels’ Satz, die Tacitus-Stelle sowie Datum und Ort des Vortrags.",
    "Ein Urteil, wer Recht hat, steht hier nicht. Die Bewertung bleibt bei dir."]), **PS)
offen = abs_("❓ Offen geblieben", [
    "Datum und Ort des Vortrags sowie Datum der Wiederveröffentlichung bei ApolutEcho (schriftliche Fassung: 19.02.2017).",
    "Gallup-Umfrage mit 56 % „nein“ für Westeuropa und Umfrage mit 68 % – nicht gefunden.",
    "Gaucks Satz: nur sinngemäß aus einer Kolumne, keine Primärquelle.",
    "Lasswells Sätze (billiger als Gewalt; Hass lenken): Volltexte ließen sich nicht öffnen.",
    "Zitat von 1949, Mills-Zitate, Michels-Zitat (passive Wählerschaft), Russell 1922, Friedman-Buch, Cheney-Buch: nicht geprüft.",
    "Kissinger-Berater, Chefredakteur der „Welt“, Verfassungsrichter („kompetitive Oligarchie“) und dritter Literaturtipp: Namen nicht genannt oder nicht verständlich.",
    "Tacitus-Stelle: Seite war gesperrt. Kagan-, Krauthammer-, Clinton-, Friedman- (Stratfor) und Mussolini-Zitate: nicht geprüft.",
    "CFR-Logo „Ubique“ und Nero-Münze; Zitat von 1957 („Arn Schmitz“ in den Untertiteln): nicht geprüft.",
    "Hayeks „Hass auf 1789“ und Goebbels’ Satz über 1789: nicht geprüft.",
    "„Die im Dunkeln sieht man nicht“ – im Untertitel Kepler zugeschrieben; der Satz stammt aus Brechts „Dreigroschenoper“ ❓.",
    "Eine Zeitreihe für ein Kurs-Diagramm aus amtlicher Quelle mit mindestens sechs Stützpunkten wurde nicht geöffnet; deshalb gibt es hier kein Kurs-Diagramm."])
def _links(*objs):
    aus, seh = [], set()
    def lauf(o):
        if isinstance(o, str):
            for t, u in re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", o):
                if u not in seh and u != URL: seh.add(u); aus.append([t, u])
        elif isinstance(o, dict): [lauf(v) for v in o.values()]
        elif isinstance(o, (list, tuple)): [lauf(v) for v in o]
    lauf(objs); return aus
quellen4 = {"typ": "quellen", "eintraege": [[VT, URL]] + _links(P, diagr4, ps_staat, ps_daten, studien, steck)}
r4 = R(K + "abgleich", G + ": Abgleich",
       txt("Zuerst die Diagramme, dann alle %d Punkte nach Themen, dann der Prüfstand für Staat und Institutionen. Oben steht jeweils die Aussage aus dem Vortrag, darunter Dokumente, Daten und Quelle. **Keine Empfehlung.**" % len(P)),
       diagr4,
       {"typ": "bilanz", "k": K, "titel": "⚖️ Alle Punkte", "text": BT_TEXT, "punkte": P, "filter": True, "zu": True, "gruppen": True},
       ps_text,
       dict(klapp("🏛️ Staat und Institutionen im Prüfstand", "%d belegte Punkte mit Quelle" % len(ps_staat["zeilen"]), ps_staat), **PS),
       dict(klapp("📉 Daten, die nicht erhoben wurden", "1 Lücke: Endergebnis der Bankenrettung", ps_daten), **PS),
       dict(klapp("❓ Offene Fragen an die Institutionen", "3 Fragen, aus den Punkten abgeleitet", ps_fragen), **PS),
       ps_stand,
       klapp("❓ Offen geblieben", "was nicht belegt oder nicht geprüft werden konnte", offen),
       klapp("🔗 Quellen", "alle Links dieses Abgleichs", quellen4))

# ---------- Einbau bei A-14 (mausfeld) vor „web“ (wiederholbar) ----------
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
