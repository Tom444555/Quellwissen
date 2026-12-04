"""KenFM-Gespräch „KenFM im Gespräch mit Bernd Senf: Der Nebel um das Geld“ (Kanal KenFM Classics, Kürzel senf).
Stand 03.12.2026: neuer Folgen-Aufbau (Überblick mit Themenfeldern, Diagramm-Reitern, Abgleich-Bilanz; Diagramme in den Abschnitten).
Aufruf aus dem Repo-Hauptordner:  python3 werkzeug/gen/kenfm/gen_senf.py  → schreibt die vier Reiter bei A-15 (kenfm) vor „web“.
Testlauf:  QW_Q=<ordner>/test.html python3 <ordner>/gen_senf.py   (vorher rahmen_kenfm.py, damit es den Autor kenfm gibt)"""
import json, os, re, sys
sys.path.insert(0, 'werkzeug')
from bausteine import *

K = "senf"; G = "Senf"; AUTOR = "kenfm"
URL = "https://www.youtube.com/watch?v=EP9--17wdvI"
TITEL = "KenFM im Gespräch mit Bernd Senf: Der Nebel um das Geld"
L = lambda t, u: "[%s](%s)" % (t, u)
VIDEO_Q = ["Video: %s – KenFM Classics (YouTube)" % TITEL, URL]

# ---------- Quellen (alle am 03.12.2026 geöffnet) ----------
BOE = "https://www.bankofengland.co.uk/quarterly-bulletin/2014/q1/money-creation-in-the-modern-economy"
BBK_FAQ = "https://www.bundesbank.de/de/service/schule-und-bildung/unterrichtsmaterialien/faq-zum-thema-geldschoepfung"
BBK_ST = "https://www.bundesbank.de/de/presse/pressemitteilungen/deutsche-staatsschulden-992718"
IW = "https://www.iwkoeln.de/fileadmin/user_upload/Studien/Kurzberichte/PDF/2023/IW-Kurzbericht_2023-Zinsausgaben-Bund.pdf"
DSI = "https://steuerzahler.de/aktuelles/detail/dsi-impuls-nr-44-die-erstarrung-oeffentlicher-haushalte-durch-zinszahlungen"
STL = "https://www.stlouisfed.org/in-plain-english/who-owns-the-federal-reserve-banks"
SALON = "https://salon.com/2007/12/21/woodrow_wilson_federal_reserve"
WU = "https://www.wu.ac.at/geschichte/institut/forschung/virtuelle-ausstellung-freiwirtschaftliche-markierungen/konstruktiver-ungehorsam"
NPR = "https://www.npr.org/sections/money/2019/08/27/754323652/the-strange-unduly-neglected-prophet"
BROOK = "https://www.brookings.edu/articles/democrats-and-republicans-agree-reinstate-glass-steagall"
STATE = "https://history.state.gov/milestones/1969-1976/nixon-shock"
BOE_OWN = "https://www.bankofengland.co.uk/explainers/who-owns-the-bank-of-england"
CREUTZ = "https://www.humane-wirtschaft.de/pdf_z/creutz_zinsanteil-in-preisen.pdf"
HIB = "https://www.bundestag.de/presse/hib/-/569536"
LTO = "https://www.lto.de/recht/nachrichten/n/vg-berlin-nur-eingeschraenkte-auskunftspflicht-zu-ackermann-abendessen-im-kanzleramt"
BPB_H = "https://www.bpb.de/kurz-knapp/hintergrund-aktuell/196955/vor-30-jahren-ermordung-von-alfred-herrhausen/"
BBK_BRAK = "https://bundesbank.de/resource/blob/607764/8f3018d0c68b793935d88551a7b39edb/472B63F073F071307366337C94F8C870/brakteaten-der-stauferzeit-1138-1254-data.pdf"
SVENS = "https://www.ifn.se:443/media/xhwhyuu3/2021-svensson-periodical-recoinage-and-economic-development-in-medieval-hessen.pdf"
BIBEL = "https://www.churchofjesuschrist.org/study/scriptures/ot/gen/47?lang=deu"
EZB_MR = "https://www.ecb.europa.eu/ecb-and-you/explainers/tell-me/html/minimum_reserve_req.de.html"
BVERWG = "https://www.bverwg.de/de/pm/2022/26"
SWISS = "https://swissvotes.ch/vote/618.00/kurzbeschreibung-de.pdf"
BT67 = "https://www.bundestag.de/dokumente/textarchiv/2017/kw19-kalenderblatt-stabilitaetsgesetz-505290"
CREUTZ59 = "https://www.humane-wirtschaft.de/pdf_z/creutz-grafik-59b_zinsbelastungen.pdf"

# ---------- Abgleich-Punkte (g deckt sich · t teils · u Unterschied · o offen) ----------
P = [
 # Zins
 dict(th="zins", f="0:33", st="g", a="Bei 5 % Zinsen verdoppelt sich ein Betrag in knapp 15 Jahren; danach geht es 2, 4, 8, 16 … weiter.",
      s="Rechnerisch stimmt das: Bei 5 % Zins mit Zinseszins verdoppelt sich ein Betrag nach rund 14,2 Jahren [Ergänzung, Nachrechnung]. Wie schnell sich Vermögen und Schulden in der Wirklichkeit entwickeln, hängt davon ab, ob Erträge wirklich wieder angelegt werden und wie hoch die Zinsen über die Jahre sind.",
      q="eigene Nachrechnung: 1,05 hoch 14,2 ≈ 2"),
 dict(th="zins", f="0:45", st="u", top=1, a="[Gastgeber] Knapp 50 % der Steuergelder gingen nur für die Zinsen der Staatsschulden drauf.",
      s="Für den Bund zeigen die gefundenen Zahlen deutlich weniger: 2021 gingen 1,3 % der Steuereinnahmen für Zinsen weg, 2023 und 2024 je 9,1 %; für die Planung bis 2028 werden 10,7 % erwartet. Den Wert für 2016, das Jahr der Aufnahme, habe ich nicht in einer amtlichen Quelle abgerufen ❓.",
      q=L("IW-Kurzbericht 75/2023", IW) + " · " + L("Deutsches Steuerzahlerinstitut, 30.04.2025, nach Stabilitätsrat", DSI)),
 dict(th="zins", f="0:40", st="t", a="Der Schuldenberg der Bundesrepublik ist über Jahrzehnte immer weiter angestiegen, trotz aller Versprechen.",
      s="Langfristig stieg der Schuldenstand, aber nicht in jedem Jahr: Laut Bundesbank sank er von 2.133 Mrd. Euro (2017) auf 2.076 Mrd. Euro (2019) und stieg danach auf 2.838 Mrd. Euro (2025). Gemessen an der Wirtschaftsleistung lag er 2025 bei 63,5 %.",
      q=L("Bundesbank, 31.03.2026", BBK_ST) + " · " + L("Bundesbank, 31.03.2025", "https://www.bundesbank.de/de/presse/pressemitteilungen/deutsche-staatsschulden-954838")),
 dict(th="zins", f="2:43", st="t", top=1, a="Nach Helmut Creutz sind im Schnitt an die 40 % der Preise Zinslasten, bei Wohnungen bis zu 70 %.",
      s="Creutz selbst nennt „etwa 30 bis 40 Prozent“ und rechnet dabei die Verzinsung des Eigenkapitals mit ein. Nur mit den Zinsen auf Schulden kommt er auf 20 % (1990) und 23 % (1996) der Ausgaben der Haushalte. Er nennt seine Zahlen selbst „Überschlagsrechnungen“; sein Text ist eine Antwort auf ein Gegenbuch von Gerhard Niederegger. Eine amtliche Statistik dazu wurde nicht gefunden ❓.",
      q=L("Creutz: Der Zinsanteil in den Preisen", CREUTZ)),
 dict(th="zins", f="2:46", st="t", a="Nach diesen Schätzungen zahlen 85 % der Menschen über die Preise mehr Zinsen, als sie selbst bekommen; 15 % gewinnen.",
      s="In seiner Grafik 59b (Bezugsjahr 2000, eigene Umrechnungen nach Bundesbank und Einkommens- und Verbrauchsstichprobe) teilt Creutz die Haushalte in zehn gleich große Gruppen: Bei den ersten acht übersteigen die Zinslasten die Zinserträge, bei der neunten gleichen sie sich etwa aus, nur die zehnte gewinnt. Die Aufteilung lautet dort also 80 % / 10 % / 10 %. Es ist seine eigene Rechnung; eine amtliche Verteilungsrechnung dazu wurde nicht gefunden ❓.",
      q=L("Creutz: Grafik 59b, Zinsbelastungen der Haushalte", CREUTZ59) + " · " + L("Creutz: Der Zinsanteil in den Preisen", CREUTZ)),
 # Geldgeschichte
 dict(th="gesch", f="0:51", st="t", a="In der Josefsgeschichte (1. Mose 47) verloren die Bauern erst ihr Gold, dann Vieh, dann Boden und wurden schließlich leibeigen.",
      s="Die Abfolge steht so im Text: Geld, Vieh, dann Land und die Menschen selbst. Dort ist aber von „Geld“ die Rede, nicht von Gold, und es geht um Kauf und Verkauf, nicht um Kredite oder Pfand. Am Ende müssen die Bauern ein Fünftel der Ernte abgeben; das Land der Priester ist ausgenommen.",
      q=L("1. Mose 47 (deutsche Übersetzung)", BIBEL)),
 dict(th="gesch", f="1:02", st="g", a="Im Hochmittelalter wurden die dünnen Münzen immer wieder eingezogen und mit einem Abschlag (etwa 20 %) für die Staatskasse neu ausgegeben.",
      s="Das beschreibt die Münzsammlung der Bundesbank: Die Münzverrufung war meist jährlich, in Magdeburg zweimal, in Böhmen und Schlesien drei- bis viermal im Jahr. Den Verlust je Umtausch setzt man nach späteren Quellen meist mit 25 % an. Zweck war Geld für den Landesherrn.",
      q=L("Bundesbank: Brakteaten der Stauferzeit 1138–1254", BBK_BRAK)),
 dict(th="gesch", f="1:04", st="t", top=1, a="[seine Sicht, nach Gesell und Walker] Weil niemand das Geld horten wollte, lief es schnell um – das erkläre 300 Jahre wirtschaftliche Blüte.",
      s="Die Münzsammlung der Bundesbank sieht eher die Belastung: Die Verrufungen „beeinträchtigten die Wirtschaftstätigkeit stark“, Kaufleute wichen auf Wiegen und Barren aus. Eine Studie zu Hessen (1150–1320) findet dagegen einen engen Zusammenhang mit der frühen Entwicklung von Märkten und Städten; mit wachsendem Fernhandel sei das System an Grenzen gestoßen.",
      q=L("Bundesbank: Brakteaten der Stauferzeit", BBK_BRAK) + " · " + L("Svensson: Periodic Recoinage in Medieval Hessen", SVENS)),
 dict(th="gesch", f="2:14", st="g", top=1, a="In Wörgl brachte ein Schwundgeld Anfang der 1930er-Jahre die Wirtschaft in Gang, bis es verboten wurde.",
      s="Belegt: Wörgl gab ab Mitte 1932 Arbeitswertscheine mit 1 % Wertverlust im Monat aus. Während die Arbeitslosigkeit in Österreich 1932–33 um rund 20 % stieg, besserte sich der Arbeitsmarkt in Wörgl merklich. Im September 1933 beendete der Verwaltungsgerichtshof das Geld. Nachahmer gab es in Kirchbichl, Brixlegg, Hopfgarten, Schwaz und Lilienfeld; die Zahl von rund 150 Gemeinden steht in der Quelle nicht ❓.",
      q=L("WU Wien, Institut für Wirtschafts- und Sozialgeschichte", WU)),
 dict(th="gesch", f="2:20", st="g", a="Irving Fisher setzte sich in den USA für Schwundgeld („Stamp Scrip“) ein; Roosevelt folgte dem nicht.",
      s="Fisher schrieb 1933 das Buch „Stamp Scrip“ und warb im Kongress dafür. Ein Gesetzentwurf über eine Milliarde Dollar wurde nie Gesetz. Dass Fisher einen Assistenten nach Wörgl schickte, ist hier nicht geprüft ❓.",
      q=L("NPR, 27.08.2019", NPR)),
 dict(th="gesch", f="0:29", st="t", a="Silvio Gesell war kein Akademiker, sondern Unternehmer; sein Hauptwerk „Die natürliche Wirtschaftsordnung“ erschien 1916.",
      s="Gesell (1862–1930) war Unternehmer in Argentinien und brachte sich Wirtschaft selbst bei; schon 1891 schlug er Geld vor, das regelmäßig Marken braucht. Keynes nannte ihn 1936 einen „seltsamen, zu Unrecht vernachlässigten Propheten“ und hielt die Idee des Schwundgelds für richtig, Teile der Theorie nicht. Das Jahr 1916 ist hier nicht am Original geprüft ❓.",
      q=L("NPR, 27.08.2019", NPR)),
 # Dollar, Fed, Bretton Woods
 dict(th="dollar", f="1:39", st="g", a="Am 23. Dezember 1913 wurde in den USA mit dem Federal Reserve Act die Notenbank Fed geschaffen.",
      s="Stimmt: Präsident Woodrow Wilson unterschrieb das Gesetz am 23.12.1913. Dass „viele schon im Urlaub“ waren [Gastgeber], ist hier nicht geprüft ❓.",
      q=L("Federal Reserve Bank of St. Louis", STL)),
 dict(th="dollar", f="1:46", st="t", top=1, a="[seine Sicht] Die zwölf regionalen Notenbanken der Fed sind ausnahmslos in der Hand privater Bankiers; der Dollar sei eine Privatwährung.",
      s="Die Anteile der zwölf Reserve Banks halten die Mitgliedsbanken; sie wählen sechs der neun Direktoren jeder Reserve Bank. Laut Fed dürfen die Anteile nicht verkauft oder verpfändet werden und geben nicht die Rechte gewöhnlicher Aktien. Der Board of Governors in Washington ist eine unabhängige Regierungsbehörde.",
      q=L("Federal Reserve Bank of St. Louis", STL)),
 dict(th="dollar", f="1:41", st="t", a="Die Bank of England wurde 1694 als private Bank gegründet; wem sie gehört, werde verschwiegen.",
      s="Gegründet 1694 per königlicher Urkunde, die ersten Anteilseigner waren Privatleute. Seit der Verstaatlichung 1946 gehört sie ganz dem britischen Staat; die Anteile hält der Treasury Solicitor für das Finanzministerium. Die genannten Parlamentsprotokolle (1942–1998) wurden nicht geprüft ❓.",
      q=L("Bank of England: Who owns the Bank of England?", BOE_OWN)),
 dict(th="dollar", f="1:43", st="u", top=1, a="[Gastgeber] Präsident Wilson habe bereut: „Ich bin ein höchst unglücklicher Mann. Ich habe unbeabsichtigt mein Land ruiniert.“",
      s="Für diese Sätze wurde keine Quelle gefunden. Teile des übrigen Zitats stammen aus Wilsons Buch „The New Freedom“ (1913, aus Wahlkampfreden 1911/12) und handeln nicht von der Fed. Der Historiker John M. Cooper sieht darin kein Bedauern; der Artikel nennt das Zitat nachträglich zusammengesetzt.",
      q=L("Salon, 21.12.2007", SALON)),
 dict(th="dollar", f="1:32", st="g", a="Der Dollar war im Bretton-Woods-System Mittelpunkt fester Kurse; Präsident Nixon hob die Goldeinlösung auf, 1973 endeten die festen Kurse.",
      s="Stimmt: Der Dollar war an 35 Dollar je Unze Gold gebunden, andere Währungen an den Dollar. Ein Überangebot an Dollar machte ihn überbewertet. Am 15.08.1971 setzte Nixon die Einlösung in Gold aus; im März 1973 gaben sechs EG-Staaten ihre Kurse frei – das Ende der festen Kurse.",
      q=L("US-Außenministerium, Office of the Historian", STATE)),
 # Geldschöpfung und Banken
 dict(th="geld", f="1:54", st="g", top=1, a="Geschäftsbanken verleihen nicht nur Einlagen, sondern schöpfen bei der Kreditvergabe zusätzliches Buch- bzw. Giralgeld.",
      s="So sagen es die Bank of England (2014) und die Bundesbank: Der größte Teil des Geldes entsteht, wenn Banken Kredite vergeben; bei jeder Kreditvergabe wird zusätzliches Buchgeld geschaffen. Banken sind nicht bloß Vermittler von Spargeld.",
      q=L("Bank of England 2014", BOE) + " · " + L("Bundesbank: Fragen zur Geldschöpfung", BBK_FAQ)),
 dict(th="geld", f="2:00", st="t", a="Die Lehrbuch-Theorie vom Geldschöpfungsmultiplikator verschleiert, wie es wirklich abläuft.",
      s="Auch die Bank of England schreibt, Banken „vervielfachen“ Zentralbankgeld nicht einfach zu Krediten. Die Bundesbank: Der im Lehrbuch angenommene Zusammenhang ist in der Praxis „nicht zwingend gegeben“. Das Wort „verschleiert“ ist Senfs Wertung.",
      q=L("Bank of England 2014", BOE) + " · " + L("Bundesbank: Fragen zur Geldschöpfung", BBK_FAQ)),
 dict(th="geld", f="2:33", st="t", top=1, a="Banken schöpfen Geld „aus dem Nichts“ per Tastendruck; begrenzt werde das nur durch Barabhebungen und Zahlungen an andere Banken.",
      s="Den Ablauf per Buchung bestätigen beide Notenbanken. Als Grenze nennen sie aber vor allem die Geldpolitik: Wie viel Geld entsteht, hängt laut Bank of England letztlich von der Zentralbank ab, normalerweise über den Zins. Die Bundesbank nennt Mindestreserve und Offenmarktgeschäfte. Den Ausdruck „aus dem Nichts“ benutzen beide nicht.",
      q=L("Bank of England 2014", BOE) + " · " + L("Bundesbank: Fragen zur Geldschöpfung", BBK_FAQ)),
 dict(th="geld", f="1:59", st="t", a="Die Mindestreserve liegt in Europa bei 1 %, früher waren es etwa 10 %.",
      s="1 % gilt (EZB, Stand 08.11.2023); seit Juli 2023 wird sie mit 0 % verzinst [Ergänzung]. Seit wann 1 % gilt und wie hoch der Satz früher war, steht auf der Seite nicht ❓.",
      q=L("EZB: Mindestreserve", EZB_MR)),
 dict(th="geld", f="1:57", st="g", a="Giralgeld ist juristisch kein gesetzliches Zahlungsmittel, sondern nur ein Anspruch auf Bargeld.",
      s="Nach § 14 Bundesbankgesetz sind Euro-Banknoten das einzige unbeschränkte gesetzliche Zahlungsmittel; darauf geht auch das Bundesverwaltungsgericht 2022 ein.",
      q=L("Bundesverwaltungsgericht, 28.04.2022", BVERWG)),
 dict(th="geld", f="1:57", st="t", a="[Gastgeber] Den Rundfunkbeitrag kann man nicht bar bezahlen.",
      s="Der Hessische Rundfunk ließ nur Lastschrift und Überweisung zu. Das Bundesverwaltungsgericht entschied am 27.04.2022: Der Ausschluss verstößt gegen EU-Recht und Gleichheitssatz, soweit Menschen ohne Girokonto nicht ausgenommen sind; diese dürfen bar zahlen. Für alle anderen bleibt die Regel übergangsweise. Der EuGH hatte 2021 Beschränkungen unter Bedingungen erlaubt.",
      q=L("Bundesverwaltungsgericht, 28.04.2022", BVERWG)),
 dict(th="geld", f="1:08", st="g", a="In der Finanzkrise mussten Banken als „too big to fail“ gerettet werden, und der Staat hatte dafür plötzlich viele Milliarden.",
      s="Die Bundesregierung bezifferte die Kosten der Bankenrettung 2018 auf rund 30 Mrd. Euro: 21 Mrd. Fehlbetrag beim Rettungsfonds SoFFin und 9,3 Mrd. für die IKB. Das Endergebnis stehe erst fest, wenn alle Maßnahmen abgeschlossen sind.",
      q=L("Bundestag, hib 678/2018", HIB)),
 dict(th="geld", f="1:21", st="t", a="[Gastgeber] Eine Konjunkturspritze von 5,3 Mrd. reichte damals für die ganze Wirtschaft.",
      s="Senf ordnet das der Rezession Ende der 1960er-Jahre zu. Laut Bundestag gab es 1967 ein Konjunkturprogramm von 2,5 Mrd. DM und das Stabilitätsgesetz vom 10.05.1967; eine Summe von 5,3 Mrd. nennt die Quelle nicht ❓.",
      q=L("Bundestag, Kalenderblatt Stabilitätsgesetz", BT67)),
 # Politik und Debatte
 dict(th="pol", f="2:07", st="g", a="Das Trennbankengesetz Glass-Steagall von 1933 wurde unter Clinton aufgehoben; 2016 forderten beide US-Parteien die Rückkehr.",
      s="Stimmt: Das Gesetz trennte Geschäfts- und Investmentbanken, 1999 wurde es unter Präsident Clinton durch den Gramm-Leach-Bliley Act weitgehend aufgehoben. Die Wahlprogramme von Demokraten und Republikanern 2016 forderten eine Neuauflage.",
      q=L("Brookings, 24.07.2016", BROOK)),
 dict(th="pol", f="2:37", st="g", a="Alfred Herrhausen hatte die Schuldenkrise der armen Länder verstanden und einen Schuldenerlass angeregt; das Attentat auf ihn wurde nie aufgeklärt.",
      s="Belegt: Herrhausen schlug in der zweiten Hälfte der 1980er-Jahre vor, armen Ländern Schulden teilweise zu erlassen. Er wurde am 30.11.1989 in Bad Homburg ermordet; die RAF bekannte sich, die Täter sind bis heute nicht ermittelt.",
      q=L("bpb, 26.11.2019", BPB_H)),
 dict(th="pol", f="2:03", st="t", a="[Gastgeber] Das Kanzleramt gab für den Chef der Deutschen Bank ein Essen für 60.000 Euro.",
      s="Das Essen gab es: im April 2008 zum 60. Geburtstag von Josef Ackermann im Kanzleramt. Die Gästeliste musste das Kanzleramt nach einem Urteil des Verwaltungsgerichts Berlin vom 07.04.2011 herausgeben. Die Kosten stehen in der Quelle nicht; die 60.000 Euro bleiben offen ❓.",
      q=L("LTO, 07.04.2011", LTO)),
 # Alternativen
 dict(th="alt", f="2:54", st="g", a="In der Schweiz gibt es die Vollgeld-Initiative: Geld soll nur noch eine öffentliche Stelle schöpfen.",
      s="Die Initiative wollte die Geldschöpfung allein der Schweizerischen Nationalbank geben. Bei der Abstimmung am 10.06.2018 [Ergänzung, nach dem Gespräch] lehnten 75,7 % ab, kein Kanton stimmte zu. Bundesrat und Nationalbank nannten den Umbau weitgehend und unerprobt.",
      q=L("Swissvotes, Kurzbeschreibung Vorlage 618", SWISS)),
]
_RF = ["zins", "gesch", "dollar", "geld", "pol", "alt"]
def _m(f): h, m = f.split(":"); return int(h) * 60 + int(m)
P.sort(key=lambda p: (_RF.index(p["th"]), _m(p["f"])))
zaehl = lambda th: {k: sum(1 for p in P if p["th"] == th and p["st"] == k) for k in "gtuo"}
STN = {k: sum(1 for p in P if p["st"] == k) for k in "gtuo"}
ABG = "{{a:kenfm-" + K + "abgleich|Abgleich}}"

