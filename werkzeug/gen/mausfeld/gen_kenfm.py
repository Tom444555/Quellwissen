"""Mausfeld-Video „KenFM im Gespräch mit Prof. Rainer Mausfeld: Warum schweigen die Lämmer“ (Kanal KenFM Classics, Kürzel kenfm).
Stand 03.12.2026: neuer Folgen-Aufbau (Überblick mit Themenfeldern, Diagramm-Reitern, Abgleich-Bilanz; Diagramme in den Abschnitten).
Aufruf aus dem Repo-Hauptordner:  python3 werkzeug/gen/mausfeld/gen_kenfm.py  → schreibt die vier Reiter bei A-14 (mausfeld) vor „web“.
Andere Quelle zum Testen:  QW_Q=<pfad>/test.html python3 …/gen_kenfm.py
Vorher: rahmen_mausfeld.py (legt A-14 an) und die Skizzen aus z_kenfm.js einsetzen; danach rahmen_mausfeld.py noch einmal („Seine Sicht“)."""
import json, os, re, sys
sys.path.insert(0, 'werkzeug')
from bausteine import *

K = "kenfm"; G = "KenFM"; AUTOR = "mausfeld"
Q = os.environ.get('QW_Q', 'quelle/gruenwissen.html')
URL = "https://www.youtube.com/watch?v=4CdXVF2WLgk"
VT = "Video: KenFM im Gespräch mit Prof. Rainer Mausfeld: Warum schweigen die Lämmer – Kanal KenFM Classics"
L = lambda t, u: "[%s](%s)" % (t, u)
ABG = "{{a:mausfeld-" + K + "abgleich|Abgleich}}"
JEBSEN = "{{a:ungeskriptet-jebsen|Ken Jebsen bei {ungeskriptet}}}"

KIEL = "https://www.gshdl.uni-kiel.de/the-graduate-school/people/?pid=79"
LEO = "https://www.leopoldina.org/en/members/member-list/detail/rainer-mausfeld"
WEST23 = "https://westendverlag.de/media/6e/5e/b3/1702551303/Westend-Vorschau-Herbst-2023-Web_(1).pdf"
PERL = "https://perlentaucher.de/buch/rainer-mausfeld/warum-schweigen-die-laemmer.html"
TUM = "https://jobsis.cs.tum.edu/personen/meixner/InterviewKenJebsenMitRainerMausfeld.pdf"
BT4682 = "https://dserver.bundestag.de/btd/19/046/1904682.pdf"
BT5018 = "https://dserver.bundestag.de/btd/19/050/1905018.pdf"
BREG15 = "https://www.bundesregierung.de/breg-en/service/archive/archive/solidarity-is-not-a-one-way-street-398538"
CFR = "https://www.cfr.org/blog/how-many-bombs-did-united-states-drop-2016"
COW = "https://costsofwar.watson.brown.edu/costs/economic"
SIPRI = "https://www.sipri.org/sites/default/files/Trends-world-military-expenditure-2016.pdf"
NATO = "https://www.nato.int/nato_static_fl2014/assets/pdf/pdf_2018_03/20180315_180315-pr2018-16-en.pdf"
BOELL = "https://www.boell.de/de/2018/11/07/leipziger-autoritarismus-studie-2018-methode-ergebnisse-langzeitverlauf"
MAINZ = "https://presse.uni-mainz.de/files/2023/01/02_publizistik_medienvertrauen_2019.pdf"
BWL = "https://bundeswahlleiterin.de/dam/jcr/397735e3-0585-46f6-a0b5-2c60c5b83de6/btw_ab49_gesamt.pdf"
HIB = "https://www.bundestag.de/webarchiv/presse/hib/2018_09/569536-569536"
CRS = "https://www.congress.gov/crs_external_products/R/PDF/R43892/R43892.5.pdf"
GOTO = "https://www.unav.edu/documents/2832169/16772203/global-think-tank.pdf"
ABC = "https://abcnews.com/Business/Politics/story?id=7947528"
VOA = "https://voanews.com/a/3625571.html"
MERIP = "https://merip.org/1992/07/the-news-industry/"
STAN = "https://fsi.stanford.edu/node/19582"
FRUS = "https://history.state.gov/historicaldocuments/frus1969-76v06/d144"
JASP = "https://www.bpb.de/shop/zeitschriften/apuz/archiv/528017/wer-treibt-die-bundesrepublik-wohin-das-treibenlassen-unbehagen-ueber-die-pluralistische-gesellschaft/"
EUI = "https://cadmus.eui.eu/handle/1814/8513"
MILLS = "https://link.springer.com/article/10.1007/s11186-023-09527-2"
VITALI = "https://doi.org/10.1371/journal.pone.0025995"
JAY = "https://archive.org/details/lifeofjohnjaywit01jaywuoft"
FRUS_CPI = "https://history.state.gov/historicaldocuments/frus1917-72PubDip/d1"
DALY = "https://www.smithsonianmag.com/history/how-us-government-sold-americans-world-war-i-180963082/"
TBIJ = "https://thebureauinvestigates.com/stories/2017-01-17/obamas-covert-drone-war-in-numbers-ten-times-more-strikes-than-bush"
D1 = "https://www.defenseone.com/business/2016/11/obamas-final-arms-export-tally-more-doubles-bushs/133014/"
BMAS17 = "https://www.bmas.de/DE/Service/Publikationen/Broschueren/a230-17-sozialbudget-2017.html"
BPB_ST = "https://www.bpb.de/apuz/155774/auszug-steuerhinterziehung-und-steuermoral"
HIB26 = "https://www.bundestag.de/presse/hib/kurzmeldungen-1193398"

# ---------- Abgleich-Punkte (g deckt sich · t teils · u Unterschied · o offen) ----------
P = [
 dict(th="lamm", f="0:01", st="g", a="Schon zur Zeit des Vietnamkriegs berief sich Nixon auf die „schweigende Mehrheit“.",
      s="Stimmt. Am 3. November 1969 hielt Präsident Nixon eine Fernsehansprache zu Vietnam; sie wurde als „Silent-Majority-Rede“ bekannt, weil er um die Unterstützung der „great silent majority“ warb.",
      q=L("US-Außenministerium, FRUS 1969–1976, Band VI, Nr. 144", FRUS)),
 dict(th="macht", f="0:15", st="t", top=1, a="[Gastgeber] In Deutschland haben 45 Personen so viel Reichtum wie die untere Hälfte der Bevölkerung.",
      s="Die Zahl war 2018 im Umlauf: Eine Kleine Anfrage im Bundestag nennt sie mit Verweis auf einen SPIEGEL-Bericht vom Januar 2018. Die Bundesregierung antwortete, zu Millionären und Milliardären lägen ihr „keine Informationen auf Basis wissenschaftlich gesicherter Daten“ vor; die Ränder der Verteilung würden in Befragungen nur unzureichend erfasst. Bestätigt oder widerlegt ist die Zahl damit amtlich nicht.",
      q=L("Bundestag, Drucksache 19/4682", BT4682) + " · " + L("Antwort der Bundesregierung, Drucksache 19/5018", BT5018)),
 dict(th="macht", f="0:18", st="g", a="Empirische Analysen geteilter Vorstandsämter zeigen, dass dieselben Personen in vielen Netzwerken und Denkfabriken sitzen.",
      s="Mills und Domhoff (Theory and Society, 2023) werteten Leitungsgremien in den USA aus: 2010–2011 saßen alle 18 Direktoren des Business Roundtable in mindestens einem Vorstand der 250 größten Unternehmen, 16 der 49 Direktoren der Denkfabrik Brookings Institution in Gremien von 28 Unternehmen. Eine Netzwerkstudie der ETH Zürich (Vitali u. a., PLoS ONE 2011) fand bei den Eigentumsverflechtungen weltweiter Konzerne einen kleinen, eng verbundenen Kern von Finanzinstituten, bei dem ein großer Teil der Kontrolle liegt. Beide Studien betreffen die USA bzw. Konzerne weltweit, nicht eigens Deutschland.",
      q=L("Mills, Domhoff: Theory and Society, 2023", MILLS) + " · " + L("Vitali, Glattfelder, Battiston: PLoS ONE, 2011", VITALI)),
 dict(th="demo", f="0:20", st="t", top=1, a="[Gastgeber] Schäuble sagte laut Guardian, demokratische Wahlen dürften Wirtschaftsprogramme nicht ändern.",
      s="Die Bundesregierung gab im Januar 2015 nach der Wahl in Griechenland Schäubles Satz wieder, die Wahl ändere nichts an den „Regeln und Bedingungen“ der Hilfen; zugleich sagte er weitere Hilfe zu, wie für frühere Regierungen. Der wörtliche Satz in der Form des Gesprächs und der Guardian-Bericht wurden hier nicht geöffnet ❓.",
      q=L("Bundesregierung, 29.01.2015", BREG15)),
 dict(th="demo", f="0:20", st="o", a="[Gastgeber] Merkel habe in einer Rede zu 60 Jahren CDU gesagt, das Anrecht auf Demokratie sei kein Lebensrecht.",
      s="❓ Eine solche Rede und der Wortlaut wurden nicht gefunden. Die Aussage bleibt offen.",
      q="–"),
 dict(th="demo", f="0:21", st="t", a="Auch die US-Verfassung beruht auf dem Grundsatz, dass die, denen das Land gehört, es auch regieren sollen.",
      s="In der Biografie seines Sohnes William Jay (1833) heißt es, es sei „eine Lieblingsmaxime“ von John Jay gewesen, „that those who own the country ought to govern it“. Die Stelle steht im Zusammenhang mit der Verfassung des Staates New York von 1777, die das Wahlrecht teils auf Grundbesitzer beschränkte – nicht mit der US-Verfassung. Dass die US-Verfassung darauf beruht, ist seine Deutung [seine Sicht].",
      q=L("William Jay: The Life of John Jay, Band 1, 1833", JAY)),
 dict(th="demo", f="0:31", st="t", a="Die etablierten Parteien lassen sich als „Kartellparteien“ beschreiben.",
      s="Der Begriff stammt aus der Parteienforschung: Richard S. Katz und Peter Mair beschrieben 1995 die „Kartellpartei“ als Partei, die sich eng an den Staat bindet. Ob er auf die deutschen Parteien passt, ist eine Frage der Deutung.",
      q=L("Katz/Mair, Cartel Party (Nachdruck, EUI-Archiv)", EUI)),
 dict(th="demo", f="0:33", st="t", a="Karl Jaspers schrieb 1967 „Wohin treibt die Bundesrepublik?“, eine Abrechnung mit der Parteienherrschaft.",
      s="Das Buch erschien 1966, nicht 1967. Inhaltlich trifft es zu: Jaspers sah die Parteien als selbstständige Mächte und den Staat von einer „Parteienoligarchie“ beherrscht; er forderte unter anderem Volksbegehren. Widerspruch kam etwa 1968 in „Aus Politik und Zeitgeschichte“.",
      q=L("bpb, APuZ 31/1968: Newman zu Jaspers", JASP)),
 dict(th="medien", f="0:40", st="t", top=1, a="[Gastgeber] 40 % der Menschen in Deutschland vertrauen den Medien immer noch.",
      s="Die Mainzer Langzeitstudie Medienvertrauen fand 2018: 44 % vertrauen den Medien bei wichtigen Dingen eher oder voll und ganz, 22 % eher nicht oder gar nicht, der Rest teils. 2015 waren es 28 %. Den Satz, die Medien belögen die Bevölkerung systematisch, bejahten 2018 20 %.",
      q=L("Universität Mainz, Medienvertrauen 2019 (Zeitreihe)", MAINZ)),
 dict(th="medien", f="0:44", st="t", a="Vor dem Kriegseintritt der USA in den Ersten Weltkrieg wollte die Bevölkerung keinen Krieg; Meinungsmanagement habe das in kurzer Zeit geändert.",
      s="Das Committee on Public Information entstand am 13.04.1917 per Erlass Präsident Wilsons, eine Woche nach der Kriegserklärung, zunächst als Stelle für Öffentlichkeitsarbeit und Zensur im Inland (Historiker-Büro des US-Außenministeriums). Nach dem Journalistik-Professor Christopher Daly (2017) sollte es Millionen Amerikaner gewinnen, die kurz zuvor noch die Neutralität unterstützt hatten; es setzte u. a. 75.000 Redner („Four-Minute Men“) und rund 6.000 Pressemitteilungen ein. Wie stark sich die Stimmung dadurch änderte, steht in den geöffneten Quellen nicht ❓.",
      q=L("US-Außenministerium, FRUS, Redaktionelle Notiz", FRUS_CPI) + " · " + L("Daly, Smithsonian Magazine, 2017", DALY)),
 dict(th="medien", f="0:50", st="t", top=1, a="Obama ließ noch im letzten Amtsjahr über 25.000 Bomben auf sieben arabische Länder werfen.",
      s="Der Council on Foreign Relations schätzte für 2016 mindestens 26.172 US-Bomben in sieben Ländern, davon rund 24.300 auf Irak und Syrien; die Autoren nennen die Zahl selbst „zweifellos zu niedrig“. Arabisch sind nicht alle sieben: Genannt werden unter anderem Pakistan und Afghanistan.",
      q=L("CFR, Zenko/Wilson, 05.01.2017", CFR)),
 dict(th="medien", f="0:50", st="t", a="Obama führte die meisten Abschiebungen aller US-Präsidenten durch.",
      s="Der Forschungsdienst des US-Kongresses nennt für das Haushaltsjahr 2013 mit 438.421 „Removals“ (förmliche Abschiebungen) einen Höchststand; die Jahre 2009–2013 lagen alle über 380.000. Summen je Amtszeit enthält der Bericht nicht, und formlose Rückführungen („Returns“) werden getrennt gezählt ❓.",
      q=L("CRS, Alien Removals and Returns (2015)", CRS)),
 dict(th="medien", f="0:51", st="t", a="Obama hatte die meisten Drohnenangriffe und die größten Waffenexporte aller US-Präsidenten.",
      s="Laut Bureau of Investigative Journalism (17.01.2017) gab es unter Obama 563 meist mit Drohnen geflogene Angriffe in Pakistan, Somalia und Jemen, unter Bush 57 – zehnmal so viele. Nach Pentagon-Zahlen genehmigte die Obama-Regierung in acht Jahren Rüstungsverkäufe ins Ausland für mehr als 278 Mrd. Dollar; für die Bush-Regierung (2001–2008) nennt Defense One 128,6 Mrd. (08.11.2016). Genehmigungen sind nicht in jedem Fall abgeschlossene Verkäufe. Ein Vergleich mit allen Präsidenten, auch mit späteren, wurde nicht geprüft ❓.",
      q=L("Bureau of Investigative Journalism, 17.01.2017", TBIJ) + " · " + L("Defense One, 08.11.2016", D1)),
 dict(th="medien", f="0:51", st="g", a="Obamas Kampagne „Change“ und „Hope“ erhielt von der Werbewirtschaft einen ersten Preis.",
      s="Stimmt. Beim Werbefestival Cannes Lions erhielt „Obama for America“ im Juni 2009 zwei Grand Prix, in den Sparten Titanium und Integrated – einstimmig.",
      q=L("ABC News, 27.06.2009", ABC)),
 dict(th="intell", f="0:52", st="t", a="[Gastgeber] Obama ist der einzige Präsident, der in seiner gesamten Amtszeit Krieg führte; Trump habe bis heute keine neuen Kriege angefacht.",
      s="Voice of America meldete im Dezember 2016: Obama werde als erster US-Präsident zwei volle Amtszeiten in Kriegszeiten absolvieren. Die Aussage zu Trump bis 2018 wurde hier nicht geprüft ❓.",
      q=L("Voice of America, 06.12.2016", VOA)),
 dict(th="intell", f="0:55", st="u", top=1, a="Es gibt heute 6.000 bis 7.000 Think Tanks, die meisten in den 80er-Jahren entstanden, oft mit „Democracy“ im Namen.",
      s="Der Go-To-Think-Tank-Bericht der Universität Pennsylvania zählte Ende 2018 weltweit 8.162 Think Tanks, davon 1.872 in den USA; deren Zahl habe sich dort seit 1980 mehr als verdoppelt, die Neugründungen gingen zuletzt zurück. Wie viele „Democracy“ im Namen tragen, wurde nicht geprüft ❓.",
      q=L("Go To Think Tank Index 2018", GOTO)),
 dict(th="intell", f="0:57", st="t", top=1, a="[Gastgeber] Die Werbeagentur Hill & Knowlton beschaffte ein Mädchen, das von Kindern auf dem Boden eines irakischen Krankenhauses erzählte.",
      s="Der Vorgang ist belegt, mit einer Abweichung: Im Oktober 1990 berichtete eine junge Frau vor einem Ausschuss des Kongresses, irakische Soldaten hätten in einem **kuwaitischen** Krankenhaus Babys aus Brutkästen genommen. Hill & Knowlton hatte den Auftritt weitgehend organisiert; die Zeugin war die Tochter des kuwaitischen Botschafters, die Geschichte wurde später als erfunden beschrieben.",
      q=L("MERIP, 03.07.1992", MERIP)),
 dict(th="angst", f="1:11", st="u", a="Für die Bankenrettung wurden 250 Milliarden ausgegeben.",
      s="Die Bundesregierung bezifferte 2018 die Kosten der Rettung privater Banken für den Bund auf rund 30 Milliarden Euro (Stand Ende 2017); endgültig lässt sich das erst nach Abschluss aller Maßnahmen sagen. Landesbanken sind darin nicht enthalten. Ob 250 Milliarden einen Garantie- oder Kreditrahmen meinen, bleibt offen ❓.",
      q=L("Bundestag, hib vom 19.09.2018 (Drucksache 19/4243)", HIB)),
 dict(th="angst", f="1:12", st="g", top=1, a="Der NATO-Etat lag 2016 bei rund 850 Milliarden, der Russlands bei 66 Milliarden – das 13-Fache.",
      s="Die Größenordnung stimmt: Die NATO nennt für 2016 Verteidigungsausgaben aller Mitglieder von 911,7 Milliarden US-Dollar, SIPRI für Russland 69,2 Milliarden – rund das 13-Fache. Gemeint sind die Ausgaben der Mitgliedsstaaten, nicht ein eigener NATO-Haushalt.",
      q=L("NATO, 15.03.2018", NATO) + " · " + L("SIPRI Fact Sheet, April 2017", SIPRI)),
 dict(th="angst", f="1:12", st="g", a="Die USA gaben seit 2001 für den Kampf gegen den Terror 5 bis 7 Billionen aus.",
      s="Das Projekt „Costs of War“ der Brown University schätzte die Kosten der Kriege nach dem 11. September im November 2018 auf 5,9 Billionen US-Dollar (bis Haushaltsjahr 2019), 2019 auf 6,4 Billionen, einschließlich künftiger Versorgung von Veteranen.",
      q=L("Brown University, Costs of War", COW)),
 dict(th="angst", f="1:14", st="t", a="In Deutschland wird jedes Jahr so viel Steuer hinterzogen, dass man das ganze Sozialnetz damit finanzieren könnte.",
      s="Das BMAS beziffert das Sozialbudget 2017 auf rund 965,5 Mrd. Euro (29,6 % der Wirtschaftsleistung). Die Ausfälle durch Steuerhinterziehung liegen laut bpb (2013) „mindestens im zweistelligen Milliardenbereich“; amtlich gibt es nur Schätzungen. Die Grünen nennen in einem Bundestagsantrag (Juli 2026) rund 100 Mrd. Euro, darunter geschätzt 31,3 Mrd. Euro jährlich bei der Umsatzsteuer – etwa ein Zehntel des Sozialbudgets. Welche Leistungen er mit „Sozialnetz“ meint, sagt er nicht ❓.",
      q=L("BMAS, Sozialbudget 2017", BMAS17) + " · " + L("bpb, 2013", BPB_ST) + " · " + L("Bundestag, hib 545/2026", HIB26)),
 dict(th="angst", f="1:15", st="g", top=1, a="Das rechtsextreme Potenzial in Deutschland liegt seit Jahren konstant bei etwa 5 bis 7 %.",
      s="Die Leipziger Autoritarismus-Studie fand ein geschlossen rechtsextremes Weltbild 2014 bei 5,7 %, 2016 bei 5,4 %, 2018 bei 6,0 % der Befragten (Ost 8,5 %, West 5,4 %). Zu Beginn der Reihe, 2002, lag der Wert bei 9,7 %. Geschlossen ausländerfeindlich waren 2018 24,1 %.",
      q=L("Leipziger Autoritarismus-Studie 2018 (Böll-Stiftung)", BOELL)),
 dict(th="weg", f="1:21", st="g", top=1, a="Walter Scheidel nennt vier Kräfte, die große Ungleichheit verringert haben – Massenkriege, Revolutionen, Staatszusammenbrüche, Seuchen – und ist pessimistisch.",
      s="Stimmt. Scheidel (Stanford) nennt in „The Great Leveler“ (Princeton University Press) Massenmobilisierung im Krieg, umstürzende Revolution, Staatszerfall und Seuchen. Eine Umkehr der wachsenden Konzentration sei „vielleicht nahezu unmöglich“; er betont, er befürworte keinen Krieg.",
      q=L("Stanford, 24.01.2017", STAN)),
 dict(th="weg", f="1:30", st="t", a="Etwa 50 bis 60 % der Stimmen gehen an die „Kartellparteien“.",
      s="Bei der Bundestagswahl 2017 erhielten CDU/CSU 32,9 % und SPD 20,5 % der Zweitstimmen, zusammen 53,4 %; 2025 waren es 44,9 %. Welche Parteien Mausfeld zu den „Kartellparteien“ zählt, sagt er nicht; mit FDP und Grünen läge der Anteil höher.",
      q=L("Bundeswahlleiterin, Ergebnisse früherer Bundestagswahlen", BWL)),
]
_RF = ["lamm", "macht", "demo", "medien", "intell", "angst", "weg", "r"]
P.sort(key=lambda p: (_RF.index(p["th"]), int(p["f"].split(":")[0]) * 60 + int(p["f"].split(":")[1])))
zaehl = lambda th: {k: sum(1 for p in P if p["th"] == th and p["st"] == k) for k in "gtuo"}

# ---------- Diagramme ----------
militaer = {"typ": "groessen", "titel": "🪖 Militärausgaben 2016", "einheit": "Mrd. US-$",
    "zeilen": [
     {"n": "„NATO-Etat“ laut Gespräch", "w": 850, "wt": "850 Mrd.", "art": "a", "u": "[1:12]"},
     {"n": "NATO-Staaten zusammen", "w": 911.7, "wt": "911,7 Mrd.", "art": "b", "u": "davon USA 656,1 Mrd."},
     {"n": "Russland laut Gespräch", "w": 66, "wt": "66 Mrd.", "art": "a"},
     {"n": "Russland (SIPRI)", "w": 69.2, "wt": "69,2 Mrd.", "art": "b"}],
    "quelle": L("NATO, 15.03.2018", NATO) + " · " + L("SIPRI, April 2017", SIPRI),
    "hinweis": "Laufende Preise und Wechselkurse. Die NATO-Zahl ist die Summe der Ausgaben aller Mitgliedsstaaten."}