# ---------- Diagramme ----------
zinseszins = {"typ": "groessen", "log": True, "titel": "📈 1 Euro bei 5 % Zinseszins", "einheit": "Euro",
    "zeilen": [
     {"n": "nach 15 Jahren laut Senf", "w": 2, "wt": "2", "art": "a"},
     {"n": "nach 15 Jahren, nachgerechnet", "w": 2.08, "wt": "2,08", "art": "b"},
     {"n": "nach 30 Jahren laut Senf", "w": 4, "wt": "4", "art": "a"},
     {"n": "nach 30 Jahren, nachgerechnet", "w": 4.32, "wt": "4,32", "art": "b"},
     {"n": "nach 60 Jahren, nachgerechnet", "w": 18.68, "wt": "18,68", "art": "b"},
     {"n": "nach 120 Jahren, nachgerechnet", "w": 348.9, "wt": "348,9", "art": "b"},
     {"n": "Ende seiner Zahlenreihe (12 Verdopplungen)", "w": 4096, "wt": "4.096", "art": "a", "u": "bei 5 % nach rund 170 Jahren [Nachrechnung]"}],
    "quelle": "Zahlen im Gespräch [0:33–0:35]; Nachrechnung: 1,05 hoch Jahre [Ergänzung]",
    "hinweis": "Logarithmische Achse. Die nachgerechneten Werte sind reine Rechnung, keine Daten über die Wirklichkeit: Sie setzen voraus, dass alle Zinsen immer wieder angelegt werden und der Zins gleich bleibt."}
zinsquote = {"typ": "groessen", "titel": "🏛️ Zinsen in % der Steuereinnahmen", "einheit": "%",
    "zeilen": [
     {"n": "„knapp 50 %“ laut Gastgeber", "w": 50, "wt": "knapp 50", "art": "a"},
     {"n": "Bund 2021", "w": 1.3, "wt": "1,3", "art": "b"},
     {"n": "Bund 2023", "w": 9.1, "wt": "9,1", "art": "b", "u": "das IW nannte im Oktober 2023 vorläufig 11,1 %"},
     {"n": "Bund 2024", "w": 9.1, "wt": "9,1", "art": "b"},
     {"n": "Bund, Planung bis 2028", "w": 10.7, "wt": "10,7", "art": "b", "u": "Erwartung im Finanzplanungszeitraum"}],
    "quelle": L("IW-Kurzbericht 75/2023", IW) + " · " + L("Deutsches Steuerzahlerinstitut 2025, nach Stabilitätsrat", DSI),
    "hinweis": "Zins-Steuer-Quote des Bundes. Der Wert für 2016, das Jahr der Aufnahme, wurde nicht abgerufen ❓."}
zinsanteil = {"typ": "groessen", "titel": "🛒 Zinsanteil in den Preisen", "einheit": "%",
    "zeilen": [
     {"n": "Senf nach Creutz: im Durchschnitt", "w": 40, "wt": "an die 40", "art": "a"},
     {"n": "Senf nach Creutz: Wohnung", "w": 70, "wt": "bis 70", "art": "a"},
     {"n": "Creutz, 1996, mit Eigenkapital-Verzinsung", "w": 38, "wt": "38", "art": "b", "u": "Anteil an den Ausgaben der Haushalte; eigene Überschlagsrechnung"},
     {"n": "Creutz, 1996, nur Zinsen auf Schulden", "w": 23, "wt": "23", "art": "b"},
     {"n": "Creutz, 1990, nur Zinsen auf Schulden", "w": 20, "wt": "20", "art": "b", "u": "früheres Bundesgebiet"}],
    "quelle": L("Creutz: Der Zinsanteil in den Preisen", CREUTZ),
    "hinweis": "Auch die farbigen Balken sind Schätzungen von Creutz selbst, keine amtlichen Daten; eine amtliche Statistik zum Zinsanteil in Preisen wurde nicht gefunden ❓."}
schwund = {"typ": "groessen", "titel": "🪙 Wertverlust gehaltenen Geldes", "einheit": "% je Umtausch bzw. Jahr",
    "zeilen": [
     {"n": "Münzverruf laut Senf („Schlagschatz“)", "w": 20, "wt": "etwa 20", "art": "a"},
     {"n": "Münzverruf, meist einmal im Jahr", "w": 25, "wt": "25", "art": "b", "u": "so meist angesetzt, nach späteren Quellen (Bundesbank)"},
     {"n": "Wörgl 1932–33: 1 % im Monat", "w": 12, "wt": "12", "art": "b", "u": "aufs Jahr gerechnet [Ergänzung]"}],
    "quelle": L("Bundesbank: Brakteaten der Stauferzeit", BBK_BRAK) + " · " + L("WU Wien", WU),
    "hinweis": "Beim Münzverruf ging der Abschlag an den Landesherrn; in Wörgl musste man Marken kaufen und aufkleben."}
rettung = {"typ": "balken", "titel": "🏦 Kosten der Bankenrettung (Bund, Stand 2018)", "einheit": "Mrd. Euro", "dez": 1,
    "zeilen": [["Fehlbetrag Rettungsfonds SoFFin", 21], ["Stützung der IKB", 9.3], ["zusammen, rund", 30]],
    "quelle": L("Bundestag, hib 678/2018, Antwort der Bundesregierung (Drucksache 19/4243)", HIB),
    "hinweis": "Laut Bundesregierung kein Endergebnis: Maßnahmen für Commerzbank, Hypo Real Estate und frühere WestLB waren 2018 noch nicht abgeschlossen. Im Gespräch wird keine Summe genannt."}
vollgeld = {"typ": "balken", "titel": "🗳 Vollgeld-Initiative, Schweiz 10.06.2018", "einheit": "%", "dez": 1,
    "zeilen": [["Nein", 75.7], ["Ja", 24.3], ["Stimmbeteiligung", 34.6]],
    "quelle": L("Swissvotes, Vorlage 618", SWISS),
    "hinweis": "Die Abstimmung fand nach dem Gespräch statt [Ergänzung]; Ja-Anteil aus 100 % minus Nein-Anteil berechnet."}
schulden = {"typ": "kurs", "id": "kenfm-senf-schulden", "titel": "📈 Staatsschulden Deutschlands (Mrd. Euro)",
    "reihen": [{"name": "Schuldenstand des Staates (Maastricht)", "kurz": "Mrd. €", "einheit": "Mrd. Euro", "dez": 0, "hoeherGut": False,
                "punkte": [[2019, 2076], [2020, 2348], [2021, 2502], [2022, 2569], [2023, 2631], [2024, 2694], [2025, 2838]]}],
    "hoeherGut": False, "vergleich": False,
    "quelle": L("Deutsche Bundesbank, Pressemitteilung „Deutsche Staatsschulden“, 31.03.2026", BBK_ST) + " – abgerufen 03.12.2026",
    "hinweis": "Bezug zum Gespräch [0:40]: Der Schuldenberg sei immer weiter gestiegen. In % der Wirtschaftsleistung: 58,7 (2019), 68,0 (2020), 63,5 (2025). Laut der Vorjahresmeldung lag der Stand 2017 bei 2.133 und 2018 bei 2.086 Mrd. Euro – also höher als 2019."}

# ---------- Reiter 2: Gespräch (zuerst, damit die Minuten je Thema feststehen) ----------
TH = [{"k": "bio", "n": "Werdegang und Lehre"}, {"k": "zins", "n": "Zins und Zinseszins"}, {"k": "gesch", "n": "Geld in der Geschichte"},
      {"k": "dollar", "n": "Dollar, Fed, Bretton Woods"}, {"k": "geld", "n": "Geldschöpfung und Banken"}, {"k": "pol", "n": "Politik und Debatte"},
      {"k": "alt", "n": "Alternativen"}, {"k": "r", "n": "Einstieg und Schluss"}]

def A(titel, von, bis, th, liste, dazu=None):
    liste = [re.sub(r"\s*\[\d:\d\d(?:–\d:\d\d)?\](?=[.!?]?$)", "", liste[0])] + liste[1:]
    b = {"typ": "abschnitt", "titel": "%s [%s–%s]" % (titel, von, bis), "th": th, "liste": liste}
    if dazu: b["dazu"] = dazu
    return b