terror = {"typ": "groessen", "titel": "💵 Kosten Antiterrorkrieg", "einheit": "Billionen US-$",
    "zeilen": [
     {"n": "laut Gespräch (seit 2001)", "w": 6, "wt": "5 bis 7", "art": "a", "u": "Balken zeigt die Mitte der Spanne [1:12]"},
     {"n": "Costs of War, bis 2016 (Stand Sept. 2016)", "w": 4.79, "wt": "4,79", "art": "b"},
     {"n": "Costs of War, bis 2019 (Stand Nov. 2018)", "w": 5.9, "wt": "5,9", "art": "b"},
     {"n": "Costs of War, bis 2020 (Stand Nov. 2019)", "w": 6.4, "wt": "6,4", "art": "b"}],
    "quelle": L("Brown University, Costs of War (Neta C. Crawford)", COW),
    "hinweis": "Schätzungen der Haushaltskosten der Kriege nach dem 11. September, einschließlich zugesagter Versorgung von Veteranen."}
rechts = {"typ": "groessen", "titel": "🧩 Rechtsextremes Weltbild", "einheit": "%",
    "zeilen": [
     {"n": "laut Gespräch, „seit Jahren“", "w": 6, "wt": "5 bis 7 %", "art": "a", "u": "Balken zeigt die Mitte der Spanne [1:15]"},
     {"n": "Leipziger Studie 2002", "w": 9.7, "wt": "9,7 %", "art": "b"},
     {"n": "Leipziger Studie 2014", "w": 5.7, "wt": "5,7 %", "art": "b"},
     {"n": "Leipziger Studie 2016", "w": 5.4, "wt": "5,4 %", "art": "b"},
     {"n": "Leipziger Studie 2018", "w": 6.0, "wt": "6,0 %", "art": "b", "u": "Ost 8,5 %, West 5,4 %"}],
    "quelle": L("Leipziger Autoritarismus-Studie 2018", BOELL),
    "hinweis": "Anteil der Befragten mit „geschlossen rechtsextremem Weltbild“. Die weiteren „15 %“ mit Vorurteilen [1:15] wurden nicht geprüft ❓."}
thinktank = {"typ": "groessen", "titel": "🏢 Zahl der Think Tanks", "einheit": "Anzahl",
    "zeilen": [
     {"n": "weltweit laut Gespräch", "w": 6500, "wt": "6.000 bis 7.000", "art": "a", "u": "Balken zeigt die Mitte der Spanne [0:55]"},
     {"n": "weltweit, Ende 2018", "w": 8162, "wt": "8.162", "art": "b"},
     {"n": "davon USA", "w": 1872, "wt": "1.872", "art": "b"}],
    "quelle": L("Go To Think Tank Index 2018", GOTO),
    "hinweis": "Zählung des Think Tanks and Civil Societies Program der Universität Pennsylvania."}
bank = {"typ": "groessen", "titel": "🏦 Bankenrettung", "einheit": "Mrd.",
    "zeilen": [
     {"n": "laut Gespräch „ausgegeben“", "w": 250, "wt": "250 Mrd.", "art": "a", "u": "zuerst „805“ genannt, dann berichtigt [1:11]"},
     {"n": "Kosten des Bundes für private Banken (Stand Ende 2017)", "w": 30, "wt": "rund 30 Mrd. €", "art": "b", "u": "Fehlbetrag FMS 21 Mrd., IKB 9,3 Mrd."}],
    "quelle": L("Bundestag, hib vom 19.09.2018", HIB),
    "hinweis": "Landesbanken sind nicht enthalten; was die 250 Milliarden meinen, bleibt offen ❓."}
medkurs = {"typ": "kurs", "id": "mausfeld-" + K + "-medien", "titel": "📈 Vertrauen in die Medien (%)",
    "reihen": [
     {"name": "Vertraue den Medien bei wichtigen Dingen eher oder voll und ganz", "kurz": "vertrauen", "einheit": "%", "dez": 0, "hoeherGut": None,
      "punkte": [[2008, 29], [2015, 28], [2016, 41], [2017, 42], [2018, 44], [2019, 43]]},
     {"name": "Vertraue eher nicht oder überhaupt nicht", "kurz": "misstrauen", "einheit": "%", "dez": 0, "hoeherGut": None,
      "punkte": [[2008, 9], [2015, 19], [2016, 22], [2017, 17], [2018, 22], [2019, 28]]}],
    "hoeherGut": None, "vergleich": True,
    "quelle": L("Mainzer Langzeitstudie Medienvertrauen 2019", MAINZ) + " – abgerufen 03.12.2026",
    "hinweis": "Bezug zum Gespräch [0:40]: „40 % vertrauen den Medien“. Der Rest der Befragten antwortete „teils, teils“. Die Werte sind aus den Grafiken der Universität Mainz übernommen; Stichproben 500 bis 1.200 Befragte."}
WAHL = [(1949, 31.0, 29.2), (1953, 45.2, 28.8), (1957, 50.2, 31.8), (1961, 45.3, 36.2), (1965, 47.6, 39.3), (1969, 46.1, 42.7), (1972, 44.9, 45.8),
        (1976, 48.6, 42.6), (1980, 44.5, 42.9), (1983, 48.8, 38.2), (1987, 44.3, 37.0), (1990, 43.8, 33.5), (1994, 41.4, 36.4), (1998, 35.1, 40.9),
        (2002, 38.5, 38.5), (2005, 35.2, 34.2), (2009, 33.8, 23.0), (2013, 41.5, 25.7), (2017, 32.9, 20.5), (2021, 24.1, 25.7), (2025, 28.5, 16.4)]
BETEIL = [(1949, 78.5), (1953, 86.0), (1957, 87.8), (1961, 87.7), (1965, 86.8), (1969, 86.7), (1972, 91.1), (1976, 90.7), (1980, 88.6), (1983, 89.1),
          (1987, 84.3), (1990, 77.8), (1994, 79.0), (1998, 82.2), (2002, 79.1), (2005, 77.7), (2009, 70.8), (2013, 71.5), (2017, 76.2), (2021, 76.4), (2025, 82.5)]
wahlkurs = {"typ": "kurs", "id": "mausfeld-" + K + "-wahl", "titel": "📈 Bundestagswahlen: Union und SPD (%)",
    "reihen": [
     {"name": "Zweitstimmen CDU/CSU und SPD zusammen", "kurz": "Union + SPD", "einheit": "%", "dez": 1, "hoeherGut": None,
      "punkte": [[j, round(a + b, 1)] for j, a, b in WAHL]},
     {"name": "Wahlbeteiligung", "kurz": "Beteiligung", "einheit": "%", "dez": 1, "hoeherGut": None, "punkte": [[j, w] for j, w in BETEIL]}],
    "hoeherGut": None, "vergleich": True,
    "quelle": L("Bundeswahlleiterin, Ergebnisse früherer Bundestagswahlen (Juni 2025)", BWL) + " – abgerufen 03.12.2026",
    "hinweis": "Bezug zum Gespräch [1:30]: „50 %, 60 %“ der Stimmen gingen an die „Kartellparteien“. Summe aus den amtlichen Einzelwerten; 1949 nur eine Stimme, bis 1987 früheres Bundesgebiet. Welche Parteien Mausfeld meint, sagt er nicht."}

# ---------- Reiter 1: Überblick ----------
NAB = 24
kopf = {"typ": "folge", "k": K, "kompakt": True, "art": "Gespräch", "kanal": "KenFM Classics",
    "titel": "KenFM im Gespräch mit Prof. Rainer Mausfeld: Warum schweigen die Lämmer", "gast": "Rainer Mausfeld",
    "rolle": "Professor für Wahrnehmungs- und Kognitionsforschung (Universität Kiel, emeritiert) – im Gespräch mit Ken Jebsen",
    "datum": "2018 ❓", "dauer": "1 Std. 38 Min.", "url": URL,
    "thema": "Warum die Bevölkerung schweigt: unsichtbar gemachte Macht, „Elitendemokratie“, Medien und Meinungsmanagement, Angst und Rechtspopulismus – und was Mausfeld als Ausweg sieht.",
    "kacheln": [["7", "Themen"], [str(len(P)), "Abgleich-Punkte"], ["7", "Diagramme"], [str(NAB), "Abschnitte"]],
    "wege": [[K + "ab", "📖", "Gespräch", "%d Abschnitte zum Aufklappen" % NAB], [K + "zeit", "🗓", "Zeitachse", "Ereignisse, Personen, Schriften, Begriffe, Zahlen"], [K + "abgleich", "⚖️", "Abgleich", "alle Punkte, Diagramme, Prüfstand"]]}

kurz = abs_("⚡ In 30 Sekunden", [
    "**Macht:** Sie sei bewusst unsichtbar und abstrakt organisiert worden, damit Wut keinen Adressaten mehr findet [seine Sicht].",
    "**Demokratie:** Die heutige „Elitendemokratie“ sei eine entschärfte Form, die vor Revolutionen schützen soll; Medien und Sozialwissenschaften lenkten die Meinung [seine Sicht].",
    "**Ausweg:** Gemeinschaften bilden, Macht analysieren und den verantwortlichen Parteien die Stimme entziehen – ein „minimales politisches Programm“.",
    "**Abgleich:** Militärausgaben, Kosten des Antiterrorkriegs, Scheidels vier Faktoren und das rechtsextreme Potenzial sind belegt; Think-Tank-Zahl und Bankenrettungs-Kosten weichen ab."])

TH = [{"k": "lamm", "n": "Schweigen und Sprache"}, {"k": "macht", "n": "Unsichtbare Macht"}, {"k": "demo", "n": "Demokratie und Parteien"},
      {"k": "medien", "n": "Medien und Meinungslenkung"}, {"k": "intell", "n": "Intellektuelle, links und rechts"},
      {"k": "angst", "n": "Angst, Chemnitz, Rechtspopulismus"}, {"k": "weg", "n": "Auswege"}, {"k": "r", "n": "Schluss"}]

def A(titel, von, bis, th, liste, dazu=None):
    liste = [re.sub(r"\s*\[\d:\d\d(?:–\d:\d\d)?\](?=[.!?]?$)", "", liste[0])] + liste[1:]   # Kopfzeile bekommt den Sprung von selbst
    b = {"typ": "abschnitt", "titel": "%s [%s–%s]" % (titel, von, bis), "th": th, "liste": liste}
    if dazu: b["dazu"] = dazu
    return b