AB = [
 A("🎬 Begrüßung im Wohnzimmer", "0:00", "0:03", "r", [
    "Ken Jebsen besucht Bernd Senf zu Hause; Thema ist das Geld – wie es funktioniert, was es in der Gesellschaft bewirkt und ob es Auswege gibt.",
    "📌 Der Gastgeber nennt das Geldsystem gleich zu Beginn „zerstörerisch“ und grundlegende Veränderungen „notwendig“ [Gastgeber] [0:00].",
    "📌 Senf war von 1973 bis 2009 Professor für Volkswirtschaftslehre an der Fachhochschule für Wirtschaft (FHW) Berlin [seine Angabe] [0:01].",
    "📚 [Ergänzung] Das Format nennt Jebsen „Erstkontakt“: Am Anfang steht die Lebensgeschichte des Gastes."]),
 A("🎓 Von der Physik zur Volkswirtschaft", "0:03", "0:09", "bio", [
    "Senf begann in Bonn ein Physikstudium und brach es nach einem halben Semester ab, weil der Stoff kaum erklärt worden sei [0:01–0:02].",
    "📌 Ein braun gebrannter Kommilitone bei der Musterung überzeugte ihn, zur Volkswirtschaft zu wechseln – das Fach von Vater, Bruder und Schwager [0:03–0:04].",
    "📌 Auch dort sei vieles abstrakt und realitätsfern gelehrt worden; erst ein Repetitor in Köln (Name ❓ [unklar], im Transkript „Albert Schibler“) habe ihm die Zusammenhänge klar gemacht [0:05–0:06].",
    "📌 Er schloss als Bester seines Jahrgangs ab [seine Angabe] und ging im Herbst 1967 als Assistent nach Berlin – auch, um nicht zur Bundeswehr zu müssen [0:07–0:08].",
    "📌 Sein Vater hatte zwei Kriege erlebt und von der Hyperinflation der 1920er-Jahre erzählt [0:08]."]),
 A("✊ Studentenbewegung und der frühe Marx", "0:09", "0:14", "bio", [
    "In der Studentenbewegung hörte Senf erstmals Kapitalismuskritik; statt die Studenten von oben herab zu belehren, ließ er sich auf die Diskussionen ein [0:09–0:12].",
    "📌 Verständlich zu lehren sei aus seiner eigenen Erfahrung „fast so etwas wie eine Lebensaufgabe“ geworden [0:10].",
    "📌 Über Erich Fromms „Das Menschenbild bei Marx“ stieß er auf die Pariser Manuskripte und das Thema Entfremdung [0:13].",
    "💬 Karl Marx sei für ihn vorher „der Inbegriff des Teufels“ gewesen. [0:13]"]),
 A("🧮 Was die Lehrbücher ausblenden", "0:14", "0:21", "bio", [
    "Der Gastgeber fragt nach der unsichtbaren Struktur hinter Ereignissen wie Staatspleiten und Entlassungen [0:14].",
    "📌 In der neoklassischen Theorie komme der Mensch nicht vor, nur Haushalte und Unternehmen; der „Homo oeconomicus“ sei voll informiert und rational [0:16–0:17].",
    "📌 Geld gelte dort als neutral, als „Schleier“ über der Wirtschaft; Störungen entstünden nur durch Eingriffe, etwa Gewerkschaften [seine Wiedergabe] [0:19–0:20].",
    "📌 Gegenfrage des Gastgebers: Ob die Ökonomie nicht einfach die Natur kopiere? Senf: Das sei eine Deutung; die Natur wirtschafte so nicht [0:20–0:21]."]),
 A("📚 Das „Kapital“ auf Skiathos", "0:21", "0:27", "bio", [
    "Seine Zweifel am Zins kamen spät; zuerst arbeitete er sich auf der griechischen Insel Skiathos durch die drei Bände von Marx’ „Kapital“ [0:22–0:23].",
    "📌 Daraus wurde eine zweibändige Einführung, „Politische Ökonomie des Kapitalismus“ [0:24].",
    "📌 Drei Ebenen: Was einem Unternehmen Gewinn bringt, muss gesamtwirtschaftlich und gesellschaftlich – Umwelt, Gesundheit, Bildung – nichts Gutes bringen [0:25].",
    "📌 Der Gastgeber vergleicht das mit einem Augenarzt, den der Rest des Patienten nicht kümmert [0:26].",
    "📌 Die neoklassische Theorie sei die Grundlage von Neoliberalismus und Globalisierung [seine Sicht] [0:26]."]),
 A("🌾 Assistent bei einem „Weisen“, erste Spur zu Gesell", "0:27", "0:32", "zins", [
    "In Berlin war Senf Assistent bei Professor Kurt Schmidt, nach seinen Worten einer der „fünf Weisen“ des Sachverständigenrats; eine Karriere in höheren Etagen wäre möglich gewesen [0:27–0:28]. ❓ Die Mitgliedschaft ist hier nicht geprüft.",
    "📌 Silvio Gesell kam aus der Unternehmenspraxis; er fragte, woher Konjunkturschwankungen kommen, und stieß auf Zins und Geld [0:28–0:30].",
    "📌 Sein Hauptwerk „Die natürliche Wirtschaftsordnung“ nennt Senf mit 1916 [0:29].",
    "📌 Marxisten sähen den Zins als Nebengleis, weil der Hauptkonflikt in der Produktion liege; Senf hält beides für wichtig [0:30–0:32].",
    "🔗 Was über Gesell belegt ist: " + ABG + "."]),
 A("📈 Die Zinseszins-Kurve", "0:32", "0:38", "zins", [
    "Senf malt mit den Händen eine Kurve: 1 Euro bei 5 % verdoppelt sich in knapp 15 Jahren, dann 4, 8, 16 … bis 4.096 [0:33–0:35].",
    "📌 Ein, zwei Generationen lang wirke alles normal; ab dem Sprung von 32 auf 64 gehe die Kurve „durch die Decke“ [0:35–0:36].",
    "💬 „Das sind kosmische Bewegungen, die sich da abspielen.“ [0:35]",
    "📌 Wer Zinsen bekommt, zahle sie über höhere Preise und Steuern oft an anderer Stelle mit [seine Sicht] [0:36].",
    "🔗 Die Rechnung stimmt (Verdopplung nach 14,2 Jahren) – " + ABG + "."],
    dazu=[zinseszins]),
 A("🧾 Wer die Zinsen bezahlt", "0:38", "0:42", "zins", [
    "Den Zinserträgen stünden spiegelbildlich Zinslasten der Schuldner gegenüber: Haushalte („Häuslebauer“), Unternehmen, Staaten [0:37–0:39].",
    "📌 Staaten gerieten unter Schuldendruck; gekürzt werde bei Sozialem, gespart werde in Wahrheit durch Kürzen [0:39–0:41].",
    "📌 Der Schuldenberg der Bundesrepublik sei über Jahrzehnte gestiegen, gleich welche Regierung [0:40].",
    "💬 „Der Zins ist der Krebs des sozialen Organismus.“ [seine Sicht] [0:41]",
    "🔗 Verlauf der Staatsschulden: Kurs-Diagramm im " + ABG + "."]),
 A("⚔️ Führt das zum Krieg?", "0:42", "0:45", "zins", [
    "Der Gastgeber: Am Ende stehe „immer ein Krieg“ [Gastgeber] [0:42].",
    "📌 Senf widerspricht teilweise: Es gebe eine Tendenz, aber keinen Zwang – sonst entmutige man Menschen, sich zu engagieren [0:42].",
    "📌 Bücher von Senf: „Der Tanz um den Gewinn“, „Die blinden Flecken der Ökonomie“, „Der Nebel um das Geld“ (laut Gastgeber 1996) [0:42–0:43].",
    "📌 Der Gastgeber zitiert Gesell: Bleibe die Zinswirtschaft, werde es keine 25 Jahre bis zum nächsten Krieg dauern; er habe sich „um 10 Jahre vertan“ [Gastgeber] [0:43–0:44]. ❓ Wortlaut nicht am Original geprüft.",
    "📌 Der Gastgeber: Bei ausgeglichenem Haushalt gingen knapp 50 % der Steuergelder für Zinsen weg [Gastgeber] [0:45].",
    "🔗 Für den Bund lag der Anteil 2023 bei 9,1 % – " + ABG + "."],
    dazu=[zinsquote]),
 A("🌾 Josef in Ägypten", "0:45", "0:54", "gesch", [
    "Warum über Geld so wenig gesprochen werde? Senf spricht von „kollektiver Verdrängung“ und geht 3.500 Jahre zurück [0:45].",
    "📌 Josef deutet dem Pharao sieben fette und sieben magere Jahre und lässt in den guten Jahren Getreide einlagern [0:46–0:48].",
    "📌 In der Not verkauft der Pharao Getreide – erst gegen Gold, dann gegen Vieh, dann gegen Boden; am Ende werden die Bauern leibeigen [seine Erzählung] [0:49–0:51].",
    "📌 Das Grundmuster: Kreditbedarf, Verschuldung, Enteignung; ob Geschichte oder Gleichnis, sei unwichtig [0:51–0:52].",
    "🔗 Im Bibeltext ist von Geld die Rede, nicht von Gold, und von Kauf statt Kredit – " + ABG + "."]),
 A("🏛️ Rom und die Bauernbefreiung", "0:54", "0:57", "gesch", [
    "Variationen desselben Musters: Nach einer Landverteilung im frühen Rom hätten Missernten zu Krediten, Pfändung und neuen Großgrundbesitzern geführt [seine Darstellung] [0:53–0:55]. ❓ nicht geprüft",
    "📌 Bei der Bauernbefreiung mussten sich Bauern auf Kredit freikaufen und verloren oft ihr Land; Senf verweist auf Marx, „Kapital“, Band 1, Kapitel 24 [0:55–0:56].",
    "📌 In England sei das Land danach für Schafzucht genutzt und die Bauern vertrieben worden [0:57].",
    "📌 Der Gastgeber zieht die Linie zu verschuldeten afrikanischen Staaten, IWF, Weltbank und „Landgrabbing“ [Gastgeber] [0:57]."]),
 A("🪙 Das „blühende Hochmittelalter“", "0:57", "1:05", "gesch", [
    "Von etwa 1050 bis 1350 habe es in Mitteleuropa rund 300 Jahre Blüte gegeben – davon habe er in Schule und Studium nichts erfahren [0:57–0:59].",
    "📌 Erklärung nach Gesell und Karl Walker („Das Geld in der Geschichte“): Die Münzen waren dünnes Blech, niemand wollte sie horten [0:59–1:01].",
    "📌 Die Münzherren zogen sie in unregelmäßigen Abständen ein und gaben neue mit Abschlag aus, etwa 20 % „Schlagschatz“ [1:01–1:03].",
    "📌 Dadurch sei das Geld schnell umgelaufen, Zins habe keine Rolle gespielt, und Städte und Bauten seien finanzierbar gewesen [seine Sicht] [1:03–1:05].",
    "📚 [Ergänzung] Die Münzsammlung der Bundesbank sieht die Verrufungen eher als Belastung für den Handel; Einzelheiten im " + ABG + "."],
    dazu=[schwund]),
 A("💥 Der „programmierte Crash“ und die Bankenrettung", "1:05", "1:10", "geld", [
    "Im Zinssystem wüchsen Geldvermögen und Schulden auseinander, bis sich die Spannung durch Abschreibungen und Pleiten entlade [seine Sicht] [1:05–1:07].",
    "📌 In der Finanzkrise hieß es „too big to fail“; der Staat habe plötzlich Milliarden gehabt, die für Soziales angeblich fehlten [1:07–1:08].",
    "📌 Woher kommt Geld? So wenig wie früher über die Babys werde darüber offen geredet – „Klapperstorch-Niveau“ [1:08–1:09].",
    "📌 Die Unabhängigkeit der Zentralbanken sei „wie ein Dogma“ gelehrt worden; seit dem Ende der Goldwährung komme Geld „aus dem Nichts“ [seine Sicht] [1:09–1:10].",
    "🔗 Der Bund bezifferte die Kosten der Bankenrettung 2018 auf rund 30 Mrd. Euro – " + ABG + "."],
    dazu=[rettung]),
 A("🌡️ Die Zentralbank als Thermostat", "1:10", "1:16", "geld", [
    "Die Zentralbank steuere nach dem Preisniveau wie ein Thermostat die Raumtemperatur – das klappe nur, wenn das Geld fließt [1:10–1:12].",
    "📌 Viel Geld fließe an die Finanzmärkte, wo Aktien immer wieder den Besitzer wechseln; das treibe Kurse, nicht die Realwirtschaft [1:12–1:15].",
    "📌 Über den DAX werde berichtet wie über ein Pferderennen [1:14].",
    "📌 Der Gastgeber: Von 100 Euro kämen nur 4 in der Realwirtschaft an [Gastgeber] [1:15]. ❓ Herkunft der Zahl nicht genannt, nicht geprüft."]),
 A("📉 1929 und die Konjunkturspritze", "1:16", "1:21", "geld", [
    "Auch dem Börsenkrach 1929 sei eine Überspekulation vorausgegangen, gefüttert von der US-Notenbank und der Geldschöpfung privater Banken [seine Sicht] [1:16–1:17].",
    "📌 Er empfiehlt einen Spielfilm darüber mit Curd Jürgens, nach seiner Erinnerung von 1968 [1:16]. ❓ Titel nicht genannt.",
    "📌 Der Gastgeber nennt 5,3 Mrd. als Konjunkturspritze; Senf ordnet sie der ersten Rezession Ende der 1960er-Jahre zu [1:17–1:20].",
    "📌 Damals endete der Ordoliberalismus; der Staat sollte nach Keynes die Nachfrage stützen [1:19–1:20].",
    "🔗 1967: Konjunkturprogramm über 2,5 Mrd. DM und Stabilitätsgesetz – " + ABG + "."]),
 A("🕳️ Keynes, Gruben und Bretton Woods", "1:21", "1:27", "dollar", [
    "Keynes habe sinngemäß gesagt, sogar Gruben ausheben und wieder zuschütten lassen steigere den Wohlstand – für Senf ein Zeichen, dass Ökonomie Theorie ist und keine Naturwissenschaft [1:21–1:23].",
    "📌 Keynes’ Buch erschien 1936; ein anderer Ökonom (John Hicks) habe es in Grafiken und Formeln gepackt, die Keynes so nicht verwendet habe [1:24].",
    "📌 Der Gastgeber: 5,3 Mrd. reichten damals – heute bekomme man dafür „nicht einmal einen Flughafen in Berlin“ fertig [Gastgeber] [1:25].",
    "📌 Der Gastgeber: Die Idee einer Weltwährung habe man den Nationalsozialisten abgeschaut (er nennt Hjalmar Schacht); Keynes habe eine Kunstwährung gewollt [Gastgeber] [1:25–1:26]. ❓ nicht geprüft",
    "📌 Senf wurde laut Gastgeber 1944 geboren, im Jahr von Bretton Woods [1:26]."]),
 A("💵 Feste Kurse, Dollarflut, „Nix gibt’s“", "1:27", "1:33", "dollar", [
    "Im Bretton-Woods-System war der Dollar die Drehscheibe; feste Kurse galten bis 1973 [1:27–1:28].",
    "📌 Hätten die USA viele Dollar in Umlauf gebracht, hätte der Dollar an Wert verlieren müssen; die festen Kurse verhinderten das [1:28–1:29].",
    "📌 Die Bundesbank habe überschüssige Dollar zum festen Kurs annehmen müssen; mit den D-Mark hätten Amerikaner in Deutschland „zum halben Preis“ eingekauft [seine Sicht] [1:29–1:30]. ❓ nicht geprüft",
    "📌 Der Gastgeber nennt das „Falschgeld“ [Gastgeber] [1:30].",
    "📌 Frankreich unter de Gaulle verlangte Gold für Dollar; Nixon hob die Goldeinlösung auf – „Nix gibt’s“ [1:31–1:32].",
    "🔗 15.08.1971 und März 1973 sind belegt – " + ABG + "."]),
 A("🚪 Rauswurf an der TU, Professur an der FHW", "1:33", "1:39", "bio", [
    "Hinter der Verschleierung sieht Senf ein Herrschaftssystem; die Rolle des Dollars habe ihn als früheren Bewunderer der USA erschüttert [1:33–1:34].",
    "📌 Mit Dieter Timmermann schrieb er ein dreibändiges Lehrbuch, „Denken in gesamtwirtschaftlichen Zusammenhängen“ [1:35].",
    "📌 Beide bekamen keine Vertragsverlängerung an der TU; für ihn endete sie am 31.12.1972 [seine Schilderung] [1:35–1:37].",
    "📌 Die Doktorarbeit reichte er an der FU ein, danach wurde er Professor an der neuen FHW; sie heißt seit 2009 Hochschule für Wirtschaft und Recht [1:37–1:38].",
    "💬 Kritisches Denken anzuregen sei ihm „nicht gedankt worden. Es ist bestraft worden.“ [1:38]"]),
 A("🏦 23. Dezember 1913 und die „Herren der Geldschöpfung“", "1:39", "1:44", "dollar", [
    "Am 23.12.1913 wurde die US-Notenbank Fed geschaffen; der Gastgeber: Viele Abgeordnete seien schon im Urlaub gewesen [1:39].",
    "📌 Senf verweist auf das Video „The Money Masters“ von Bill Still und seinen eigenen Text „Die Herren der Geldschöpfung“ [1:40].",
    "📌 Die Bank of England sei 1694 als private Bank gegründet worden; britische Abgeordnete hätten zwischen 1942 und 1998 vergeblich nach den Eigentümern gefragt [seine Angabe] [1:41–1:42].",
    "📌 Der Gastgeber liest ein Zitat vor, in dem Präsident Wilson bereut, sein Land ruiniert zu haben [Gastgeber] [1:43].",
    "🔗 Für die Kernsätze dieses Zitats wurde keine Quelle gefunden – " + ABG + "."]),
 A("🦅 Wem gehört die Fed?", "1:44", "1:47", "dollar", [
    "Senf zeigt „Der Tanz um den Gewinn“ mit dem Kapitel „Kontroversen um das Geld“ [1:44].",
    "📌 Ron Paul habe 2006 im Kongress über „Das Ende der Dollar-Hegemonie“ gesprochen – „vor 10 Jahren“ [1:45].",
    "📌 Die zwölf regionalen Feds seien „ausnahmslos“ in der Hand privater Bankiers; der Dollar sei eine Privatwährung, die zur Weltwährung erklärt wurde [seine Sicht] [1:46].",
    "📌 Der Gastgeber: Nach 1973 sei der Dollar ans Öl gebunden worden; wer ausschere, werde gestürzt – er nennt drei Staatschefs [Gastgeber] [1:47]. ❓ nicht geprüft",
    "🔗 Wer die Anteile der Reserve Banks hält und was sie bedeuten: " + ABG + "."]),
 A("🏷️ Der Antisemitismus-Vorwurf", "1:47", "1:53", "pol", [
    "Wer das Geldsystem kritisiere, riskiere den Stempel „Verschwörungstheorie“ oder „Antisemitismus“ [1:47].",
    "📌 Nach Senfs Schilderung warf ihm ein Kritiker in einer Schrift über „Die blinden Flecken der Ökonomie“ einen verschlüsselten Antisemitismus vor; der Taschenbuchverlag dtv habe das Buch danach nicht neu aufgelegt [seine Schilderung] [1:48–1:50]. ❓ nicht geprüft",
    "📌 Zuvor habe es um Seminare zu Gesell bei der Hans-Böckler-Stiftung einen ähnlichen Streit gegeben [1:50].",
    "📌 Der Gastgeber: Wer nach den Regeln spiele, bereichere sich zwangsläufig – gleich welcher Herkunft [Gastgeber] [1:51].",
    "📌 Senf: „Konfliktverdrängung und Systemerstarrung“ – grundlegende Konflikte würden kollektiv verdrängt [1:52]."]),
 A("⌨️ Geldschöpfung der Geschäftsbanken", "1:53", "1:58", "geld", [
    "Ein Frankfurter Wirtschaftsjurist (im Gespräch: Hans Scharpf) sei bei Occupy Frankfurt auf die Geldschöpfung der Banken gestoßen [1:53].",
    "📌 Die meisten glaubten, Banken verliehen nur Einlagen; tatsächlich schöpften sie darüber hinaus Buch- bzw. Giralgeld [1:54–1:55].",
    "📌 Einzelne Bankangestellte oder Manager wolle er dafür nicht verantwortlich machen – es gehe um Strukturen [1:56].",
    "📌 Giralgeld sei juristisch kein gesetzliches Zahlungsmittel, wirke aber wie Geld [1:56–1:57].",
    "📌 Der Gastgeber: Den Rundfunkbeitrag könne man nicht bar zahlen – ein Widerspruch [Gastgeber] [1:57].",
    "🔗 Was Bank of England und Bundesbank zur Geldschöpfung sagen: " + ABG + "."]),
 A("✖️ Der Multiplikator und die Mindestreserve", "1:58", "2:02", "geld", [
    "Lehrbücher erklärten Geldschöpfung mit dem Multiplikator: Einzahlung, Mindestreserve, Weiterverleihen, aufsummiert bis ins Unendliche [1:58–1:59].",
    "📌 Die Mindestreserve liege bei 1 %, früher bei etwa 10 % [1:59].",
    "📌 So werde verschleiert, dass Geld über die Einlagen hinaus entsteht [seine Sicht] [2:00].",
    "📌 Der Gastgeber: Banken gingen mit selbst geschöpftem Geld einkaufen und zahlten sich Boni – „Betrug im ganz großen Stil“ [Gastgeber] [2:00–2:01].",
    "🔗 Auch die Bundesbank hält den Lehrbuch-Zusammenhang für nicht zwingend – " + ABG + "."]),
 A("🏠 Enteignung, Kanzleramt, Eurokritik", "2:02", "2:07", "pol", [
    "Wieder das Muster Kreditbedarf, Verschuldung, Enteignung: Wer nicht zahlt, verliert das Haus [2:02].",
    "📌 Der Gastgeber: Das Kanzleramt habe für den Chef der Deutschen Bank ein Essen für 60.000 Euro gegeben [Gastgeber] [2:03].",
    "📌 Senf vermutet, kaum ein Finanzminister durchschaue die Giralgeldschöpfung [seine Vermutung] [2:04].",
    "📌 Der FDP-Abgeordnete Frank Schäffler habe Fragen des Geldsystems in seiner Partei zur Abstimmung gebracht und sei an den Rand gedrängt worden [seine Sicht] [2:04].",
    "📌 Die AfD sei mit Eurokritik angetreten; das Buch „Die Euro-Illusion“ und die Klage mehrerer Professoren vor dem Bundesverfassungsgericht nennt Senf berechtigt; heute spiele das Geldsystem dort keine Rolle mehr [seine Sicht] [2:05–2:07].",
    "🔗 Das Essen gab es 2008; die Kosten blieben offen – " + ABG + "."]),
 A("🎰 Trennbanken und „systemrelevante Spieler“", "2:07", "2:12", "pol", [
    "Das Glass-Steagall-Gesetz von 1933 trennte Banken und Spekulation; unter Clinton wurde es aufgehoben [2:07].",
    "📌 Der Gastgeber vergleicht gerettete Banken mit Lottospielern, die ihren Einsatz zurückverlangen; Geld sei nicht weg, nur bei anderen [Gastgeber] [2:08].",
    "📌 Der Gastgeber: Regierungen würden von Goldman Sachs „gestellt“ [Gastgeber] [2:09]. ❓ nicht geprüft",
    "📌 Warum kein Sturm auf die Banken? Senf: eine Frage der Mentalität, in Deutschland besonders schwierig [2:09].",
    "📌 Der Frankfurter Jurist habe von seiner Bank Auskunft verlangt, wie sein Kredit finanziert wurde; ein US-Gericht habe vor Jahrzehnten Forderungen aus „geschöpftem“ Geld verneint [seine Angabe] [2:10–2:11]. ❓ Urteil nicht geprüft",
    "📌 Der Gastgeber zitiert Franz Hörmann: Banken verdienten an Pleiten [Gastgeber] [2:12]."]),
 A("🏔️ Das Wunder von Wörgl", "2:12", "2:17", "gesch", [
    "Die Blüte des Hochmittelalters sei geendet, als massive Goldmünzen gehortet werden konnten [seine Sicht] [2:13].",
    "📌 Anfang der 1930er-Jahre gab die Tiroler Gemeinde Wörgl unter Bürgermeister Unterguggenberger eigenes Geld aus [2:14–2:15].",
    "📌 Wer es hielt, musste jeden Monat eine Marke kaufen und aufkleben – wie eine Parkgebühr für Geld, das nicht umläuft [2:15–2:16].",
    "📌 Der Gastgeber war selbst in Wörgl: Es seien sogar eine Skisprungschanze und Brücken gebaut worden [Gastgeber] [2:16].",
    "🔗 Die Wörgler Zahlen und das Ende 1933: " + ABG + "."]),
 A("📮 Verbot, Daladier und Irving Fisher", "2:17", "2:22", "gesch", [
    "Die Nationalbank habe Wörgl verbieten lassen; rund 150 andere Gemeinden hätten nachziehen wollen [2:17–2:22].",
    "📌 Auch die Deutsche Reichsbank sei nicht unbedingt „deutsch“ gewesen; es lohne zu fragen, in wessen Hand Zentralbanken sind [seine Sicht] [2:17–2:18].",
    "📌 Der französische Ministerpräsident Daladier habe Wörgl vor der Nationalversammlung gelobt [seine Angabe] [2:19]. ❓ nicht geprüft",
    "📌 Irving Fisher, Autor von „100% Money“, habe sich für „Stamp Scrip“ eingesetzt; Roosevelt folgte anderen Beratern [2:19–2:21].",
    "🔗 Fishers Buch und der Gesetzentwurf im Kongress: " + ABG + "."]),
 A("🛟 Regionalgeld als Rettungsboot", "2:22", "2:29", "alt", [
    "Vollgeld und Regionalwährungen solle man erst in kleinen, überschaubaren Einheiten ausprobieren [2:22–2:23].",
    "📌 Regionalgelder würden wie Rettungsboote gefragter, je mehr der große Dampfer Schlagseite bekomme [2:24].",
    "📌 Keine Untergangsprognose: Er weise auf Gefahren hin, um zu „rütteln“, nicht um zu sagen, die Welt gehe unter [2:25].",
    "📌 Christian Gelleri (Chiemgauer) habe eine Parallelwährung für Griechenland vorgeschlagen: „Umlaufantrieb plus Ausstiegsbremse“ [2:26–2:28].",
    "📌 Auch Yanis Varoufakis habe Alternativen prüfen lassen [2:28]."]),
 A("🏛️ Die „Monetative“", "2:29", "2:32", "alt", [
    "Den Begriff „Monetative“ habe er geprägt [seine Angabe] [2:29].",
    "📌 Wer dem Staat Aufgaben beim Geld geben wolle, höre reflexhaft, der Staat könne nicht mit Geld umgehen [2:29–2:30].",
    "📌 Niemand frage, ob Zentralbanken auch von der Finanzwelt unabhängig seien [2:31].",
    "📌 Die Giralgeldschöpfung gehöre den Geschäftsbanken aus der Hand genommen; sie verstärke Booms und Abstürze „wie manisch-depressiv“ [seine Sicht] [2:31–2:32]."]),
 A("⌨️ Geld per Tastendruck", "2:32", "2:36", "geld", [
    "Der Kunde bekommt einen Kredit gutgeschrieben – dafür brauche die Bank zunächst kein Zentralbankgeld, nur wenn bar abgehoben wird [2:32–2:34].",
    "📌 Guthaben und Verbindlichkeit entstehen zugleich: eine „Bilanzverlängerung“ [2:33].",
    "📌 Grenzen setzten Barabhebungen und der Saldo der Zahlungen zwischen Banken; trotzdem bleibe viel Spielraum [2:34–2:35].",
    "📌 Dazu kämen Offshore-Finanzplätze ohne Regeln – „ein Riesenthema für sich“ [2:35].",
    "🔗 Welche Grenzen die Notenbanken nennen: " + ABG + "."]),
 A("🏢 Herrhausen und die Parteien", "2:36", "2:40", "pol", [
    "Mit selbst geschöpftem Geld „kaufen sie die Welt“; viele Banker hielten sich dennoch für Leistungsträger [2:36].",
    "📌 Senf vermutet, auch Spitzenleute der Deutschen Bank hätten das Problem nicht durchschaut [seine Vermutung] [2:37].",
    "📌 Alfred Herrhausen habe die wachsende Verschuldung der Dritten Welt erkannt und einen Schuldenerlass angeregt; das Attentat auf ihn sei nie aufgeklärt worden [2:37–2:38].",
    "📌 Keine Bundestagspartei spreche das Geldsystem an, auch nicht die Linke [seine Sicht] [2:39].",
    "🔗 Was zu Herrhausen belegt ist: " + ABG + "."]),
 A("🛒 Zinsen in jedem Preis", "2:40", "2:45", "zins", [
    "Wer Zinsen bekommt, sehe nur einen Teil: In jedem Preis steckten Zinsen der ganzen Lieferkette [2:40–2:42].",
    "📌 Nach Helmut Creutz seien es im Schnitt an die 40 %, bei Eigentumswohnungen bis 70 % [2:42–2:43].",
    "📌 Wer wenig hat, bekomme keine Zinsen; die Mittelschicht freue sich über Zinserträge, zahle aber über die Preise mehr [2:43–2:44].",
    "📌 Auch beim Staat gehe ein wachsender Teil der Steuern für Zinsen weg [2:45].",
    "🔗 Was Creutz selbst rechnet: " + ABG + "."],
    dazu=[zinsanteil]),
 A("⚖️ 85 gegen 15", "2:45", "2:49", "zins", [
    "Nach den Schätzungen von Creutz verlören 85 % der Menschen unterm Strich, 15 % gewönnen [2:46].",
    "📌 Je weiter nach oben, desto größer der Gewinn; beim reichsten Prozent schieße die Säule „durch alle Decken“ [2:46–2:47].",
    "📌 Die Umverteilung laufe unsichtbar und immer schneller [seine Sicht] [2:47–2:48].",
    "📌 Der Gastgeber: Auch Superreiche seien Gefangene der Struktur, weil sie ihr Geld nicht ausgeben könnten [Gastgeber] [2:48].",
    "❓ Die Aufteilung 85/15 steht im geprüften Text von Creutz nicht."]),
 A("🎤 Zwischenabschluss und ein Gesell-Zitat", "2:49", "2:52", "r", [
    "Der Gastgeber dankt, kündigt eine Einladung zu „Positionen“ an und empfiehlt die drei Bücher auf dem Tisch [2:49–2:50].",
    "📌 Senfs Vortragsreihe „Geld regiert die Welt – die Entschleierung der Geldherrschaft“ hat sieben Teile [2:50].",
    "💬 Gesell nach dem Gastgeber: „Wer es vorzieht, seinen eigenen Kopf etwas anzustrengen … der studiere das Geldwesen.“ [2:51]",
    "📌 Senf sieht Veränderung: Vor drei Jahrzehnten sei er mit dem Thema fast allein gewesen [2:51–2:52]."]),
 A("💶 Bargeld und vierte Gewalt", "2:52", "2:56", "alt", [
    "Bargeld abzuschaffen, etwa mit Verweis auf Terrorbekämpfung, wäre für eine Demokratie „verheerend“ [2:52].",
    "📌 Er verweist auf Norbert Häring (Handelsblatt) und dessen Buch zum Bargeld [2:52].",
    "📌 Neben Legislative, Exekutive und Judikative solle eine vierte Gewalt das Geld schöpfen und steuern: die Monetative; es gibt den Verein monetative.de [2:53].",
    "📌 Weiter gehe die Schweizer Vollgeld-Initiative: Alles Geld solle eine öffentliche Stelle schöpfen und schuldenfrei dem Staat zufließen lassen [2:53–2:55].",
    "🔗 Die Initiative wurde 2018 abgelehnt – " + ABG + "."],
    dazu=[vollgeld]),
 A("🔧 Drei Stellschrauben", "2:56", "2:59", "alt", [
    "Die Monetative sei nicht die einzige Stellschraube: Dazu kämen die Zinseszins-Dynamik und die Trennung von Banken und Spekulation [2:55–2:56].",
    "📌 Wer spekuliert, solle das Risiko selbst tragen – wie im Kasino [2:56–2:57].",
    "📌 In den USA hätten beide Parteien die Rückkehr zu Glass-Steagall ins Programm genommen; ob es umgesetzt werde, sei offen [2:57–2:58].",
    "🔗 Belegt für die Wahlprogramme 2016 – " + ABG + "."]),
 A("🍞 Grundeinkommen", "2:59", "3:02", "alt", [
    "Der Gastgeber: Es gebe ein Überangebot, trotzdem hungerten Menschen; Arbeit werde wegrationalisiert [Gastgeber] [2:58].",
    "📌 Senf: Wenn Arbeitsplätze wegbrechen, müsse Einkommen vom Lohn entkoppelt werden; das bedingungslose Grundeinkommen nennt er nach Götz Werner einen „Kulturimpuls“ [2:59–3:00].",
    "📌 Andere sprächen vom „aktiven Grundeinkommen“ mit Gegenleistung für die Gesellschaft [3:00–3:01]."]),
 A("🌱 Gradido – Geld für das Leben", "3:02", "3:06", "alt", [
    "Das Modell „Gradido“ von Bernd Hückstädt: Neues Geld solle mit dem Leben entstehen, nicht als Schuld [3:01–3:02].",
    "📌 Jedes Neugeborene bekomme ein Grundeinkommen; der Staat erhalte zinsloses Geld für seine Aufgaben; ein weiteres Drittel gehe in einen Umweltfonds [3:03–3:05].",
    "📌 Damit es keine Inflation gebe, solle das Geld wie die Brakteaten mit der Zeit an Wert verlieren [3:05–3:06]."]),
 A("🙏 „Abschöpfer“ statt Schöpfer – Dank", "3:06", "3:10", "r", [
    "Die „Geldschöpfer“ seien in Wahrheit Abschöpfer: Werte, die woanders entstehen, würden von wenigen abgeschöpft [seine Sicht] [3:06–3:07].",
    "💬 Das sei „eine ethisch-moralische Bankrotterklärung“. [3:07]",
    "📌 Der Gastgeber dankt, empfiehlt die drei Bücher und hofft, dass man in 25 Jahren über das heutige Geldsystem staune wie über den Klapperstorch [3:08–3:10]."]),
]
T = [(re.search(r"\[(\d:\d\d)–", b["titel"]).group(1), re.search(r"–(\d:\d\d)\]", b["titel"]).group(1), re.sub(r"^\S+\s|\s\[.*$", "", b["titel"]), b["th"]) for b in AB]
MIN = {}
for a, b, t, th in T: MIN[th] = MIN.get(th, 0) + _m(b) - _m(a)
r2 = R(K + "ab", G + ": Gespräch",
       txt("Das Band zeigt die Themen im Zeitverlauf. Abschnitt antippen: Kernaussagen 📌, kurze Zitate 💬, Ergänzungen 📚 und Offenes ❓. Wo es passt, steht das Diagramm gleich im Abschnitt. Zeitangaben springen ins Video."),
       {"typ": "gespraech", "dauer": "3:10", "themen": TH, "teile": [{"von": a, "bis": b, "t": t, "th": th} for a, b, t, th in T]},
       *AB)

# ---------- Reiter 1: Überblick ----------
NAB = len(AB); NDIA = 7
kopf = {"typ": "folge", "k": K, "kompakt": True, "art": "Gespräch", "kanal": "KenFM Classics",
    "titel": TITEL, "gast": "Bernd Senf",
    "rolle": "Volkswirt, bis 2009 Professor an der Fachhochschule für Wirtschaft Berlin (eigene Angabe); im Gespräch mit Ken Jebsen",
    "datum": "2016 ❓", "dauer": "3 Std. 10 Min.", "url": URL,
    "thema": "Zins und Zinseszins, Geld in der Geschichte, Dollar und Fed, Geldschöpfung der Banken und Auswege wie Regionalgeld, Monetative und Grundeinkommen.",
    "kacheln": [["7", "Themen"], [str(len(P)), "Abgleich-Punkte"], [str(NDIA), "Diagramme"], [str(NAB), "Abschnitte"]],
    "wege": [[K + "ab", "📖", "Gespräch", "%d Abschnitte zum Aufklappen" % NAB], [K + "zeit", "🗓", "Zeitachse", "Ereignisse, Personen, Schriften, Begriffe, Zahlen"], [K + "abgleich", "⚖️", "Abgleich", "alle Punkte, Diagramme, Prüfstand"]]}

kurz = abs_("⚡ In 30 Sekunden", [
    "**Zins:** Für Senf ist der Zinseszins der „Krebs des sozialen Organismus“ [seine Sicht]; die Verdopplung bei 5 % in knapp 15 Jahren stimmt rechnerisch.",
    "**Geldschöpfung:** Banken schaffen beim Kreditgeben neues Buchgeld – das sagen auch Bank of England und Bundesbank; „aus dem Nichts“ und ohne Grenze sehen sie es nicht.",
    "**Geschichte:** Josef in Ägypten, Brakteaten im Mittelalter, Wörgl 1932/33 – teils belegt, teils seine Deutung.",
    "**Auswege:** Schwundgeld, Monetative, Trennbanken, Grundeinkommen [seine Sicht]."])

def F(k, i, n, satz, kern):
    vs = [a for a, b, t, th in T if th == k]; bs = [b for a, b, t, th in T if th == k]
    return {"k": k, "n": n, "i": i, "von": vs[0], "bis": bs[-1], "min": MIN.get(k, 0), "satz": satz, "kern": kern, "st": zaehl(k)}