AB = [
 A("🐑 Begrüßung und das Schweigen der Lämmer", "0:00", "0:05", "lamm", [
    "Ken Jebsen begrüßt Mausfeld zum zweiten Gespräch; dessen Vortrag „Warum schweigen die Lämmer?“ habe knapp 1,5 Millionen Menschen erreicht – geplant war die Veröffentlichung laut Mausfeld nicht.",
    "📌 Den Titel wählte er als „Regieeinfall“; das Thema sei das Schweigen der Bevölkerung, das Machtverhältnisse immer wieder stabilisiert habe [0:01–0:02].",
    "📌 Politiker beriefen sich gern auf die „schweigende Mehrheit“ – so Nixon im Vietnamkrieg [0:01].",
    "📌 Hirte und Herde seien seit der Antike eine politische Metapher; das Lamm stehe in der alten jüdischen Literatur für das Opfertier, das selbst beim Schlachten schweigt [0:02–0:03].",
    "💬 „Das Lamm verkörpert auch eine Ohnmachtserfahrung.“ [0:04]",
    "🔗 Nixons Rede von 1969 im " + ABG + "; 📚 [Ergänzung] Das erste KenFM-Gespräch mit Mausfeld ist auf August 2016 datiert – " + L("Abschrift (TU München)", TUM) + "."]),
 A("👑 Des Kaisers neue Kleider", "0:05", "0:09", "lamm", [
    "Jebsen: Seit 1789 lebe man doch in mehr Demokratie. Mausfeld: Was er im Buch sage, seien „Binsenwahrheiten“ – man nehme die Rolle des Kindes in Andersens Märchen ein.",
    "📌 Man tötet nicht einfach Menschen und greift nicht einfach andere Staaten an; die Kluft zwischen Ideologie und Wirklichkeit werde immer größer [seine Sicht] [0:05–0:06].",
    "📌 Mit Rosa Luxemburg: Auszusprechen, was ist, sei die größte revolutionäre Tat [0:06].",
    "📌 Dafür brauche es weder Abitur noch Expertenwissen – das sei die Idee der Demokratie; sonst müssten „die Hirten“ alles entscheiden [0:07–0:08].",
    "💬 „Der Kaiser ist wirklich nackt.“ [0:07]"]),
 A("🌐 Die Sprache der Globalisierung", "0:09", "0:13", "macht", [
    "Jebsen kündigt an, auch über Chemnitz zu sprechen, das „ein paar Tage hinter uns“ liege, und fragt, wer empfindlicher auf das Aussprechen reagiere: Eliten oder Bürger.",
    "📌 Mausfeld: Jedes Wort sei ein „großes Gepäckstück“ voller ideologischer Prämissen; schon die Frageform lenke [0:09–0:10].",
    "📌 Globalisierung werde wie ein Naturereignis dargestellt; tatsächlich beruhe sie auf bewussten Entscheidungen und sei das „Recht des Stärkeren“ auf internationaler Ebene [seine Sicht] [0:10–0:11].",
    "📌 Die Menschen spürten die Diskrepanz am eigenen Leib und begännen Fragen zu stellen [0:12].",
    "📚 [Ergänzung] Die Ausschreitungen in Chemnitz begannen Ende August 2018; das datiert die Aufnahme auf etwa September 2018 ❓."]),
 A("🕸️ Unsichtbare Macht", "0:13", "0:18", "macht", [
    "**Jebsen:** Unter einem König habe man gewusst, gegen wen man sich wendet; heute sei die Macht „durch die Finger“ geronnen, und wer etwas ausspreche, bekomme einen Stempel – bis zur „Nuklearoption“ Antisemit.",
    "📌 Mausfeld: Wir denken Macht in Personen. Deshalb sei Macht als „Revolutionsprophylaxe“ systematisch unsichtbar und abstrakt gemacht worden [seine Sicht] [0:14–0:16].",
    "📌 **Jebsen:** 45 Personen in Deutschland besäßen so viel wie die untere Hälfte – im Feudalismus wäre das „revolutionsgefährdet“ [0:15].",
    "📌 Es müsse einen „Aggressionsblocker“ geben; Macht liege heute in Netzwerken, die Personen an den Knoten seien austauschbar [0:15–0:18].",
    "🔗 Was amtlich zur 45-Personen-Zahl bekannt ist: " + ABG + "."]),
 A("🏛️ Gegenaufklärung und Schäubles Satz", "0:18", "0:22", "demo", [
    "**Jebsen** fasst zusammen: Seit 1789 erlebe man eine Gegenaufklärung; der Neoliberalismus wolle Freiheit, Gleichheit, Brüderlichkeit wieder abschaffen. Mausfeld stimmt zu.",
    "📌 Die zunehmend abstrakte Machtstruktur solle sich demokratischer Kontrolle entziehen und „wasserdicht“ abgesichert werden [seine Sicht] [0:19].",
    "📌 **Jebsen:** Schäuble habe laut Guardian gesagt, Wahlen dürften Wirtschaftsprogramme nicht ändern; Merkel habe zu 60 Jahren CDU Ähnliches gesagt ❓ [0:20].",
    "📌 Kapitalismus habe die Wirtschaft stets gegen Demokratie abgeschirmt; schon die US-Verfassung folge dem Grundsatz, wem das Land gehöre, der solle es regieren [seine Sicht] [0:20–0:21].",
    "🔗 Was die Bundesregierung 2015 von Schäuble wiedergab: " + ABG + "."]),
 A("🎓 Hofintellektuelle und der Begriff Elite", "0:22", "0:26", "intell", [
    "**Jebsen-Einwand:** Man könne sagen, Mausfeld male schwarz – es gebe doch Wahlen, viele Parteien, neue Parteien kämen hinzu. Mausfeld lehnt die Frage in dieser Form ab.",
    "📌 „Hofintellektuelle“ würden bei Ideologiekritik „hyperdifferenziert“ und verlangten Definitionen, bis der Normalbürger aussteige [0:22–0:24].",
    "📌 Nebenbei erwähnt er den von der CIA geförderten Kongress für kulturelle Freiheit, der auch Intellektuelle „eingeseift“ habe; die Namen in den Untertiteln sind unklar ❓ [0:22–0:23].",
    "📌 „Elite“ sei immer ein wertender, ideologischer Begriff; er benutze ihn nur im Sinn von C. Wright Mills’ „Machtelite“ [0:24–0:26].",
    "💬 „Elitendemokratie ist ein Widerspruch in sich.“ [0:28]"]),
 A("🐕 Hirte, Herde, Besitzer", "0:26", "0:31", "macht", [
    "**Jebsen:** In der Metapher fehle der Besitzer – der Hirte gehorche ihm. Mausfeld: Die politische Metapher solle genau das verdecken.",
    "📌 Mit Nietzsche: Wer es leicht haben wolle, bleibe bei der Herde, achte den Hirten und ehre das Gebiss seines Hundes [0:27].",
    "📌 Idee der Elitendemokratie (Lippmann, schon Aristoteles): Eliten seien dem Gemeinwohl verpflichtet und führten das „dumme Volk“ [0:28].",
    "📌 Der Neoliberalismus sei voller Widersprüche (Polanyi): Alle optimierten ihren Vorteil – nur die Eliten angeblich nicht [0:29].",
    "📌 Die Elitendemokratie sei so gescheitert wie der Staatssozialismus; echte Demokratie sei nie versucht worden [seine Sicht] [0:29–0:31]."]),
 A("🗳️ Repräsentation und Parteien", "0:31", "0:35", "demo", [
    "**Jebsen** fragt, ob Mausfeld noch hinter dem Konzept Parteien stehe, wenn die Wählbaren vorausgewählt seien.",
    "📌 Repräsentation und Parteien seien notwendig; die Vertretung müsse aber nach unten angebunden bleiben, wie in der Rätedemokratie [0:32].",
    "📌 Parteien neigten dazu, zu bürokratisieren und zu „oligarchisieren“ und sich mit den Mächtigen zu verbinden – die „Drehtür“ [0:32–0:33].",
    "📌 Jaspers habe dies schon 1967 kritisiert („Wohin treibt die Bundesrepublik?“) [0:33].",
    "📌 Im Neoliberalismus hätten sich die Eliten selbst „homogenisiert“ [0:34].",
    "🔗 Das Buch erschien 1966 – siehe " + ABG + "."]),
 A("🧯 Demokratie als Revolutionsprophylaxe", "0:35", "0:38", "demo", [
    "Demokratie sei für die Mächtigen ein guter Trick gewesen: Sie vermeide Kämpfe zwischen Eliten und betäube die Wähler [seine Sicht].",
    "📌 Ab etwa Mitte des 19. Jahrhunderts habe man die Demokratierhetorik vorangetrieben [0:35–0:36].",
    "💬 „Es gibt keine bessere Revolutionsprophylaxe als Demokratie.“ [0:35]",
    "📌 **Jebsen-Gegenfrage:** Ist man selbst schuld, wenn man darauf hereinfällt – oder hat man nach „50 Jahren Gehirnwäsche“ gar keine Chance? [0:36]",
    "📌 Mausfeld: Man gehe von der Fiktion des mündigen Bürgers aus, arbeite ihm aber mit dem ganzen Medienwesen entgegen [0:37]."]),
 A("🛒 Supermarkt, Werbung, Konzernmedien", "0:38", "0:41", "medien", [
    "**Jebsen** vergleicht Wahlen mit einem einzigen Supermarkt, dessen Waren alle vom selben Lieferanten kommen.",
    "📌 Mausfeld: Nach der reinen Marktlehre sei Werbung eine Marktverzerrung; ebenso verzerrten Konzernmedien die Wahl des Bürgers [0:39–0:40].",
    "📌 **Jebsen:** Parteien seien wie Marken; 40 % der Menschen vertrauten noch den Medien [0:40].",
    "🔗 Mainzer Langzeitstudie: 2018 vertrauten 44 % – " + ABG + "."]),
 A("🏦 Medien wie die Bundesbank", "0:41", "0:44", "medien", [
    "Medien verfügten über Mittel der Wahrheitsfindung, die Bürger nicht haben; deshalb brauchten sie besondere Glaubwürdigkeit – wie eine Notenbank für echtes Geld.",
    "📌 Weil sie mit der Macht verflochten seien, müssten Konzernmedien „Falschgeld“ ausgeben [seine Sicht] [0:42].",
    "📌 Der Begriff „Fake News“ diene dazu, das Monopol auf das eigene Falschgeld zu sichern [seine Sicht] [0:43].",
    "📌 **Jebsen** fragt nach der Verantwortung der Sozialwissenschaften [0:43]."]),
 A("🔬 Sozialwissenschaften und Meinungsmanagement", "0:44", "0:48", "medien", [
    "Die Sozialwissenschaften seien historisch eng mit Techniken sozialer Kontrolle verbunden – sie „hängen an der Demokratie“ [seine Sicht].",
    "📌 Beispiel Kriegseintritt der USA 1917: Die Bevölkerung habe keinen Krieg gewollt; Lasswell beschrieb das Meinungsmanagement [0:44–0:45].",
    "📌 Die Sowjetunion habe den Körper, nicht den Geist kontrollieren müssen – „wo man mit Panzern regierte“, brauche man keine Sozialwissenschaften [0:45].",
    "📌 Stationen: Le Bon (Massen), Propaganda (Bernays), Lippmann, Milgram; über 100 Jahre seien Milliarden in diese Forschung geflossen [0:46].",
    "📌 **Jebsen:** Sozialwissenschaftler hätten auch Obama beraten („anschubsen“) [0:47]."]),
 A("🕊️ Hoffnung als Hebel – Obama", "0:48", "0:52", "medien", [
    "Das Bedürfnis nach Hoffnung sei keine Schwäche, lasse sich aber zur Manipulation nutzen; Hoffnungslosigkeit erzeuge Spannung, die nach innen oder außen abgeleitet werde.",
    "📌 Wer die Spannung externalisiere, suche Ablenkziele – wie ein Abteilungsleiter, der alle leiden lässt [0:49].",
    "📌 Obama sei „Weltmeister im Hoffnungsmanagement“ gewesen; tatsächlich habe er im letzten Amtsjahr über 25.000 Bomben auf sieben Länder werfen lassen, die meisten Abschiebungen und Drohnenangriffe zu verantworten [0:50–0:51].",
    "📌 Die Kampagne habe einen ersten Preis der Werbebranche gewonnen [0:51].",
    "🔗 CFR zählte 26.172 Bomben, Cannes Lions vergab zwei Grand Prix – " + ABG + ".",
    "❓ Die zwei Bilder von Martin Luther King in Obamas Büro wurden nicht geprüft."]),
 A("🤵 Trump, Obama und die Intellektuellen", "0:52", "0:55", "intell", [
    "**Jebsen:** Die Presse schreibe nur Schlechtes über Trump, der bis heute keinen neuen Krieg angefacht habe, während Obama als einziger Präsident die ganze Amtszeit Krieg führte. Wissen die Medien das nicht?",
    "📌 Mausfeld: Es gebe den der Wahrheit verpflichteten Intellektuellen – immer eine Minderheit – und die „Wasserträger“ der Mächtigen [0:53].",
    "📌 Heute seien das etwa „linke Imperialisten“, die Menschenrechte im Schulterschluss mit den USA und „mit Bombenteppichen“ verwirklichen wollten [seine Sicht] [0:54].",
    "📌 Brecht nannte solche Intellektuelle „Tuis“ [0:54–0:55]."]),
 A("🧫 Think Tanks und „Makrophagen der Macht“", "0:55", "0:58", "intell", [
    "Es gebe 6.000 bis 7.000 Think Tanks, die meisten seit den 1980ern; auch Universitäten seien zur Ware geworden.",
    "📌 Emanzipatorische Bewegungen – auch die Friedensbewegung – würden „zersetzt“, bevor sie entstehen [seine Sicht] [0:55].",
    "💬 Die Intellektuellen seien „so etwas wie die Makrophagen der Macht“. [0:56]",
    "📌 David Hume fragte im 18. Jahrhundert, wie eine Minderheit die Mehrheit so leicht regieren kann [0:56].",
    "📌 **Jebsen:** Hill & Knowlton habe ein Mädchen beschafft, das von Kindern in einem Krankenhaus erzählte [0:57].",
    "🔗 Zählung 2018: 8.162 Think Tanks; die Brutkasten-Aussage betraf ein kuwaitisches Krankenhaus – " + ABG + "."], dazu=[thinktank]),
 A("↔️ Links und rechts", "0:58", "1:03", "intell", [
    "Auf **Jebsens** Frage: Links habe im Sinn der Aufklärung universelle Menschenrechte und Demokratie bedeutet, rechts den Erhalt der Macht von Kirche und Adel.",
    "📌 Links heiße, die eigene Perspektive verallgemeinern zu können – „angewandter Humanismus“; die Spannung zum Eigeninteresse müsse man aushalten [0:58–0:59].",
    "📌 **Jebsen** verweist auf Kant; Mausfeld: Der kategorische Imperativ richte sich an den Einzelnen, hier gehe es um die Gemeinschaft [1:00].",
    "📌 Links sei durch den Bolschewismus „kontaminiert“; er nenne sich lieber „radikaldemokratisch“ [1:01–1:02].",
    "📌 Ablenkthemen und die Spaltung emanzipatorischer Bewegungen seien gewollt [seine Sicht] [1:02]."]),
 A("🏚️ Chemnitz und das Gefühl, abgehängt zu sein", "1:03", "1:09", "angst", [
    "**Jebsen** fragt nach der Wut auf den Straßen in Chemnitz: Rassismus, Sozialabbau oder ein Spiel der Eliten? Mausfeld: Die eigentlichen Probleme lägen nie da, wo sie zu liegen scheinen.",
    "📌 Ein wachsender Teil der Bevölkerung fühle sich abgehängt; die Länder der früheren DDR seien Opfer bewusster politischer Entscheidungen [seine Sicht] [1:04–1:05].",
    "📌 Mit Tolstoi (Herkunft unklar ❓): Die Leute verstünden das meiste falsch, fühlten aber das meiste richtig [1:05].",
    "📌 Der Rechtspopulismus biete eine Geschichte und Gemeinschaft („Volk“), wo der Neoliberalismus sage, es gebe keine Alternative [1:06].",
    "📌 Neoliberale Unsicherheit erzeuge Angst, die man auf die sozial Schwächsten ablenke – hier auf entwurzelte Flüchtlinge [1:07–1:08]."]),
 A("❔ Falsch gestellte Fragen – Migration", "1:09", "1:12", "angst", [
    "**Jebsen-Gegenfrage:** An dem Verbrechen in Chemnitz seien doch ein Iraker und ein Syrer beteiligt gewesen. Mausfeld: Das Beispiel sei „schon manipulativ gewählt“.",
    "📌 Mit Thomas Pynchon: Wer die Fragen vorgibt, muss sich um die Antworten nicht sorgen [1:09].",
    "📌 Migration sei ein ernstes Problem ohne einfache Lösung; durch Kriege und EU-Wirtschaftspolitik in Afrika sei man mitverantwortlich [seine Sicht] [1:10–1:11].",
    "📌 Für die Bankenrettung seien 250 Milliarden ausgegeben worden, ohne Aufschrei [1:11].",
    "🔗 Der Bund bezifferte die Kosten 2018 auf rund 30 Milliarden Euro – " + ABG + "."], dazu=[bank]),
 A("💶 NATO, Krieg gegen den Terror, Steuerflucht", "1:12", "1:15", "angst", [
    "Der NATO-Etat habe 2016 bei 850 Milliarden gelegen, Russlands bei 66 Milliarden – das 13-Fache.",
    "📌 Die USA hätten seit 2001 für den Kampf gegen den Terror 5 bis 7 Billionen ausgegeben [1:12].",
    "📌 Steuerhinterziehung sei so groß, dass man das Sozialnetz damit finanzieren könne ❓ [1:14].",
    "📌 Solche Programme seien „erfolgreich, weil sie nicht erfolgreich sind“: Umverteilung nach oben und Erzeugung von Angst [seine Sicht] [1:14–1:15].",
    "📌 Krieg sei das „mächtigste Geschäft der Wirtschaftsgeschichte“ [1:13].",
    "🔗 NATO 911,7 Mrd., Russland 69,2 Mrd. US-Dollar; Costs of War 5,9 bis 6,4 Billionen – " + ABG + "."], dazu=[militaer, terror]),
 A("📊 Rechtspopulismus und „Kampf gegen rechts“", "1:15", "1:20", "angst", [
    "Das rechtsextreme Potenzial liege seit Jahren konstant bei 5 bis 7 %, dazu etwa 15 % mit Vorurteilen; ein Großteil sei in den früheren Volksparteien eingebunden.",
    "📌 Mit Strauß: Rechts von der Union gebe es „nur die Wand“; vom Asylkompromiss 1993 an seien Vorurteile bedient worden [1:16].",
    "📌 Der „Kampf gegen rechts“ stabilisiere die neoliberale Mitte und richte sich zugleich gegen links, etwa gegen die neue Sammelbewegung [seine Sicht] [1:17–1:18].",
    "💬 „Der beste Kampf gegen den Rechtspopulismus ist also, die neoliberale Mitte zu bekämpfen.“ [1:19]",
    "📌 **Jebsen-Gegenfrage:** Gibt es auch gefährlichen Linksextremismus, eine linke RAF oder einen NSU? Mausfeld: Er habe keine empirischen Indikatoren, es gebe Splittergruppen [1:19–1:20].",
    "📌 **Jebsen** verweist auf den NATO-Krieg gegen Jugoslawien unter SPD und Grünen [1:20]."], dazu=[rechts]),
 A("🐎 Scheidels vier Reiter", "1:20", "1:24", "weg", [
    "Auf **Jebsens** Frage, ob sich der „Irrsinn“ von selbst regele: sicher nicht – die ökologischen Brüche ließen wenig Zeit.",
    "📌 Die Zerstörungen seien nicht mehr lokal begrenzt wie zu Neros Zeit, sondern eine „Weltkrankheit“ [1:21].",
    "📌 Der Stanford-Historiker Walter Scheidel habe Ungleichheit über 5.000 Jahre untersucht und vier Faktoren gefunden, die sie verringerten: Massenkriege, Seuchen, Staatszusammenbrüche, Revolutionen [1:21–1:22].",
    "📌 Scheidel sehe heute keine Chance dafür – diese Vorhersage müsse man durch emanzipatorische Bewegungen „Lügen strafen“ [1:23–1:24].",
    "🔗 Scheidels Thesen laut Stanford – " + ABG + "."]),
 A("🧭 Machtanalyse und Gemeinschaften", "1:24", "1:29", "weg", [
    "Alles emanzipatorisch Erfolgreiche sei nur genau einmal erfolgreich, weil die Macht schnell lerne – deshalb gebe es kein Handbuch.",
    "📌 Mit Philip Mirowski („Untote leben länger“): Ohne Machtanalyse solle man nicht von einer besseren Welt träumen [1:25].",
    "📌 **Jebsen:** Hat die Macht verstanden, dass sie sich selbst zerstört – wie ein Krebs seinen Wirt? Mausfeld: Verteidiger des Status quo überschätzten dessen Stabilität [1:26–1:27].",
    "📌 Gemeinschaften bilden, gegen Fragmentierung und Angsterzeugung arbeiten [1:27].",
    "📌 Er nennt alternative Medien, darunter das Programm des Gastgebers selbst, die NachDenkSeiten und Rubikon [1:28]."]),
 A("✋ Das minimale politische Programm", "1:29", "1:34", "weg", [
    "**Jebsen** fragt nach einer einfachen Möglichkeit für einen Kurswechsel. Mausfeld warnt vor „irrealen Konditionalsätzen“ („wenn alle Menschen friedlich wären …“).",
    "📌 Sein „minimales politisches Programm“: die Parteien nicht mehr wählen, die für den Zustand verantwortlich sind – 50 bis 60 % der Stimmen gingen an die „Kartellparteien“ [1:30].",
    "📌 Würden 30 bis 40 % Unzufriedene ihnen die Stimme entziehen, hätten sie ein Legitimationsproblem [1:30–1:31].",
    "📌 **Jebsen-Einwand:** Die Menschen würden vor Wahlen „bedampft“ wie vom Anästhesisten; Mausfeld räumt ein, nach 100 Jahren Meinungskontrolle sei das „ganz schwer“ [1:31–1:32].",
    "📌 Politisches Kabarett allein helfe nicht; nötig sei eine Repolitisierung [1:32–1:34].",
    "🔗 Union und SPD bekamen 2017 zusammen 53,4 % – " + ABG + "."]),
 A("✉️ Briefe aus dem Handwerk – Schluss", "1:34", "1:38", "r", [
    "Viele Zuschriften kämen nicht aus der Universität, sondern aus dem Handwerk und von Menschen ohne akademische Bildung, die an die Zukunft ihrer Kinder denken.",
    "📌 Je länger jemand die „Sozialisationsinstanzen“ eines Systems durchlaufe, desto geschlossener sein Weltbild [seine Sicht] [1:35].",
    "📌 Jebsen empfiehlt das Buch „Warum schweigen die Lämmer?“ und betont die Vernetzung vieler Menschen [1:36–1:37].",
    "📚 [Ergänzung] Das Buch erschien 2018 im Westend Verlag (304 Seiten) – " + L("Perlentaucher", PERL) + ".",
    "🔗 Mehr zum Gastgeber: " + JEBSEN + "."]),
]
assert len(AB) == NAB, len(AB)
T = [(re.search(r"\[(\d:\d\d)–", b["titel"]).group(1), re.search(r"–(\d:\d\d)\]", b["titel"]).group(1), re.sub(r"^\S+\s|\s\[.*$", "", b["titel"]), b["th"]) for b in AB]
mi = lambda s: int(s.split(":")[0]) * 60 + int(s.split(":")[1])