themen = {"typ": "themenfelder", "k": K, "titel": "🧭 Worum es geht – sieben Themen",
    "text": "Der Balken zeigt die Anteile an %d Minuten Gespräch (ohne Einstieg und Schluss). Die Themen kommen mehrmals vor; „von–bis“ nennt den ersten und letzten Abschnitt. Karte antippen: Kernaussagen und Sprung ins Video." % sum(v for k, v in MIN.items() if k != "r"),
    "felder": [
     F("bio", "🎓", "Werdegang und Lehre", "Vom Physikstudium über die Studentenbewegung zur Kritik an der Lehrbuch-Ökonomie.", [
        "Physik abgebrochen, Volkswirtschaft in Bonn, ab 1967 Assistent in Berlin [seine Angaben].",
        "Fromm und der frühe Marx öffneten ihm den Blick auf Entfremdung; das „Kapital“ las er auf Skiathos.",
        "In der neoklassischen Theorie komme der Mensch nicht vor, Geld gelte als neutral [seine Sicht].",
        "Keine Vertragsverlängerung an der TU, dann Professor an der FHW bis 2009 [seine Schilderung]."]),
     F("zins", "📈", "Zins und Zinseszins", "Der Zinseszins treibe Vermögen und Schulden exponentiell auseinander [seine Sicht].", [
        "1 Euro bei 5 %: 2, 4, 8 … – nach seiner Reihe am Ende 4.096 Euro.",
        "Zinserträge seien die Zinslasten anderer: Haushalte, Firmen, Staat.",
        "Nach Creutz stecken an die 40 % Zinsen in den Preisen; 85 % verlören [seine Wiedergabe].",
        "Der Gastgeber: Knapp 50 % der Steuern gingen für Zinsen weg; im Abgleich stehen die Zahlen des Bundes."]),
     F("gesch", "🏺", "Geld in der Geschichte", "Ein Grundmuster: Kreditbedarf, Verschuldung, Enteignung – und Zeiten, in denen Geld anders lief [seine Sicht].", [
        "Josef in Ägypten: Geld, Vieh, Boden, Leibeigenschaft (1. Mose 47).",
        "Hochmittelalter: Brakteaten und Münzverruf hätten Horten verhindert und 300 Jahre Blüte gebracht [seine Sicht nach Gesell und Walker].",
        "Wörgl 1932/33: Schwundgeld mit Klebemarken, dann verboten.",
        "Irving Fisher warb in den USA für „Stamp Scrip“."]),
     F("dollar", "💵", "Dollar, Fed, Bretton Woods", "Der Dollar sei eine Privatwährung, die zur Weltwährung erklärt wurde [seine Sicht].", [
        "Bretton Woods: feste Kurse, Dollarflut, Bundesbank musste Dollar annehmen.",
        "Nixon hob 1971 die Goldeinlösung auf („Nix gibt’s“).",
        "Fed-Gesetz vom 23.12.1913; die zwölf regionalen Feds gehörten privaten Bankiers [seine Sicht].",
        "Ein Wilson-Zitat, das der Gastgeber vorliest, ließ sich nicht belegen."]),
     F("geld", "🏦", "Geldschöpfung und Banken", "Geschäftsbanken schöpften Giralgeld per Tastendruck – das werde in Lehrbüchern verschleiert [seine Sicht].", [
        "Kredit schafft Guthaben: „Bilanzverlängerung“.",
        "Grenzen nur durch Barabhebung und Zahlungen an andere Banken [seine Sicht].",
        "Viel Geld fließe in Spekulation statt in die Realwirtschaft.",
        "Bankenrettung: Plötzlich habe der Staat Milliarden gehabt."]),
     F("pol", "🏛️", "Politik und Debatte", "Kaum eine Partei spreche das Geldsystem an; Kritiker würden schnell abgestempelt [seine Sicht].", [
        "Antisemitismus-Vorwurf gegen sein Buch – nach seiner Schilderung mit Folgen beim Verlag.",
        "Frank Schäffler, AfD-Eurokritik, Glass-Steagall.",
        "Alfred Herrhausen habe das Schuldenproblem verstanden; das Attentat sei unaufgeklärt."]),
     F("alt", "🌱", "Alternativen", "Mehrere Stellschrauben statt einer Lösung: Umlaufsicherung, Monetative, Trennbanken, Grundeinkommen [seine Sicht].", [
        "Regionalgeld wie der Chiemgauer, Parallelwährung für Griechenland.",
        "Monetative als vierte Gewalt – den Begriff habe er geprägt.",
        "Bargeld erhalten, Vollgeld nach Schweizer Vorbild.",
        "Grundeinkommen und das Modell Gradido."])]}

BT_TEXT = "Hier steht nur, ob Gesagtes und Daten übereinstimmen – kein Urteil darüber, wer Recht hat. Punkt antippen: Daten und Quelle."
bilanz = {"typ": "bilanz", "k": K, "titel": "⚖️ Abgleich auf einen Blick", "text": BT_TEXT, "punkte": P, "zeige": 8, "mehr": "Alle %d Punkte mit Quellen" % len(P)}

faden = abs_("Drei Leitgedanken", [
    "[seine Sicht] Das Geldsystem ist eine Struktur, die kaum jemand sieht: Zins und Zinseszins treiben Geldvermögen und Schulden auseinander, bis es zu Krisen, Enteignung und Umverteilung von unten nach oben kommt.",
    "[seine Sicht] Das Muster wiederholt sich in der Geschichte – und es gab Zeiten und Orte, in denen Geld umlaufen musste und es den Menschen besser ging; daran lässt sich anknüpfen.",
    "[seine Sicht] Nicht einzelne Banker oder Politiker sind schuld, sondern Regeln, die man ändern kann: Geldschöpfung in öffentliche Hand, Umlaufsicherung, Trennbanken. Was Notenbanken und Daten dazu sagen, steht im Abgleich."])
hinweis = hin("**Keine Anlage- oder Finanzempfehlung.** Was im Gespräch gesagt wird, ist als „[seine Sicht]“ bzw. „[Gastgeber]“ gekennzeichnet; daneben steht, was Notenbanken, Behörden und Studien sagen. Mehr zum Thema: {{w:geld|Geld}} · {{w:deutschland|Deutschland in Zahlen}} · eine andere Sicht auf Zins und Geldsystem bei {{a:krall|Markus Krall}} · der Gastgeber selbst im Gespräch: {{a:ungeskriptet-jebsen|Ken Jebsen bei {ungeskriptet}}}.")

steck = tab(["🗂 Steckbrief", ""],
    ["Titel", TITEL],
    ["Kanal", "KenFM Classics (YouTube) – " + L("Video ansehen", URL)],
    ["Gast", "Bernd Senf, Volkswirt; nach eigener Angabe 1973–2009 Professor für Volkswirtschaftslehre an der FHW Berlin; Bücher „Der Nebel um das Geld“, „Die blinden Flecken der Ökonomie“, „Der Tanz um den Gewinn“. Lebensdaten sind hier nur nach dem Gespräch wiedergegeben ❓."],
    ["Gastgeber", "Ken Jebsen (Format „KenFM im Gespräch“)"],
    ["Länge", "3 Std. 10 Min."],
    ["Datum", "2016 ❓ – Aufnahme nach Hinweisen im Gespräch: Ron Pauls Rede von 2006 sei „vor 10 Jahren“ gewesen, beide US-Parteien hätten Glass-Steagall ins Programm genommen (Juli 2016), Niedrig- und Negativzins. Wann KenFM Classics das Video neu veröffentlichte, wurde nicht gefunden ❓ (Transkript abgerufen am 03.12.2026)."],
    ["Grundlage", "automatisch erzeugte Untertitel; Hörfehler berichtigt (z. B. „Jepson“ → Jebsen, „Wörgel“ → Wörgl, „Praktaten“ → Brakteaten, „Glasegel“ → Glass-Steagall, „Chefler“ → Schäffler)"],
    ["Weggelassen", "der Name des Kritikers, dem Senf vorwirft, die Einstellung seines Buchs beim Verlag betrieben zu haben [1:48–1:51] (unbelegter Vorwurf gegen eine Privatperson); Namen, die der Gastgeber zur Aussage „Regierungen von Goldman Sachs gestellt“ nennt [2:09], und die drei Staatschefs zur Öl-These [1:47] (nicht belegt)"])

diagramme = {"typ": "diagramme", "titel": "📊 Die Zahlen auf einen Blick", "text": "Dunkelgrau: im Gespräch genannt. Farbig: Rechnung, Daten und Schätzungen mit Quelle.",
    "tafeln": [{"n": "Zinseszins", "b": zinseszins}, {"n": "Zinsen und Steuern", "b": zinsquote}, {"n": "Zinsen in Preisen", "b": zinsanteil}]}
baum = {"typ": "baum", "titel": "🌳 Themenbaum des Gesprächs", "wurzel": "Der Nebel um das Geld",
  "unter": "Bernd Senf · KenFM · 2016 ❓ · 3 Std. 10 Min.",
  "knoten": [
   {"t": "🎓 Werdegang und Lehre", "k": [{"t": "Physik, dann Volkswirtschaft [0:03]"}, {"t": "Studentenbewegung, Marx [0:09]"}, {"t": "Mensch und Geld fehlen im Lehrbuch [0:16]"}, {"t": "Rauswurf an der TU, FHW [1:35]"}]},
   {"t": "📈 Zins und Zinseszins", "k": [{"t": "1, 2, 4 … 4.096 [0:33]"}, {"t": "Wer die Zinsen zahlt [0:38]"}, {"t": "Krieg als Tendenz? [0:42]"}, {"t": "40 % in den Preisen [2:42]"}, {"t": "85 gegen 15 [2:46]"}]},
   {"t": "🏺 Geld in der Geschichte", "k": [{"t": "Josef in Ägypten [0:46]"}, {"t": "Rom, Bauernbefreiung [0:53]"}, {"t": "Brakteaten, Münzverruf [0:59]"}, {"t": "Wunder von Wörgl [2:14]"}, {"t": "Irving Fisher [2:19]"}]},
   {"t": "💵 Dollar, Fed, Bretton Woods", "k": [{"t": "Keynes und Bretton Woods [1:21]"}, {"t": "Dollarflut, Nixon 1971 [1:27]"}, {"t": "Fed 1913, Bank of England [1:39]"}, {"t": "Wem gehört die Fed? [1:46]"}]},
   {"t": "🏦 Geldschöpfung und Banken", "k": [{"t": "Bankenrettung [1:07]"}, {"t": "Thermostat, Finanzmärkte [1:10]"}, {"t": "Giralgeld der Banken [1:54]"}, {"t": "Multiplikator, Mindestreserve [1:58]"}, {"t": "Geld per Tastendruck [2:32]"}]},
   {"t": "🏛️ Politik und Debatte", "k": [{"t": "Antisemitismus-Vorwurf [1:47]"}, {"t": "Kanzleramt, Eurokritik [2:02]"}, {"t": "Glass-Steagall [2:07]"}, {"t": "Herrhausen, Parteien [2:37]"}]},
   {"t": "🌱 Alternativen", "k": [{"t": "Regionalgeld [2:22]"}, {"t": "Monetative [2:29]"}, {"t": "Bargeld, Vollgeld [2:52]"}, {"t": "Drei Stellschrauben [2:56]"}, {"t": "Grundeinkommen, Gradido [2:59]"}]}]}
klapp = lambda t, u, *b: {"typ": "klapp", "titel": t, "unter": u, "bloecke": list(b)}
r1 = R(K, G + ": Überblick", kopf, kurz, themen, diagramme, bilanz, hinweis,
       klapp("🔦 Aus Senfs Sicht – der rote Faden", "sein Standpunkt in drei Sätzen", faden),
       klapp("🌳 Themenbaum und Skizzen", "Gliederung des Gesprächs, zwei Zeichnungen", baum,
             {"typ": "illu", "id": "senf_muster", "titel": "Skizze: Kreditbedarf – Verschuldung – Enteignung, ein Muster in Variationen (Darstellung laut Senf, schematisch)"},
             {"typ": "illu", "id": "senf_bilanz", "titel": "Skizze: Wie ein Kredit neues Buchgeld schafft – und was es begrenzt (nach Bank of England und Bundesbank)"}),
       klapp("🗂 Steckbrief", "Kanal, Gast, Länge, Datum, Grundlage", steck))

# ---------- Reiter 3: Zeitachse und Verzeichnisse ----------
def Z(z, j, t, f="", e=False): return {"z": z, "j": j, "t": t, "f": ("[%s]" % f) if f else "", "e": e}
zeit = {"typ": "zeitachse", "titel": "🗓 Zeitachse – Ereignisse, die im Gespräch vorkommen", "eintraege": [
    Z("vor rund 3.500 Jahren", -1500, "Josef in Ägypten (1. Mose 47) – Senfs Zeitangabe „über den Daumen gepeilt“.", "0:45"),
    Z("Frühzeit Roms", -700, "Landverteilung und neue Verschuldung nach Senfs Darstellung (ohne Jahr im Gespräch).", "0:53"),
    Z("um 1050–1350", 1050, "„Blühendes Hochmittelalter“ nach Senf, Gesell und Karl Walker.", "0:57"),
    Z("1138–1254", 1138, "Brakteaten der Stauferzeit; Münzverrufung meist einmal im Jahr (Bundesbank).", "0:59", True),
    Z("1694", 1694, "Gründung der Bank of England.", "1:41"),
    Z("1891", 1891, "Silvio Gesell schlägt Geld vor, das regelmäßig Marken braucht.", "", True),
    Z("1913", 1913, "Wilsons Buch „The New Freedom“ – Quelle einzelner Teile des späteren „Wilson-Zitats“.", "1:43", True),
    Z("23.12.1913", 1913, "Federal Reserve Act: Gründung der US-Notenbank Fed.", "1:39"),
    Z("1916", 1916, "Gesells „Die natürliche Wirtschaftsordnung“ (Jahr laut Senf).", "0:29"),
    Z("1918", 1918, "Gesell warnt laut Gastgeber vor einem neuen Krieg binnen 25 Jahren.", "0:44"),
    Z("1920er-Jahre", 1920, "Hyperinflation – Senfs Vater erzählte davon.", "0:08"),
    Z("1929", 1929, "Börsenkrach in den USA, danach die große Depression.", "1:17"),
    Z("Mitte 1932", 1932, "Wörgl gibt Arbeitswertscheine mit 1 % Schwund im Monat aus.", "2:14"),
    Z("1933", 1933, "Glass-Steagall-Gesetz trennt Geschäfts- und Investmentbanken (Jahr laut Senf).", "2:07"),
    Z("1933", 1933, "Irving Fisher veröffentlicht „Stamp Scrip“.", "2:20", True),
    Z("September 1933", 1933, "Der Verwaltungsgerichtshof beendet das Wörgler Geld.", "2:21", True),
    Z("1936", 1936, "Keynes’ „Allgemeine Theorie“; darin lobt er Gesell als „zu Unrecht vernachlässigten Propheten“.", "1:24"),
    Z("1944", 1944, "Bretton Woods; laut Gastgeber Senfs Geburtsjahr.", "1:26"),
    Z("1946", 1946, "Die Bank of England wird verstaatlicht.", "", True),
    Z("10.05.1967", 1967, "Bundestag beschließt das Stabilitätsgesetz; Konjunkturprogramm über 2,5 Mrd. DM.", "1:18", True),
    Z("Herbst 1967", 1967, "Senf kommt als Assistent nach Berlin.", "0:07"),
    Z("15.08.1971", 1971, "Nixon setzt die Einlösung des Dollars in Gold aus.", "1:32"),
    Z("31.12.1972", 1972, "Senfs Vertrag an der TU Berlin endet.", "1:37"),
    Z("1973", 1973, "Ende der festen Wechselkurse; Senf wird Professor an der FHW Berlin.", "1:27"),
    Z("30.11.1989", 1989, "Attentat auf Alfred Herrhausen in Bad Homburg.", "2:38", True),
    Z("1996", 1996, "„Der Nebel um das Geld“ erscheint (laut Gastgeber).", "0:43"),
    Z("1999", 1999, "Glass-Steagall wird unter Clinton weitgehend aufgehoben.", "2:07", True),
    Z("2006", 2006, "Ron Paul spricht im US-Kongress über das Ende der Dollar-Hegemonie.", "1:45"),
    Z("April 2008", 2008, "Essen zum 60. Geburtstag von Josef Ackermann im Kanzleramt.", "2:03", True),
    Z("2008", 2008, "Weltfinanzkrise, Bankenrettungen („too big to fail“).", "1:07"),
    Z("2009", 2009, "Senf scheidet aus; die FHW geht in der Hochschule für Wirtschaft und Recht auf.", "1:38"),
    Z("07.04.2011", 2011, "VG Berlin: Kanzleramt muss die Gästeliste des Ackermann-Essens herausgeben.", "", True),
    Z("14.03.2014", 2014, "Bank of England: „Money creation in the modern economy“.", "", True),
    Z("Juli 2016", 2016, "Beide US-Parteien fordern in ihren Programmen eine Rückkehr zu Glass-Steagall.", "2:57", True),
    Z("2016 ❓", 2016, "Aufnahme des Gesprächs (aus Hinweisen im Gespräch erschlossen).", "1:45", True),
    Z("10.06.2018", 2018, "Schweiz: Vollgeld-Initiative mit 75,7 % abgelehnt.", "2:54", True),
    Z("19.09.2018", 2018, "Bundesregierung: Bankenrettung kostete bisher rund 30 Mrd. Euro.", "", True),
    Z("26.01.2021", 2021, "EuGH: Barzahlungsbeschränkungen für Abgaben unter Bedingungen zulässig.", "", True),
    Z("27.04.2022", 2022, "Bundesverwaltungsgericht zur Barzahlung des Rundfunkbeitrags.", "1:57", True),
    Z("2026", 2026, "Neuveröffentlichung bei KenFM Classics (Datum ❓).", "", True)]}
personen = tab(["👤 Person", "Wer / was", "Rolle im Gespräch", "Fundstelle"],
    ["Bernd Senf", "Volkswirt, bis 2009 Professor an der FHW Berlin (eigene Angabe)", "Gast", "[0:00]"],
    ["Ken Jebsen", "Journalist, Gründer von KenFM", "Gastgeber", "[0:00]"],
    ["Silvio Gesell", "Unternehmer und Geldtheoretiker (1862–1930)", "Ideengeber für Schwundgeld", "[0:28]"],
    ["Karl Walker", "Autor von „Das Geld in der Geschichte“", "Deutung des Hochmittelalters", "[0:59]"],
    ["Karl Marx", "Philosoph und Ökonom", "„Kapital“, Kapitel 24", "[0:13, 0:22, 0:56]"],
    ["Erich Fromm", "Psychoanalytiker", "„Das Menschenbild bei Marx“", "[0:13]"],
    ["Kurt Schmidt", "Ökonom, nach Senf Mitglied des Sachverständigenrats ❓", "Senfs Chef als Assistent", "[0:27]"],
    ["Dieter Timmermann", "Ökonom", "Mitautor des Lehrbuchs, ebenfalls nicht verlängert", "[1:35]"],
    ["John Maynard Keynes", "britischer Ökonom (1883–1946)", "Konjunkturpolitik, Bretton Woods", "[1:20–1:26]"],
    ["John Hicks", "britischer Ökonom", "habe Keynes in Formeln gepackt", "[1:24]"],
    ["Hjalmar Schacht", "Reichsbankpräsident", "vom Gastgeber genannt", "[1:25]"],
    ["Richard Nixon", "US-Präsident", "Ende der Goldeinlösung 1971", "[1:32]"],
    ["Charles de Gaulle", "französischer Präsident", "verlangte Gold für Dollar", "[1:31]"],
    ["Woodrow Wilson", "US-Präsident", "Fed-Gesetz 1913; umstrittenes Zitat", "[1:43]"],
    ["Bill Still", "US-Filmemacher", "„The Money Masters“", "[1:40]"],
    ["Ron Paul", "US-Abgeordneter", "Rede 2006 zur Dollar-Hegemonie", "[1:45]"],
    ["Hans Scharpf", "Wirtschaftsjurist in Frankfurt (laut Senf)", "Beispiel für einen, der „stutzig wurde“", "[1:53, 2:10]"],
    ["Frank Schäffler", "FDP-Politiker", "Kritik am Geldsystem in der eigenen Partei", "[2:04]"],
    ["Wilhelm Hankel, Karl Albrecht Schachtschneider", "Ökonom; Staatsrechtler", "„Die Euro-Illusion“, Klage in Karlsruhe", "[2:05]"],
    ["Franz Hörmann", "Wirtschaftswissenschaftler", "vom Gastgeber zitiert", "[2:12]"],
    ["Michael Unterguggenberger", "Bürgermeister von Wörgl", "Schwundgeld 1932/33", "[2:15]"],
    ["Édouard Daladier", "französischer Ministerpräsident", "habe Wörgl gelobt ❓", "[2:19]"],
    ["Irving Fisher", "US-Ökonom", "„100% Money“, „Stamp Scrip“", "[2:19]"],
    ["Christian Gelleri", "Gründer des Chiemgauers", "Parallelwährung für Griechenland", "[2:26]"],
    ["Yanis Varoufakis", "griechischer Finanzminister 2015", "habe Alternativen prüfen lassen", "[2:28]"],
    ["Josef Ackermann, Alfred Herrhausen", "Chefs der Deutschen Bank", "Kanzleramt-Essen; Schuldenerlass, Attentat", "[2:03, 2:37]"],
    ["Sahra Wagenknecht", "Politikerin (damals Linke)", "spreche das Geldsystem nicht an [seine Sicht]", "[2:39]"],
    ["Helmut Creutz", "Autor zur Geldordnung", "Zinsanteil in Preisen", "[2:42]"],
    ["Norbert Häring", "Journalist (Handelsblatt)", "Buch zum Bargeld", "[2:52]"],
    ["Götz Werner, Bernd Hückstädt", "Unternehmer; Erfinder von Gradido", "Grundeinkommen, Gradido", "[3:00, 3:01]"])
studien = tab(["📚 Studie oder Schrift", "Worum es geht", "Fundstelle", "Link"],
    ["Senf: „Der Nebel um das Geld“ (laut Gastgeber 1996)", "Zins, Währungssysteme, Krisen", "[0:42]", "–"],
    ["Senf: „Die blinden Flecken der Ökonomie“", "Gang durch die Wirtschaftstheorien", "[0:42, 1:21]", "–"],
    ["Senf: „Der Tanz um den Gewinn“", "Kapitel „Kontroversen um das Geld“", "[0:42, 1:44]", "–"],
    ["Senf: „Politische Ökonomie des Kapitalismus“ (2 Bände)", "Einführung in Marx’ „Kapital“", "[0:24]", "–"],
    ["Senf/Timmermann: „Denken in gesamtwirtschaftlichen Zusammenhängen“ (3 Bände)", "Lehrbuch", "[1:35]", "–"],
    ["Gesell: „Die natürliche Wirtschaftsordnung“", "Zins, Geld, Schwundgeld", "[0:29]", L("NPR über Gesell", NPR)],
    ["Walker: „Das Geld in der Geschichte“", "Geldgeschichte aus Sicht der Freiwirtschaft", "[0:59]", "–"],
    ["Marx: „Das Kapital“, Bd. 1, Kap. 24", "„Die sogenannte ursprüngliche Akkumulation“", "[0:56]", "–"],
    ["1. Mose 47", "Josef und die Hungersnot", "[0:51]", L("Bibeltext", BIBEL)],
    ["Fisher: „Stamp Scrip“ (1933), „100% Money“", "Schwundgeld; volle Deckung der Einlagen", "[2:19]", L("NPR", NPR)],
    ["Creutz: „Der Zinsanteil in den Preisen“", "Schätzung des Zinsanteils", "[2:42]", L("Text", CREUTZ)],
    ["Wilson: „The New Freedom“ (1913)", "Quelle einzelner Teile des „Wilson-Zitats“", "[1:43]", L("Salon", SALON)],
    ["Bank of England: „Money creation in the modern economy“ (2014) 📚", "Wie Banken Geld schöpfen", "[1:54]", L("Bank of England", BOE)],
    ["Bundesbank: Brakteaten der Stauferzeit 📚", "Münzen und Münzverrufung", "[1:01]", L("Bundesbank", BBK_BRAK)],
    ["Svensson: Periodic Recoinage and Economic Development in Medieval Hessen 📚", "Münzverruf und Entwicklung 1150–1320", "[1:04]", L("IFN", SVENS)],
    ["„Die Euro-Illusion“", "Eurokritik mehrerer Professoren", "[2:05]", "–"],
    ["Ron Paul: „The End of Dollar Hegemony“ (Rede 2006)", "Dollar als Weltwährung", "[1:45]", "–"],
    ["Bill Still: „The Money Masters“ (Video)", "US-Geldgeschichte", "[1:40]", "–"],
    ["Senf: „Konfliktverdrängung und Systemerstarrung“", "Aufsatz", "[1:52]", "–"])
begriffe = tab(["📖 Begriff", "Erklärung", "Fundstelle"],
    ["Zinseszins", "Zinsen werden wieder angelegt und selbst verzinst; das Wachstum ist exponentiell", "[0:32]"],
    ["Neoklassische Theorie", "herrschende Lehre von Märkten im Gleichgewicht mit rationalen Haushalten und Unternehmen", "[0:16]"],
    ["Homo oeconomicus", "Modellmensch, der voll informiert und rational entscheidet", "[0:17]"],
    ["Geldschleier", "Vorstellung, Geld sei neutral und beeinflusse die Wirtschaft nicht", "[0:19]"],
    ["Ordoliberalismus", "Marktwirtschaft mit staatlich gesichertem Wettbewerb", "[1:19]"],
    ["Keynesianismus", "Staat stützt in Krisen die Nachfrage", "[1:19]"],
    ["Brakteaten", "dünne, einseitig geprägte Silberpfennige des Hochmittelalters", "[0:59]"],
    ["Münzverrufung (renovatio monetae)", "regelmäßige Ungültigerklärung der Münzen mit Umtausch gegen Gebühr", "[1:01]"],
    ["Schwundgeld / Freigeld", "Geld, das beim Halten an Wert verliert (z. B. durch Klebemarken)", "[2:15]"],
    ["Bretton-Woods-System", "Ordnung fester Wechselkurse mit dem Dollar im Mittelpunkt, 1944–1973", "[1:27]"],
    ["Federal Reserve (Fed)", "US-Notenbanksystem aus Board in Washington und zwölf regionalen Reserve Banks", "[1:39]"],
    ["Giralgeld / Buchgeld", "Guthaben auf Konten, im Unterschied zu Bargeld", "[1:55]"],
    ["Bilanzverlängerung", "Kredit und Einlage entstehen zugleich auf beiden Seiten der Bankbilanz", "[2:33]"],
    ["Mindestreserve", "Guthaben, das Banken bei der Zentralbank halten müssen; im Euroraum 1 % bestimmter Verbindlichkeiten", "[1:59]"],
    ["Geldschöpfungsmultiplikator", "Lehrbuchmodell, nach dem Banken Zentralbankgeld vervielfachen", "[2:00]"],
    ["Gesetzliches Zahlungsmittel", "Geld, das zur Tilgung angenommen werden muss; in Deutschland Euro-Banknoten", "[1:57]"],
    ["Trennbankensystem", "Trennung von Einlagengeschäft und Investmentgeschäft (Glass-Steagall)", "[2:07]"],
    ["too big to fail", "Banken, die als zu groß zum Scheitern gelten", "[1:07]"],
    ["Monetative", "vorgeschlagene vierte Staatsgewalt für Geldschöpfung und Geldmenge", "[2:29, 2:53]"],
    ["Vollgeld", "Geld wird nur von einer öffentlichen Stelle geschaffen", "[2:23, 2:53]"],
    ["Regionalwährung", "Geld, das nur in einer Region gilt, z. B. der Chiemgauer", "[2:24]"],
    ["Umlaufantrieb, Ausstiegsbremse", "Gebühr fürs Halten bzw. fürs Umtauschen in andere Währungen", "[2:27]"],
    ["Bedingungsloses Grundeinkommen", "Einkommen für alle ohne Gegenleistung", "[2:59]"],
    ["Gradido", "Modell von Bernd Hückstädt: Geldschöpfung für Bürger, Staat und Umweltfonds", "[3:01]"],
    ["Zins-Steuer-Quote 📚", "Anteil der Zinsausgaben an den Steuereinnahmen", "[0:45]"])