FI = {"lamm": "🐑", "macht": "🕸️", "demo": "🗳️", "medien": "📺", "intell": "🎓", "angst": "😟", "weg": "🧭"}
SATZ = {
 "lamm": ("Die Lämmer schweigen aus Ohnmacht; nötig sei, einfache Wahrheiten wieder auszusprechen [seine Sicht].", [
    "Hirte und Herde: eine politische Metapher seit der Antike.",
    "„Der Kaiser ist nackt“ – Binsenwahrheiten ohne Expertenwissen.",
    "Sprache ist ideologisch beladen; schon Fragen lenken."]),
 "macht": ("Macht sei bewusst unsichtbar und abstrakt organisiert worden, damit Wut keinen Adressaten findet [seine Sicht].", [
    "Globalisierung als angebliches Naturereignis.",
    "„Aggressionsblocker“ und austauschbare Personen in Netzwerken.",
    "Die Metapher verschweigt den Besitzer der Herde."]),
 "demo": ("Die „Elitendemokratie“ sei eine entschärfte Demokratie, die vor Revolution schützen soll [seine Sicht].", [
    "Wirtschaft wird gegen demokratische Kontrolle abgeschirmt.",
    "Parteien oligarchisieren – Jaspers’ Kritik.",
    "Wahlen als „Revolutionsprophylaxe“."]),
 "medien": ("Medien und Sozialwissenschaften dienten dem Meinungsmanagement; Hoffnung werde ausgenutzt [seine Sicht].", [
    "Medien als „Bundesbank“, die Falschgeld ausgibt.",
    "Von Le Bon und Lippmann bis zur Beratung von Obama.",
    "Obamas Bilanz gegen seine Hoffnungsbotschaft."]),
 "intell": ("Viele Intellektuelle stabilisierten die Macht; „links“ und „rechts“ seien verbrauchte Begriffe [seine Sicht].", [
    "„Hofintellektuelle“, „Tuis“ und „Makrophagen der Macht“.",
    "Think Tanks und kommerzialisierte Universitäten.",
    "Er nennt sich lieber „radikaldemokratisch“."]),
 "angst": ("Neoliberale Unsicherheit erzeuge Angst, die auf die Schwächsten umgelenkt wird [seine Sicht].", [
    "Chemnitz: abgehängt fühlen, Rechtspopulismus als Geschichte.",
    "Bankenrettung, Rüstung, Antiterrorkrieg als Umverteilung.",
    "„Kampf gegen rechts“ stabilisiere die Mitte."]),
 "weg": ("Machtanalyse, Gemeinschaften und das Entziehen der Stimme seien der Weg [seine Sicht].", [
    "Scheidel sieht keine klassische Kraft gegen Ungleichheit.",
    "Erfolge emanzipatorischer Bewegungen gelingen nur einmal.",
    "„Minimales Programm“: verantwortliche Parteien nicht wählen."])}
felder = []
for th in ["lamm", "macht", "demo", "medien", "intell", "angst", "weg"]:
    ab = [t for t in T if t[3] == th]
    felder.append({"k": th, "n": next(x["n"] for x in TH if x["k"] == th), "i": FI[th], "von": ab[0][0], "bis": ab[-1][1],
                   "min": sum(mi(b) - mi(a) for a, b, _, _ in ab), "satz": SATZ[th][0], "kern": SATZ[th][1], "st": zaehl(th)})
GES = sum(f["min"] for f in felder)
themen = {"typ": "themenfelder", "k": K, "titel": "🧭 Worum es geht – sieben Themen",
    "text": "Der Balken zeigt die Anteile an %d Minuten Gespräch (ohne Schluss). Karte antippen: Kernaussagen und Sprung ins Video." % GES,
    "felder": felder}

BT_TEXT = "Hier steht nur, ob Gesagtes und Daten übereinstimmen – kein Urteil darüber, wer Recht hat. Punkt antippen: Daten und Quelle."
bilanz = {"typ": "bilanz", "k": K, "titel": "⚖️ Abgleich auf einen Blick", "text": BT_TEXT, "punkte": P, "zeige": 8, "mehr": "Alle %d Punkte mit Quellen" % len(P)}

faden = abs_("Drei Leitgedanken", [
    "[seine Sicht] Die Bevölkerung schweigt nicht aus Zustimmung, sondern aus Ohnmacht: Macht wurde so abstrakt organisiert, dass Unmut keinen Adressaten mehr findet.",
    "[seine Sicht] Die heutige repräsentative „Elitendemokratie“ ist eine entschärfte Form, die Revolutionen vorbeugt; Medien, Sozialwissenschaften und Intellektuelle halten sie mit Meinungs- und Angstmanagement stabil, Wut wird auf Schwächere umgelenkt.",
    "[seine Sicht] Ein Ausweg beginnt mit Machtanalyse, Gemeinschaft von unten und dem Entzug der Stimme für die verantwortlichen Parteien – ohne Patentrezept. Was Daten zu einzelnen Aussagen sagen, steht im Abgleich."])

steck = tab(["🗂 Steckbrief", ""],
    ["Titel", "KenFM im Gespräch mit Prof. Rainer Mausfeld: Warum schweigen die Lämmer"],
    ["Kanal", "KenFM Classics (YouTube; Neuveröffentlichung eines älteren KenFM-Gesprächs) – " + L("Video ansehen", URL)],
    ["Gastgeber", "Ken Jebsen – " + JEBSEN],
    ["Gast", "Rainer Mausfeld, geb. 1949, Professor für Wahrnehmungs- und Kognitionsforschung an der Universität Kiel (emeritiert) – " + L("Universität Kiel", KIEL) + " · " + L("Westend Verlag", WEST23)],
    ["Länge", "1 Std. 38 Min."],
    ["Datum", "2018 ❓ – Aufnahme laut Gespräch kurz nach den Ereignissen in Chemnitz (Ende August 2018) und zur Zeit der neuen „Sammelbewegung“; ursprüngliches Veröffentlichungsdatum und Datum der Neuveröffentlichung nicht gefunden (abgerufen 03.12.2026)"],
    ["Grundlage", "automatisch erzeugte Untertitel; Hörfehler berichtigt (z. B. „Reiner“ → Rainer, „Lipman“ → Lippmann, „Lebron“ → Le Bon, „Milgam“ → Milgram, „Polanne“ → Polanyi, „Hum“ → Hume, „Hill Norton“ → Hill & Knowlton, „Pinchen“ → Pynchon, „Schomski“ → Chomsky, „Kemnitz“ → Chemnitz); Unklares mit ❓"],
    ["Weggelassen", "keine Namen von Opfern oder Tatverdächtigen in Chemnitz und der Zeugin von 1990 (auch im Gespräch nicht genannt); die Andeutung über einzelne Intellektuelle und den Kongress für kulturelle Freiheit [0:22–0:23] nur als ❓ ohne Namen"],
    ["Hinweis", "Der Gastgeber nennt im Gespräch sein eigenes Programm als Beispiel für alternative Medien [1:28]."])

diagramme = {"typ": "diagramme", "titel": "📊 Die Zahlen auf einen Blick", "text": "Dunkelgrau: im Gespräch genannt. Farbig: Studien und amtliche Daten.",
    "tafeln": [{"n": "Militärausgaben 2016", "b": militaer}, {"n": "Rechtsextremes Weltbild", "b": rechts}, {"n": "Zahl der Think Tanks", "b": thinktank}]}
baum = {"typ": "baum", "titel": "🌳 Themenbaum des Gesprächs", "wurzel": "Warum schweigen die Lämmer",
  "unter": "Rainer Mausfeld · Ken Jebsen · 2018 ❓ · 1 Std. 38 Min.",
  "knoten": [
   {"t": "🐑 Schweigen und Sprache", "k": [{"t": "Lamm und Ohnmacht [0:04]"}, {"t": "Des Kaisers neue Kleider [0:05]"}, {"t": "Wörter als Gepäck [0:10]"}]},
   {"t": "🕸️ Unsichtbare Macht", "k": [{"t": "Globalisierung [0:10]"}, {"t": "Aggressionsblocker [0:15]"}, {"t": "Hirte und Besitzer [0:26]"}]},
   {"t": "🗳️ Demokratie und Parteien", "k": [{"t": "Schäubles Satz [0:20]"}, {"t": "Oligarchie der Parteien [0:32]"}, {"t": "Revolutionsprophylaxe [0:35]"}]},
   {"t": "📺 Medien und Meinungslenkung", "k": [{"t": "Medien als Bundesbank [0:41]"}, {"t": "Sozialwissenschaften [0:43]"}, {"t": "Obama und Hoffnung [0:49]"}]},
   {"t": "🎓 Intellektuelle", "k": [{"t": "Begriff Elite [0:24]"}, {"t": "Think Tanks [0:55]"}, {"t": "Links und rechts [0:58]"}]},
   {"t": "😟 Angst und Chemnitz", "k": [{"t": "Abgehängt [1:04]"}, {"t": "NATO und Antiterrorkrieg [1:12]"}, {"t": "Rechtspopulismus [1:15]"}]},
   {"t": "🧭 Auswege", "k": [{"t": "Scheidels vier Reiter [1:21]"}, {"t": "Machtanalyse [1:25]"}, {"t": "Minimales Programm [1:30]"}]}]}
klapp = lambda t, u, *b: {"typ": "klapp", "titel": t, "unter": u, "bloecke": list(b)}
r1 = R(K, G + ": Überblick", kopf, kurz, themen, diagramme, bilanz,
       hin("**Politisches Thema:** Mausfelds Deutungen sind als „[seine Sicht]“ gekennzeichnet, Aussagen des Gastgebers als „[Gastgeber]“ oder fett. Daneben steht, was Daten und Fachstellen sagen. Die Bewertung bleibt bei dir."),
       klapp("🔦 Aus Mausfelds Sicht – der rote Faden", "sein Standpunkt in drei Sätzen", faden),
       klapp("🌳 Themenbaum und Skizzen", "Gliederung des Gesprächs, zwei Zeichnungen", baum,
             {"typ": "illu", "id": "mkenfm_blocker", "titel": "Skizze: Der „Aggressionsblocker“ – wohin Unmut gelenkt wird (Darstellung laut Mausfeld, schematisch)"},
             {"typ": "illu", "id": "mkenfm_militaer", "titel": "Skizze: Militärausgaben 2016 – NATO und Russland (belegte Werte)"}),
       klapp("🗂 Steckbrief", "Kanal, Länge, Datum, Grundlage", steck))

# ---------- Reiter 2: Gespräch ----------
r2 = R(K + "ab", G + ": Gespräch",
       txt("Das Band zeigt die Themen im Zeitverlauf. Abschnitt antippen: Kernaussagen 📌, kurze Zitate 💬, Ergänzungen 📚 und Offenes ❓; Fragen und Einwände von Ken Jebsen sind fett markiert. Wo es passt, steht das Diagramm im Abschnitt. Zeitangaben springen ins Video."),
       {"typ": "gespraech", "dauer": "1:38", "themen": TH, "teile": [{"von": a, "bis": b, "t": t, "th": th} for a, b, t, th in T]},
       *AB)