_ST = {"g": "deckt sich", "t": "teils", "u": "Unterschied", "o": "offen ❓", "": "nicht geprüft"}
zahlen = tab(["📊 Zahl im Gespräch", "Angabe", "Stand im Abgleich", "Fundstelle"],
    *[[n, w, _ST[s], "[%s]" % f] for n, w, s, f in [
    ("Professur an der FHW", "1973–2009", "", "0:01"),
    ("Beschäftigung mit Geld", "über 30 Jahre", "", "0:00"),
    ("Ankunft in Berlin", "Herbst 1967", "", "0:07"),
    ("Zins und Verdopplung", "5 % – knapp 15 Jahre", "g", "0:33"),
    ("Zahlenreihe", "1, 2, 4 … 4.096", "g", "0:35"),
    ("Josef-Geschichte", "vor rund 3.500 Jahren; je sieben Jahre", "", "0:45"),
    ("Blüte im Hochmittelalter", "etwa 1050–1350, 300 Jahre", "t", "0:57"),
    ("Abschlag beim Münzverruf", "etwa 20 %", "g", "1:02"),
    ("Gesells Hauptwerk", "1916", "t", "0:29"),
    ("Gesells Kriegswarnung", "keine 25 Jahre; „um 10 Jahre vertan“", "", "0:44"),
    ("Zinsen an Steuergeldern", "knapp 50 %", "u", "0:45"),
    ("„Der Nebel um das Geld“", "1996; Bücher „über 20 Jahre“ alt", "", "0:43"),
    ("Geld in der Realwirtschaft", "4 von 100 Euro", "", "1:15"),
    ("Börsenkrach / Film", "1929 / 1968", "", "1:17"),
    ("Konjunkturspritze", "5,3 Mrd.", "t", "1:21"),
    ("Keynes’ Hauptwerk", "1936", "g", "1:24"),
    ("Bretton Woods / Senfs Geburtsjahr", "1944", "", "1:26"),
    ("Feste Wechselkurse bis", "1973", "g", "1:27"),
    ("Kurs D-Mark je Dollar", "„vier zu eins“ (Gastgeber)", "", "1:29"),
    ("Ende des TU-Vertrags", "31.12.1972", "", "1:37"),
    ("Umbenennung der FHW", "2009", "", "1:38"),
    ("Fed-Gesetz", "23.12.1913", "g", "1:39"),
    ("Bank of England", "gegründet 1694", "t", "1:41"),
    ("Parlamentsprotokolle", "1942–1998", "t", "1:42"),
    ("Ron Pauls Rede", "2006, „vor 10 Jahren“", "", "1:45"),
    ("Regionale Feds", "12", "t", "1:46"),
    ("Mindestreserve", "1 %, früher etwa 10 %", "t", "1:59"),
    ("Kredit-Beispiel", "20.000 Euro", "", "2:33"),
    ("Essen im Kanzleramt", "60.000 Euro", "t", "2:03"),
    ("Glass-Steagall", "1933", "g", "2:07"),
    ("Gemeinden nach Wörgl", "rund 150", "g", "2:22"),
    ("Zinsanteil in Preisen", "an die 40 %, Wohnung bis 70 %", "t", "2:43"),
    ("Verlierer / Gewinner", "85 % / 15 %", "o", "2:46"),
    ("Vortragsreihe", "7 Termine, 3½ Stunden", "", "2:50"),
    ("Einsam mit dem Thema", "vor drei Jahrzehnten", "", "2:51"),
    ("Gradido", "je ein Drittel für Bürger, Staat, Umwelt", "", "3:05"),
    ("Hoffnung des Gastgebers", "in 25 Jahren", "", "3:09")]])
r3 = R(K + "zeit", G + ": Zeitachse",
       txt("Oben die Ereignisse in zeitlicher Folge; Einträge mit 📚 sind Ergänzungen, die im Gespräch nicht oder ohne Datum vorkommen. Darunter vier Verzeichnisse zum Aufklappen."),
       zeit,
       klapp("👤 Personen", "%d Einträge" % len(personen["zeilen"]), personen),
       klapp("📚 Studien und Schriften", "mit Fundstelle und Link", studien),
       klapp("📖 Begriffe", "vom Zinseszins bis Gradido", begriffe),
       klapp("📊 Zahlen-Verzeichnis", "jede genannte Zahl mit dem Stand des Abgleichs", zahlen))

# ---------- Reiter 4: Abgleich ----------
diagr4 = {"typ": "diagramme", "titel": "📊 Diagramme zum Abgleich", "text": "Dunkelgrau: im Gespräch genannt. Farbig: Rechnung, Daten und Schätzungen mit Quelle.",
    "tafeln": [{"n": "Zinseszins", "b": zinseszins}, {"n": "Zinsen und Steuern", "b": zinsquote}, {"n": "Zinsen in Preisen", "b": zinsanteil},
               {"n": "Münzverruf, Wörgl", "b": schwund}, {"n": "Bankenrettung", "b": rettung}, {"n": "Vollgeld-Abstimmung", "b": vollgeld}]}
PS = dict(pruefstand=True)
ps_text = dict(txt("**Gleicher Maßstab für beide Seiten.** Oben steht, was Daten und Fachstellen zu den Aussagen sagen. Hier steht, was auf Seiten von Staat, Behörden und Institutionen belegt ist – Entscheidungen, Kosten, spät Herausgegebenes. Nur Punkte mit Quelle; die Bewertung bleibt bei dir."), **PS)
ps_staat = tab(["🏛️ Staat und Institutionen im Prüfstand", "Was belegt ist 📚", "Quelle"],
    ["Kosten der Bankenrettung", "Die Bundesregierung bezifferte 2018 die bisherigen Kosten auf rund 30 Mrd. Euro (21 Mrd. Fehlbetrag beim SoFFin, 9,3 Mrd. für die IKB). Ein Endergebnis nannte sie nicht, weil Maßnahmen für Commerzbank, Hypo Real Estate und frühere WestLB noch liefen; die Zahlen kamen auf eine Anfrage der Grünen.", L("Bundestag, hib 678/2018", HIB)],
    ["Gästeliste des Kanzleramts", "Die Gästeliste des Essens zu Josef Ackermanns 60. Geburtstag im April 2008 musste das Kanzleramt nach einem Urteil des VG Berlin vom 07.04.2011 herausgeben; den Terminkalender der Kanzlerin nicht, aus Sicherheitsgründen.", L("LTO, 07.04.2011", LTO)],
    ["Barzahlung von Abgaben", "Das Bundesverwaltungsgericht stellte am 27.04.2022 fest: Der Ausschluss der Barzahlung beim Rundfunkbeitrag verstößt gegen EU-Recht und Gleichheitssatz, soweit Menschen ohne Girokonto nicht ausgenommen sind; übergangsweise bleibt die Regel mit dieser Ausnahme anwendbar.", L("Bundesverwaltungsgericht", BVERWG)],
    ["Ermittlungen im Fall Herrhausen", "Die Täter des Anschlags vom 30.11.1989 sind bis heute nicht ermittelt; ein früherer V-Mann gestand 1991 eine Beteiligung und widerrief. Die Ermittlungsführung wurde kritisiert.", L("bpb, 26.11.2019", BPB_H)],
    ["Aufsicht über die Fed-Banken", "Die Mitgliedsbanken halten die Anteile der zwölf Reserve Banks und wählen sechs der neun Direktoren jeder Bank; die Anteile dürfen nicht verkauft oder verpfändet werden. Der Board in Washington ist eine unabhängige Regierungsbehörde.", L("Federal Reserve Bank of St. Louis", STL)],
    ["Münzverrufung im Mittelalter", "Die Münzherren zogen ihre Münzen meist jährlich ein und gaben sie gegen Gebühr neu aus, um an Geld zu kommen; die Bundesbank-Sammlung schreibt, das habe die Wirtschaftstätigkeit stark beeinträchtigt.", L("Bundesbank: Brakteaten der Stauferzeit", BBK_BRAK)])
ps_daten = tab(["📉 Daten, die nicht erhoben wurden", "Was dazu belegt ist 📚", "Quelle"],
    ["Zinsanteil in den Preisen", "Eine amtliche Statistik wurde nicht gefunden. Die verbreitete Zahl stammt aus Überschlagsrechnungen von Helmut Creutz; er weist selbst darauf hin, dass die Statistik nur Zinsströme zwischen Sektoren erfasst, nicht innerhalb.", L("Creutz", CREUTZ)],
    ["Endgültige Kosten der Bankenrettung", "Laut Bundesregierung (2018) lässt sich das Endergebnis erst nach Abschluss aller Stabilisierungsmaßnahmen bestimmen.", L("Bundestag, hib 678/2018", HIB)])
ps_fragen = abs_("❓ Offene Fragen an die Institutionen", [
    "Welche Gesamtkosten der Bankenrettung ergeben sich nach Abschluss der Maßnahmen für Commerzbank, Hypo Real Estate und WestLB?",
    "Wie hoch war die Zins-Steuer-Quote des Bundes 2016, im Jahr des Gesprächs? (in einer amtlichen Quelle nicht abgerufen)",
    "Gibt es eine amtliche Berechnung, wie viel Zinsen in Verbraucherpreisen stecken?",
    "Welche Kosten hatte das Essen im Kanzleramt im April 2008?"])
ps_stand = dict(abs_("⚖️ Stand der Belege", [
    "Belegt ist vieles, worauf Senf sich stützt: Banken schaffen beim Kreditgeben neues Buchgeld (Bank of England, Bundesbank), das Lehrbuchmodell des Multiplikators gilt dort als nicht zutreffend, die Daten zu Fed-Gesetz, Nixon 1971, Glass-Steagall und Wörgl stimmen, die Zinseszins-Rechnung geht auf.",
    "Ebenso belegt ist, wo die Quellen anders gewichten: Die Notenbanken sehen die Geldschöpfung vor allem durch ihre Zinspolitik begrenzt; die Fed-Anteile der Mitgliedsbanken geben nicht die Rechte gewöhnlicher Aktien; die Bank of England ist seit 1946 staatlich; die Bundesbank-Sammlung sieht im Münzverruf eher eine Last für den Handel.",
    "An einigen Stellen weicht das Gesagte von den Unterlagen ab: Die Zins-Steuer-Quote des Bundes lag zuletzt um 9 %, nicht bei knapp 50 %; für die Kernsätze des Wilson-Zitats gibt es keine Quelle; in der Josefsgeschichte ist von Kauf gegen Geld die Rede, nicht von Kredit gegen Gold.",
    "Offen bleiben: die Aufteilung 85/15, die 5,3 Mrd., die 60.000 Euro, die 150 Gemeinden, die britischen Parlamentsprotokolle, das US-Urteil und die Öl-These des Gastgebers.",
    "Ein Urteil, wer Recht hat, steht hier nicht. Die Bewertung bleibt bei dir."]), **PS)
offen = abs_("❓ Offen geblieben", [
    "Datum der Aufnahme und der Neuveröffentlichung bei KenFM Classics: nicht gefunden; Aufnahme nach Hinweisen im Gespräch 2016.",
    "Lebensdaten von Bernd Senf: hier nur nach dem Gespräch; seine eigene Seite konnte nicht geöffnet werden.",
    "Name des Repetitors in Köln: im Transkript unklar.",
    "Kurt Schmidt als Mitglied des Sachverständigenrats: nicht geprüft.",
    "Gesells Kriegswarnung und das Jahr 1916: nicht am Original geprüft.",
    "„Von 100 Euro landen 4 in der Realwirtschaft“ (Gastgeber): Herkunft nicht genannt.",
    "Konjunkturspritze von 5,3 Mrd.: in der geprüften Quelle nur 2,5 Mrd. DM für 1967.",
    "Bundesbank-Dollarankäufe „zum halben Preis“, Öl-Bindung des Dollars und Sturz von Staatschefs (Gastgeber): nicht geprüft.",
    "Britische Parlamentsprotokolle 1942–1998 zur Bank of England, US-Gerichtsurteil zu „geschöpftem Geld“: nicht geprüft.",
    "Antisemitismus-Vorwurf und Ende der Taschenbuch-Ausgabe beim Verlag: nur Senfs Schilderung.",
    "Daladiers Rede zu Wörgl, Fishers Assistent in Wörgl, rund 150 Nachahmer-Gemeinden: nicht belegt.",
    "Herkunft des Begriffs „Monetative“: Senfs Angabe, nicht geprüft.",
    "Früherer Mindestreservesatz von 10 %: nicht geprüft.",
    "Zins-Steuer-Quote 2016: Seiten des Bundesfinanzministeriums waren nicht erreichbar."])
def _links(*objs):
    aus, seh = [], {URL}
    def lauf(o):
        if isinstance(o, str):
            for t, u in re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", o):
                if u not in seh: seh.add(u); aus.append([t, u])
        elif isinstance(o, dict): [lauf(v) for v in o.values()]
        elif isinstance(o, (list, tuple)): [lauf(v) for v in o]
    lauf(objs); return aus
quellen4 = {"typ": "quellen", "eintraege": [VIDEO_Q] + _links(P, diagr4, schulden, ps_staat, ps_daten, studien)}
r4 = R(K + "abgleich", G + ": Abgleich",
       txt("Zuerst die Diagramme, dann alle %d Punkte nach Themen, dann der Prüfstand für Staat und Institutionen. Oben steht jeweils die Aussage aus dem Gespräch, darunter Daten und Quelle. **Keine Anlage- oder Finanzempfehlung.**" % len(P)),
       diagr4, schulden,
       {"typ": "bilanz", "k": K, "titel": "⚖️ Alle Punkte", "text": BT_TEXT, "punkte": P, "filter": True, "zu": True, "gruppen": True},
       ps_text,
       dict(klapp("🏛️ Staat und Institutionen im Prüfstand", "%d belegte Punkte mit Quelle" % len(ps_staat["zeilen"]), dict(ps_staat, **PS)), **PS),
       dict(klapp("📉 Daten, die nicht erhoben wurden", "2 Lücken: Zinsanteil in Preisen, Endkosten der Bankenrettung", dict(ps_daten, **PS)), **PS),
       dict(klapp("❓ Offene Fragen an die Institutionen", "4 Fragen, aus den Punkten abgeleitet", dict(ps_fragen, titel="Fragen", **PS)), **PS),
       ps_stand,
       klapp("❓ Offen geblieben", "was nicht belegt oder nicht geprüft werden konnte", offen),
       klapp("🔗 Quellen", "alle Links dieses Abgleichs", quellen4))

# ---------- Einbau bei A-15 (kenfm) vor „web“ (wiederholbar) ----------
Q = os.environ.get('QW_Q', 'quelle/gruenwissen.html'); h = open(Q).read()
m = re.search(r'(<script type="application/json" id="daten">)(.*?)(</script>)', h, re.S); d = json.loads(m.group(2))
U = next(x for x in d['autoren'] if x['id'] == AUTOR); neu = [r1, r2, r3, r4]; ids = [r['id'] for r in neu]
U['reiter'] = [r for r in U['reiter'] if r['id'] not in ids]
i = next(n for n, r in enumerate(U['reiter']) if r['id'] == 'web'); U['reiter'][i:i] = neu
qr = next((r for r in U['reiter'] if r['id'] == 'quellen'), None)
if qr:
    qb = next((b for b in qr['bloecke'] if b.get('typ') == 'quellen'), None)
    if qb is not None and not any(e[1] == URL for e in qb['eintraege']): qb['eintraege'].insert(0, VIDEO_Q)
h = h[:m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + h[m.end(2):]
open(Q, 'w').write(h); print('eingebaut:', ids, '·', len(AB), 'Abschnitte ·', len(P), 'Punkte', STN)