# ---------- Reiter 3: Zeitachse und Verzeichnisse ----------
def Z(z, j, t, f="", e=False): return {"z": z, "j": j, "t": t, "f": ("[%s]" % f) if f else "", "e": e}
zeit = {"typ": "zeitachse", "titel": "🗓 Zeitachse – Ereignisse, die im Gespräch vorkommen", "eintraege": [
    Z("4. Jh. v. Chr.", -350, "Aristoteles: Herrschende sollen dem Gemeinwohl verpflichtet sein (laut Mausfeld).", "0:28"),
    Z("18. Jh.", 1750, "David Hume fragt, wie wenige die vielen so leicht regieren können.", "0:56"),
    Z("1787", 1787, "US-Verfassung – laut Mausfeld auf dem Grundsatz „wem das Land gehört, der soll es regieren“ aufgebaut ❓.", "0:21", True),
    Z("1789", 1789, "Französische Revolution: Freiheit, Gleichheit, Brüderlichkeit; laut Jebsen Beginn einer „Gegenaufklärung“.", "0:18"),
    Z("Mitte 19. Jh.", 1850, "Laut Mausfeld treiben die Mächtigen ab hier die Demokratierhetorik voran.", "0:35"),
    Z("1895", 1895, "Gustave Le Bon: „Psychologie der Massen“.", "0:45", True),
    Z("1917", 1917, "Kriegseintritt der USA in den Ersten Weltkrieg; Meinungsmanagement.", "0:44"),
    Z("1920er", 1925, "Laut Mausfeld wird schon jetzt die Verselbständigung der Parteien beklagt; Lippmann, Lasswell und Bernays schreiben über öffentliche Meinung und Propaganda.", "0:33"),
    Z("1949", 1949, "Rainer Mausfeld geboren.", "", True),
    Z("1950er", 1955, "Kongress für kulturelle Freiheit, von der CIA gefördert (im Gespräch erwähnt).", "0:22"),
    Z("1966", 1966, "Karl Jaspers: „Wohin treibt die Bundesrepublik?“ (im Gespräch „67“).", "0:33"),
    Z("03.11.1969", 1969, "Nixons Rede an die „great silent majority“ zum Vietnamkrieg.", "0:01", True),
    Z("1979", 1979, "Mausfeld: Diplom in Psychologie, Universität Bonn.", "", True),
    Z("1984", 1984, "Mausfeld: Promotion in Bonn.", "", True),
    Z("Okt. 1990", 1990, "Aussage vor einem Kongressausschuss über Babys und Brutkästen in Kuwait, organisiert mit Hill & Knowlton.", "0:57"),
    Z("1990", 1990.5, "Mausfeld: Habilitation in Bonn.", "", True),
    Z("1992", 1992, "Mausfeld: Professor in Mannheim.", "", True),
    Z("1993", 1993, "Asylkompromiss (im Gespräch: „93“); Mausfeld wird Professor in Kiel.", "1:16"),
    Z("1995", 1995, "Katz und Mair prägen den Begriff „Kartellpartei“.", "0:31", True),
    Z("1999", 1999, "NATO-Krieg gegen Jugoslawien unter Rot-Grün (von Jebsen genannt).", "1:20", True),
    Z("2001", 2001, "Beginn des „Kriegs gegen den Terror“.", "1:12"),
    Z("2004", 2004, "Mausfeld wird Mitglied der Leopoldina.", "", True),
    Z("2008", 2008, "Finanzkrise und Bankenrettung.", "1:11", True),
    Z("Juni 2009", 2009, "Obamas Wahlkampagne gewinnt in Cannes zwei Grand Prix.", "0:51", True),
    Z("Jan. 2015", 2015, "Wahl in Griechenland; Schäuble: Die Wahl ändert nichts an den Bedingungen der Hilfen.", "0:20", True),
    Z("2015", 2015.5, "Mausfelds Vortrag „Warum schweigen die Lämmer?“ (laut Jebsen rund 1,5 Mio. Aufrufe ❓).", "0:00"),
    Z("Aug. 2016", 2016, "Erstes KenFM-Gespräch mit Mausfeld (Abschrift datiert 05.08.2016).", "0:00", True),
    Z("2016", 2016.5, "Mindestens 26.172 US-Bomben in sieben Ländern; NATO-Staaten geben 911,7 Mrd. US-Dollar für Verteidigung aus.", "0:50"),
    Z("Jan. 2017", 2017, "Walter Scheidel: „The Great Leveler“.", "1:21", True),
    Z("Jan. 2018", 2018, "Bericht: 45 Deutsche besitzen so viel wie die Hälfte der Bevölkerung.", "0:15", True),
    Z("Ende Aug. 2018", 2018.6, "Ausschreitungen in Chemnitz nach einer Gewalttat.", "1:03", True),
    Z("Herbst 2018", 2018.7, "Buch „Warum schweigen die Lämmer?“ erscheint (Westend); vermutlich Aufnahme dieses Gesprächs ❓.", "1:36"),
    Z("Nov. 2018", 2018.9, "Leipziger Autoritarismus-Studie: 6,0 % mit geschlossen rechtsextremem Weltbild; Rezension in der Süddeutschen Zeitung.", "1:15", True),
    Z("2019", 2019, "Buch „Angst und Macht“.", "", True),
    Z("20.11.2023", 2023, "Buch „Hybris und Nemesis“.", "", True),
    Z("📚 03.12.2026", 2026, "Transkript abgerufen; Datum der Neuveröffentlichung bei KenFM Classics nicht gefunden.", "", True)]}
zeit["eintraege"].sort(key=lambda e: e["j"])
personen = tab(["👤 Person", "Wer", "Im Gespräch", "Fundstelle"],
    ["Rainer Mausfeld", "Kognitionsforscher, Universität Kiel (emeritiert)", "Gast", "–"],
    ["Ken Jebsen", "Journalist, Gastgeber von KenFM", "Fragen, Einwände, eigene Thesen", "[0:00]"],
    ["Richard Nixon", "US-Präsident 1969–1974", "„schweigende Mehrheit“", "[0:01]"],
    ["Hans Christian Andersen", "Dichter", "„Des Kaisers neue Kleider“", "[0:05]"],
    ["Rosa Luxemburg", "Sozialistin (1871–1919)", "„Sagen, was ist“", "[0:06]"],
    ["Wolfgang Schäuble", "Bundesfinanzminister 2009–2017", "Satz zu Wahlen und Wirtschaftsprogrammen", "[0:20]"],
    ["Angela Merkel", "Bundeskanzlerin 2005–2021", "angebliche Rede zu 60 Jahren CDU ❓", "[0:20]"],
    ["C. Wright Mills", "Soziologe", "„Machtelite“", "[0:25]"],
    ["Friedrich Nietzsche", "Philosoph", "Hirte, Herde, Gebiss des Hundes", "[0:27]"],
    ["Walter Lippmann", "Journalist", "„Die öffentliche Meinung“, Elitendemokratie", "[0:28]"],
    ["Aristoteles", "Philosoph der Antike", "Gemeinwohl der Herrschenden", "[0:28]"],
    ["Karl Polanyi", "Wirtschaftshistoriker", "Widersprüche des freien Marktes", "[0:29]"],
    ["Karl Jaspers", "Philosoph", "Kritik der Parteienherrschaft", "[0:33]"],
    ["Harold D. Lasswell", "Politikwissenschaftler", "Propaganda im Ersten Weltkrieg", "[0:44]"],
    ["Gustave Le Bon", "Sozialpsychologe", "Irrationalität der Massen", "[0:45]"],
    ["Edward Bernays", "PR-Berater (im Gespräch nur „Propaganda“, Name unklar ❓)", "Propaganda", "[0:46]"],
    ["Stanley Milgram", "Psychologe", "Gehorsamsexperiment", "[0:46]"],
    ["Barack Obama", "US-Präsident 2009–2017", "Hoffnungsmanagement, Kriegsbilanz", "[0:47]"],
    ["Donald Trump", "US-Präsident ab 2017", "„Rüpel“, keine neuen Kriege (Jebsen)", "[0:51]"],
    ["Noam Chomsky", "Linguist, Kritiker", "Untersuchungen zu Intellektuellen; intellektuelle Selbstverteidigung", "[0:53]"],
    ["Bertolt Brecht", "Dichter", "„Tuis“", "[0:54]"],
    ["David Hume", "Philosoph", "Wenige regieren viele", "[0:56]"],
    ["Immanuel Kant", "Philosoph", "kategorischer Imperativ", "[1:00]"],
    ["Leo Tolstoi", "Schriftsteller (Zuordnung unklar ❓)", "„verstehen falsch, fühlen richtig“", "[1:05]"],
    ["Thomas Pynchon", "Schriftsteller", "Fragen vorgeben", "[1:09]"],
    ["Franz Josef Strauß", "CSU-Vorsitzender", "„rechts von uns nur die Wand“ ❓", "[1:16]"],
    ["Walter Scheidel", "Althistoriker, Stanford", "vier Kräfte gegen Ungleichheit", "[1:21]"],
    ["Philip Mirowski", "Wirtschaftshistoriker", "„Untote leben länger“", "[1:25]"])
studien = tab(["📚 Studie oder Schrift", "Worum es geht", "Fundstelle", "Link"],
    ["Mausfeld 2018: „Warum schweigen die Lämmer?“", "Buch zum Gespräch, Westend, 304 Seiten", "[1:36]", L("Perlentaucher", PERL)],
    ["Lippmann 1922: „Public Opinion“", "öffentliche Meinung, Elitendemokratie", "[0:28]", "–"],
    ["Lasswell 1927: „Propaganda Technique in the World War“", "Propaganda im Ersten Weltkrieg", "[0:44]", "–"],
    ["Mills 1956: „The Power Elite“", "Machtelite", "[0:25]", "–"],
    ["Jaspers 1966: „Wohin treibt die Bundesrepublik?“", "Parteienoligarchie", "[0:33]", L("bpb, APuZ 31/1968", JASP)],
    ["Katz/Mair 1995: Cartel Party 📚", "Begriff Kartellpartei", "[0:31]", L("EUI-Archiv", EUI)],
    ["Scheidel 2017: „The Great Leveler“", "Gewalt und Ungleichheit über 5.000 Jahre", "[1:21]", L("Stanford", STAN)],
    ["Mirowski: „Untote leben länger“", "Neoliberalismus nach der Finanzkrise", "[1:25]", "–"],
    ["Leipziger Autoritarismus-Studie 2018 📚", "rechtsextreme Einstellungen", "[1:15]", L("Böll-Stiftung", BOELL)],
    ["Mainzer Langzeitstudie Medienvertrauen 📚", "Vertrauen in Medien 2008–2019", "[0:40]", L("Universität Mainz", MAINZ)],
    ["CFR 2017: Bomben 2016 📚", "Zählung der US-Bomben", "[0:50]", L("CFR", CFR)],
    ["Costs of War 📚", "Kosten der Kriege nach 2001", "[1:12]", L("Brown University", COW)],
    ["Go To Think Tank Index 2018 📚", "Zahl der Think Tanks", "[0:55]", L("Univ. Pennsylvania (Kopie)", GOTO)])
begriffe = tab(["📖 Begriff", "Erklärung", "Fundstelle"],
    ["Schweigende Mehrheit", "Bevölkerungsteil, der sich nicht äußert und auf den sich Politiker berufen", "[0:01]"],
    ["Binsenwahrheit", "bei Mausfeld: einfache, jedem zugängliche Einsicht", "[0:05]"],
    ["Revolutionsprophylaxe", "bei Mausfeld: Vorbeugung gegen Aufstände durch unsichtbare Macht und Wahlen [seine Begriffe]", "[0:16]"],
    ["Aggressionsblocker", "bei Mausfeld: was verhindert, dass sich Unmut gegen die Mächtigen richtet [seine Begriffe]", "[0:15]"],
    ["Elitendemokratie", "Demokratie, in der Eliten entscheiden und Wahlen nur legitimieren – bei Mausfeld ein Widerspruch", "[0:28]"],
    ["Machtelite", "nach C. Wright Mills: wer Macht über andere hat", "[0:25]"],
    ["Kartellparteien", "Begriff von Katz und Mair 1995 für staatsnahe Parteien", "[0:31]"],
    ["Homo oeconomicus", "Menschenbild des nur nutzenmaximierenden Menschen", "[0:29]"],
    ["Meinungsmanagement", "gezielte Steuerung der öffentlichen Meinung", "[0:44]"],
    ["Tuis", "Brechts Spottwort für Intellektuelle, die ihren Verstand vermieten", "[0:54]"],
    ["Makrophagen", "Fresszellen des Immunsystems; bei Mausfeld Bild für Intellektuelle, die Gefahren für die Macht „fressen“", "[0:56]"],
    ["Irreale Konditionalsätze", "„Wenn alle Menschen …“ – Sätze mit unerfüllbarer Voraussetzung", "[1:29]"],
    ["Sammelbewegung", "2018 gegründete Bewegung „aufstehen“ (im Gespräch ohne Namen) ❓", "[1:18]"])
_ST = {"g": "deckt sich", "t": "teils", "u": "Unterschied", "o": "offen ❓", "": "nicht geprüft"}
zahlen = tab(["📊 Zahl im Gespräch", "Angabe", "Stand im Abgleich", "Fundstelle"],
    *[[n, w, _ST[s], "[%s]" % f] for n, w, s, f in [
    ("Zuschauer des Vortrags", "knapp 1,5 Millionen", "", "0:00"),
    ("Französische Revolution", "1789", "", "0:04"),
    ("Personen mit so viel Reichtum wie die untere Hälfte", "45 Personen / 50 %", "t", "0:15"),
    ("Jahre „Gehirnwäsche“ (Jebsen)", "50", "", "0:36"),
    ("Wahlen", "alle vier Jahre", "", "0:36"),
    ("Medienvertrauen", "40 %", "t", "0:40"),
    ("Kriegseintritt der USA", "Erster Weltkrieg", "o", "0:44"),
    ("Forschung zur Meinungslenkung", "über 100 Jahre, Milliarden", "", "0:46"),
    ("Bomben im letzten Amtsjahr Obamas", "über 25.000 auf 7 Länder", "t", "0:50"),
    ("Bilder von Martin Luther King im Büro", "2", "", "0:51"),
    ("Think Tanks", "6.000 bis 7.000, meist seit den 80ern", "u", "0:55"),
    ("Hume", "18. Jahrhundert", "", "0:56"),
    ("Bankenrettung", "„805“, berichtigt auf 250 Milliarden", "u", "1:11"),
    ("NATO-Etat 2016", "850 Milliarden", "g", "1:12"),
    ("Militärausgaben Russland", "66 Milliarden", "g", "1:12"),
    ("Verhältnis NATO zu Russland", "13-fach", "g", "1:12"),
    ("Kosten Krieg gegen den Terror seit 2001", "5 bis 7 Billionen", "g", "1:12"),
    ("rechtsextremes Potenzial", "5 bis 7 %", "g", "1:15"),
    ("Menschen mit Vorurteilen", "etwa 15 %", "o", "1:15"),
    ("Asylkompromiss", "1993", "", "1:16"),
    ("Scheidels Untersuchungszeitraum (Piketty: 500)", "5.000 Jahre", "", "1:21"),
    ("Kräfte gegen Ungleichheit", "4", "g", "1:22"),
    ("Jaspers’ Buch", "„67“ (tatsächlich 1966)", "t", "0:33"),
    ("Stimmen für „Kartellparteien“", "50 bis 60 %", "t", "1:30"),
    ("Unzufriedene", "30 bis 40 %", "", "1:30"),
    ("Psychoanalyse für Führungspersonen (Beispiel)", "10 Jahre", "", "1:29"),
    ("Erfahrung mit Meinungskontrolle", "100 Jahre", "", "1:32")]])
r3 = R(K + "zeit", G + ": Zeitachse",
       txt("Oben die Ereignisse in zeitlicher Folge; Einträge mit 📚 sind Ergänzungen, die im Gespräch nicht oder ohne Datum vorkommen. Darunter vier Verzeichnisse zum Aufklappen."),
       zeit,
       klapp("👤 Personen", "%d Einträge" % len(personen["zeilen"]), personen),
       klapp("📚 Studien und Schriften", "mit Fundstelle und Link", studien),
       klapp("📖 Begriffe", "von schweigender Mehrheit bis Sammelbewegung", begriffe),
       klapp("📊 Zahlen-Verzeichnis", "jede genannte Zahl mit dem Stand des Abgleichs", zahlen))

# ---------- Reiter 4: Abgleich ----------
diagr4 = {"typ": "diagramme", "titel": "📊 Diagramme zum Abgleich", "text": "Dunkelgrau: im Gespräch genannt. Farbig: Studien und amtliche Daten.",
    "tafeln": [{"n": "Militärausgaben 2016", "b": militaer}, {"n": "Kosten Antiterrorkrieg", "b": terror}, {"n": "Rechtsextremes Weltbild", "b": rechts},
               {"n": "Zahl der Think Tanks", "b": thinktank}, {"n": "Bankenrettung", "b": bank}]}
PS = dict(pruefstand=True)
ps_text = dict(txt("**Gleicher Maßstab für beide Seiten.** Oben steht, was Daten und Studien zu den Aussagen sagen. Hier steht, was auf Seiten von Staat und Behörden belegt ist – nur Punkte mit amtlicher Quelle, die das Gespräch berührt (Vermögen, Bankenrettung, Griechenland 2015). Die Bewertung bleibt bei dir."), **PS)
ps_staat = dict(tab(["🏛️ Staat und Institutionen im Prüfstand", "Was belegt ist 📚", "Quelle"],
    ["Kosten der Bankenrettung", "Die Bundesregierung bezifferte 2018 die Kosten der Rettung privater Banken für den Bund auf rund 30 Mrd. Euro (Fehlbetrag der FMS 21 Mrd., IKB 9,3 Mrd., Stand Ende 2017). Eine abschließende Zahl nannte sie nicht, weil Maßnahmen für Commerzbank, Hypo Real Estate und frühere WestLB noch liefen.", L("Bundestag, hib 19.09.2018", HIB)],
    ["Wahl in Griechenland 2015", "Die Bundesregierung gab im Januar 2015 Schäubles Aussage wieder, die Wahl ändere nichts an den Regeln und Bedingungen der Hilfen; im selben Text sagte er der neuen Regierung weitere Hilfe zu.", L("Bundesregierung, 29.01.2015", BREG15)],
    ["Kenntnisse über sehr große Vermögen", "Auf eine Kleine Anfrage zur 45-Personen-Zahl antwortete die Bundesregierung im Oktober 2018, zu Millionären und Milliardären lägen ihr keine Informationen auf Basis wissenschaftlich gesicherter Daten vor.", L("Drucksache 19/5018", BT5018)]), **PS)
ps_daten = dict(tab(["📉 Daten, die nicht erhoben wurden", "Was dazu belegt ist 📚", "Quelle"],
    ["Ränder der Vermögensverteilung", "Laut Bundesregierung (2018) erfassen die Befragungen SOEP (zuletzt 2012), EVS (2013) und PHF (2014) die Ränder der Verteilung nur unzureichend; zum untersten Zehntel lagen ihr ebenfalls keine Informationen vor.", L("Drucksache 19/5018", BT5018)],
    ["Endgültige Kosten der Finanzkrise", "Die Kosten der Bankenrettung lassen sich nach Angabe der Bundesregierung erst nach Abschluss aller Stabilisierungsmaßnahmen feststellen; die Landesbanken werden gesondert erfasst.", L("Bundestag, hib 19.09.2018", HIB)]), **PS)
ps_fragen = dict(abs_("Fragen", [
    "Wann liegen belastbare amtliche Daten zu sehr großen Vermögen in Deutschland vor?",
    "Wie hoch sind die endgültigen Kosten der Bankenrettung für Bund und Länder zusammen, einschließlich der Landesbanken?",
    "Welche Bedingungen der Griechenland-Hilfen wurden nach der Wahl im Januar 2015 tatsächlich neu verhandelt?"]), **PS)
ps_stand = dict(abs_("⚖️ Stand der Belege", [
    "Belegt ist, worauf sich mehrere Aussagen im Gespräch stützen können: die Größenordnung der Militärausgaben von NATO und Russland, die Kosten des Antiterrorkriegs, die Zahl der US-Bomben 2016, das konstante rechtsextreme Potenzial seit 2014, Scheidels vier Kräfte, Nixons „schweigende Mehrheit“ und der Preis für Obamas Kampagne.",
    "Ebenso belegt ist, wo Daten anders aussehen: Es gibt mehr Think Tanks als genannt, die Bankenrettung kostete den Bund rund 30 statt 250 Milliarden, Jaspers’ Buch erschien 1966, und die Brutkasten-Geschichte spielte in Kuwait.",
    "Offen bleiben die 45-Personen-Zahl (amtlich keine gesicherten Daten), Merkels angebliche Rede, das John-Jay-Zitat, Drohnen- und Waffenexport-Rekorde, Steuerhinterziehung und das Veröffentlichungsdatum.",
    "Deutungen – Macht als bewusst unsichtbar gemacht, Demokratie als Revolutionsprophylaxe – sind seine Sicht und lassen sich mit Daten weder bestätigen noch widerlegen. Ein Urteil, wer Recht hat, steht hier nicht."]), **PS)
offen = abs_("❓ Offen geblieben", [
    "Ursprüngliches Veröffentlichungsdatum bei KenFM und Datum der Neuveröffentlichung bei KenFM Classics.",
    "Reichweite des Vortrags („knapp 1,5 Millionen“).",
    "45 Personen mit so viel Vermögen wie die untere Hälfte: keine amtlich gesicherten Daten.",
    "Guardian-Bericht zu Schäubles Satz; Merkels Rede zu 60 Jahren CDU.",
    "Wie stark die Propaganda 1917 die Stimmung in den USA änderte; Lasswells Darstellung (Buch nicht geöffnet).",
    "Drohnenangriffe und Waffenexporte im Vergleich mit allen US-Präsidenten (belegt nur gegenüber Bush); Gesamtzahl der Abschiebungen je US-Präsident; Bilder von Martin Luther King im Oval Office.",
    "Trumps Kriegsbilanz bis 2018; Anteil „Democracy“ in Namen von Think Tanks.",
    "Was die 250 Milliarden der Bankenrettung meinen; Umfang der Steuerhinterziehung (nur Schätzungen).",
    "„Etwa 15 %“ mit Vorurteilen; Strauß-Zitat; Herkunft des Tolstoi-Satzes.",
    "Namen in den Untertiteln zum Kongress für kulturelle Freiheit [0:22–0:23] („Böllen“, „Hanne Arend“) [unklar]."])
def _links(*objs):
    aus, seh = [], set()
    def lauf(o):
        if isinstance(o, str):
            for t, u in re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", o):
                if u not in seh and u != URL: seh.add(u); aus.append([t, u])
        elif isinstance(o, dict): [lauf(v) for v in o.values()]
        elif isinstance(o, (list, tuple)): [lauf(v) for v in o]
    lauf(objs); return aus
quellen4 = {"typ": "quellen", "eintraege": [[VT, URL]] + _links(P, diagr4, medkurs, wahlkurs, ps_staat, ps_daten, studien, steck, AB)}
r4 = R(K + "abgleich", G + ": Abgleich",
       txt("Zuerst die Diagramme, dann alle %d Punkte nach Themen, dann der Prüfstand für Staat und Institutionen. Oben steht jeweils die Aussage aus dem Gespräch, darunter Daten und Quelle. **Keine Empfehlung.**" % len(P)),
       diagr4, medkurs, wahlkurs,
       {"typ": "bilanz", "k": K, "titel": "⚖️ Alle Punkte", "text": BT_TEXT, "punkte": P, "filter": True, "zu": True, "gruppen": True},
       ps_text,
       dict(klapp("🏛️ Staat und Institutionen im Prüfstand", "3 belegte Punkte mit Quelle", ps_staat), **PS),
       dict(klapp("📉 Daten, die nicht erhoben wurden", "2 Lücken: große Vermögen, Kosten der Finanzkrise", ps_daten), **PS),
       dict(klapp("❓ Offene Fragen an die Institutionen", "3 Fragen, aus den Punkten abgeleitet", ps_fragen), **PS),
       ps_stand,
       klapp("❓ Offen geblieben", "was nicht belegt oder nicht geprüft werden konnte", offen),
       hin("Im Gespräch kommen Hoffnungslosigkeit und Suizidalität kurz vor [0:48]. Hilfe in seelischen Krisen gibt die Telefonseelsorge, 0800 111 0 111, kostenlos und rund um die Uhr."),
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
h = h[:m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + h[m.end(2):]
open(Q, 'w').write(h); print('eingebaut:', ids, '·', len(P), 'Punkte', {k: sum(1 for p in P if p['st'] == k) for k in 'gtuo'}, '·', len(AB), 'Abschnitte')
