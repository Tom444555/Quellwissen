"""Nehls-Video „Vorsicht, Lithium und Vitamin D: Die Grenzwerte schaden“ (Kürzel grenzwerte).
Stand 03.12.2026: erster Eintrag im neuen Folgen-Aufbau (Überblick mit Themenfeldern, Diagramm-Reitern, Abgleich-Bilanz; Diagramme in den Abschnitten).
Aufruf aus dem Repo-Hauptordner:  python3 werkzeug/gen/nehls/gen_grenzwerte.py  → schreibt die vier Reiter bei A-01 vor „web“."""
import json, re, sys
sys.path.insert(0, 'werkzeug')
from bausteine import *

K = "grenzwerte"; G = "Grenzwerte"
URL = "https://www.youtube.com/watch?v=gid1RzmWM3o"
DGE = "https://dge.de/fileadmin/dok/wissenschaft/referenzwerte/Vitamin-D-Aug-2016-2-Aufl-1-korr.Nachdruck-S1-S2.pdf"
BFR23 = "https://www.bfr.bund.de/cm/343/nahrungsergaenzungsmittel-mit-vitamin-d-sinnvoll-oder-ueberfluessig.pdf"
BFRH = "https://mobil.bfr.bund.de/cm/343/aktualisierung-2023-hoechstmengenvorschlaege-fuer-vitamin-d-in-lebensmitteln-inklusive-nahrungsergaenzungsmitteln.pdf"
BFRE = "https://www.bfr.bund.de/en/opinions/high-single-doses-of-vitamin-d-via-food-supplements-at-intervals-of-days-or-weeks-associated-with-health-risks"
EFSA = "https://doi.org/10.2903/j.efsa.2023.8145"
VZD = "https://www.verbraucherzentrale.de/wissen/lebensmittel/nahrungsergaenzungsmittel/vitamin-dversorgung-in-deutschland-80200"
VZL = "https://www.verbraucherzentrale.de/faq/projekt-klartext-nem/lithiumorothat-40582"
PZ = "https://www.pharmazeutische-zeitung.de/warnung-vor-nem-mit-lithium-168009/"
FI = "https://www.teofarmasrl.it/wp-content/uploads/2021/01/DE_Quilonum_retard_FI.pdf"
FIAT = "https://www.teofarmasrl.it/wp-content/uploads/2021/01/AT_Quilonorm_450mg_SPC.pdf"
BT = "https://www.bundestag.de/ausschuesse/weitere_gremien/ee01/1107004-1107004"
D = lambda doi: "https://doi.org/" + doi
SCHRAUZER = D("10.1080/07315724.2002.10719188"); ARON = D("10.1038/s41586-025-09335-x")
LUX12 = D("10.1017/S0007114511007161"); LUX13 = D("10.1007/s00394-012-0421-6")
HOLLIS = D("10.1542/peds.2015-1669"); BORSCHE = D("10.3390/nu13103596"); MEMON = D("10.1192/bjp.2020.128")
HIBBELN = D("10.1016/s0165-0327%2801%2900374-3"); STARK = D("10.1016/j.plipres.2016.05.001"); HEANEY = D("10.1093/ajcn/77.1.204")
L = lambda t, u: "[%s](%s)" % (t, u)
# Nachrecherche 03.12.2026 (offene Punkte)
AEB_SCHW = "https://www.aerzteblatt.de/n127150"; RKI38 = "https://edoc.rki.de/bitstream/handle/176904/8746.2/EB-38-STIKO-Schwangere-und-Stillende-NEU.pdf"
WHO96_TOC = "https://search.mnlink.org/Record/d94e865e-7695-439c-ad10-998811d4eef7/TOC"
ESUT = "https://esut.de/en/2026/07/meldungen/72572/entwurf-haushalt-2027-5554-milliarden-euro-ausgaben/"
TSP = "https://www.tagesspiegel.de/politik/rente-rustung-rekordschulden-funf-zahlen-um-klingbeils-haushalt-zu-verstehen-15810399.html"
BREG_ST = "https://www.bundesregierung.de/breg-de/aktuelles/ergebnisse-steuerschaetzung-2390700"
BT20709 = "https://dserver.bundestag.de/btd/19/207/1920709.pdf"; BT20118 = "https://dserver.bundestag.de/btd/19/201/1920118.pdf"

# ---------- Abgleich-Punkte (g deckt sich · t teils · u Unterschied · o offen) ----------
P = [
 dict(th="Lithium", f="0:20", st="g", top=1, a="Lithium ist in der EU nicht als Nahrungsergänzung erlaubt, weil es auf keiner Positivliste steht.",
      s="Stimmt. Lithium fehlt in der Richtlinie 2002/46/EG; Produkte damit dürfen nicht verkauft werden. Im März 2026 endete ein Zulassungsverfahren für Lithiumorotat ohne Zulassung.",
      q=L("BVL, nach Pharmazeutischer Zeitung", PZ) + " · " + L("Verbraucherzentrale", VZL)),
 dict(th="Lithium", f="0:19", st="u", top=1, a="Lithium erfüllt alle Kriterien eines essenziellen Spurenelements.",
      s="Die Fachstellen sehen das anders: Laut BVL ist die Funktion im Körper nicht abschließend geklärt. Die Verbraucherzentrale schreibt, Lithium gelte derzeit als nicht lebensnotwendig; die DGE nennt keinen Referenzwert.",
      q=L("BVL, nach Pharmazeutischer Zeitung", PZ) + " · " + L("Verbraucherzentrale", VZL)),
 dict(th="Lithium", f="0:23", st="g", a="Schon 2002 wurde 1 mg am Tag als Tagesmenge vorgeschlagen.",
      s="Stimmt. Schrauzer schlug 2002 vorläufig 1.000 Mikrogramm für einen Erwachsenen von 70 kg vor. Im selben Text steht: Beim Menschen sind keine Lithium-Mangelkrankheiten beschrieben.",
      q=L("Schrauzer 2002, über PubMed", SCHRAUZER)),
 dict(th="Lithium", f="0:22", st="g", top=1, a="Harvard zeigte am 6. August 2025 in „Nature“: 50 % weniger Lithium im Gehirn führt bei Mäusen zu Alzheimer-ähnlichen Veränderungen.",
      s="Stimmt so für Mäuse. Bei Verstorbenen mit leichter Gedächtnisstörung war Lithium das einzige untersuchte Metall mit deutlich niedrigerem Wert. Die Autoren nennen Lithium-Ersatz einen möglichen Ansatz. Die Verbraucherzentrale hält einen Schutz vor Demenz bislang für nicht belegt.",
      q=L("Aron u. a. 2025, über PubMed", ARON) + " · " + L("Verbraucherzentrale", VZL)),
 dict(th="Lithium", f="0:29", st="g", a="In der Psychiatrie wird mehr als das Hundertfache von 1 mg eingesetzt.",
      s="Die Größenordnung stimmt. Eine Retardtablette mit 450 mg Lithiumcarbonat enthält 12,2 mmol Lithium, umgerechnet rund 85 mg [Ergänzung]. Der Blutspiegel wird auf 0,5–1,2 mmol/l eingestellt.",
      q=L("Fachinformation Quilonum retard", FI)),
 dict(th="Lithium", f="0:26", st="t", a="Wo mehr Lithium im Trinkwasser ist, sinkt die Sterblichkeit und viele Krankheiten gehen zurück.",
      s="Für Suizidraten zeigt eine Auswertung von 15 Studien diesen Zusammenhang. Verglichen werden Regionen, nicht einzelne Menschen; eine Ursache ist damit nicht belegt. Sterblichkeit insgesamt und andere Krankheiten: ❓ noch nicht geprüft.",
      q=L("Memon u. a. 2020, über PubMed", MEMON)),
 dict(th="Lithium", f="0:25", st="o", a="Die Deutschen nehmen im Schnitt nur ein Dreißigstel Milligramm Lithium am Tag auf.",
      s="❓ Eine Verzehrsstudie dazu ist noch nicht geprüft. Das BVL schreibt nur allgemein, Lithium komme in Lebensmitteln in sehr geringen Mengen vor.",
      q=L("BVL, nach Pharmazeutischer Zeitung", PZ)),
 dict(th="Vitamin D", f="0:44", st="g", a="Die DGE nennt 800 IE am Tag – für den Fall, dass die Haut selbst nichts bildet.",
      s="Stimmt. Schätzwert: 20 Mikrogramm (800 IE) bei fehlender körpereigener Bildung, für Säuglinge 10 Mikrogramm. Zielwert im Blut: mindestens 50 nmol/l.",
      q=L("DGE, Referenzwerte Vitamin D", DGE)),
 dict(th="Vitamin D", f="0:44", st="g", a="Faustformel: Rund 50 IE heben den Blutwert um 1 nmol/l.",
      s="Die Größenordnung passt zu einer Messreihe mit 67 Männern im Winter: rund 0,7 nmol/l je Mikrogramm (40 IE).",
      q=L("Heaney u. a. 2003, über PubMed", HEANEY)),
 dict(th="Vitamin D", f="0:45", st="u", top=1, a="800 IE ergeben ohne Sonne nur etwa 16 nmol/l.",
      s="Das BfR schreibt dagegen: Mit 800 IE am Tag lässt sich auch ganz ohne Sonne im Allgemeinen ein Wert von 50 nmol/l erreichen.",
      q=L("BfR, Stellungnahme vom 31.10.2023", BFR23)),
 dict(th="Vitamin D", f="0:46", st="u", top=1, a="Optimal sind 120–125 nmol/l; der Gesprächspartner nennt 100–150 nmol/l.",
      s="Nach der vom RKI genutzten Einteilung beginnt ab 125 nmol/l eine mögliche Überversorgung. Das BfR verweist auf Studien, in denen Werte über 100 nmol/l mit Nachteilen und höherer Gesamtsterblichkeit verbunden waren.",
      q=L("Verbraucherzentrale, Tabelle nach RKI", VZD) + " · " + L("BfR", BFRE)),
 dict(th="Vitamin D", f="0:47", st="u", top=1, a="Nehls nimmt rund 6.000 IE am Tag; der Gesprächspartner nennt 5.000 IE für die meisten.",
      s="Die EFSA setzt die tolerierbare Obergrenze für Erwachsene bei 100 Mikrogramm (4.000 IE) am Tag an und hat sie 2023 bestätigt. Das BfR empfiehlt für Nahrungsergänzung höchstens 20 Mikrogramm (800 IE) je Tagesdosis.",
      q=L("EFSA 2023", EFSA) + " · " + L("BfR, Höchstmengen", BFRH)),
 dict(th="Vitamin D", f="0:47", st="g", a="Maasai und Hadza haben ohne Präparate 110–115 nmol/l, in der Schwangerschaft rund 140.",
      s="Stimmt. Gemessen wurden im Mittel 115 nmol/l (Maasai 119, Hadza 109), bei schwangeren Maasai 148. Die Autoren schreiben auch: Ob dieser Wert bei westlicher Lebensweise der beste ist, sei ungewiss.",
      q=L("Luxwolda u. a. 2012", LUX12) + " · " + L("Luxwolda u. a. 2013, beide über PubMed", LUX13)),
 dict(th="Vitamin D", f="0:48", st="g", a="Eine Studie von 2015: Nimmt die stillende Mutter 6.400 IE, ist das Kind über die Muttermilch versorgt.",
      s="Stimmt. Die Blutwerte der Säuglinge unterschieden sich nicht von denen, die selbst 400 IE bekamen. Die Menge liegt über der EFSA-Obergrenze von 4.000 IE, die auch für Stillende gilt.",
      q=L("Hollis u. a. 2015, über PubMed", HOLLIS) + " · " + L("EFSA 2023", EFSA)),
 dict(th="Vitamin D", f="0:50", st="t", a="Ab 125 nmol/l wurden keine Corona-Toten mehr beobachtet. [Gesprächspartner]",
      s="Die Arbeit von Borsche (2021) hat das nicht beobachtet, sondern aus einer Ausgleichsgeraden einen theoretischen Nullpunkt bei etwa 50 ng/ml (125 nmol/l) errechnet. Der Zusammenhang war mäßig stark (r = −0,40); die Daten stammen aus Beobachtungsstudien.",
      q=L("Borsche u. a. 2021, über PubMed", BORSCHE)),
 dict(th="Omega-3", f="0:37", st="g", a="Der Omega-3-Index liegt in Deutschland bei 4–5 %; gut wären mindestens 8 %.",
      s="Passt in der Größenordnung: Eine weltweite Übersicht aus 298 Studien ordnet Europa bei sehr niedrigen Werten ein (bis 4 %) und nennt über 8 % als hohen Bereich, etwa in Skandinavien.",
      q=L("Stark u. a. 2016, über PubMed", STARK)),
 dict(th="Omega-3", f="0:43", st="t", a="Frauen, die keinen Fisch essen, haben ein 60-mal höheres Risiko für eine Wochenbettdepression.",
      s="Die bekannte Arbeit dazu vergleicht 22 Länder: Je mehr Fisch gegessen wird, desto seltener die Wochenbettdepression (r = −0,81). Es ist kein Vergleich einzelner Frauen, und der Autor schreibt, eine Ursache sei damit nicht belegt. Den Faktor 60 ❓ nennt die Zusammenfassung nicht.",
      q=L("Hibbeln 2002, über PubMed", HIBBELN)),
 dict(th="Omega-3", f="0:36", st="o", a="5 % der Deutschen nehmen Omega-3-Präparate, aber 50 % der Norweger und Finnen. [Gesprächspartner]",
      s="❓ Die Statistik wird im Gespräch nicht benannt und ist noch nicht gefunden."),
 dict(th="Enquete", f="0:01", st="g", a="Nehls war Sachverständiger der Enquete-Kommission des Bundestags zur Corona-Zeit.",
      s="Stimmt. Der Bundestag führt ihn als Sachverständigen der Kommission „Aufarbeitung der Corona-Pandemie und Lehren für zukünftige pandemische Ereignisse“.",
      q=L("Deutscher Bundestag", BT)),
]
# ---------- weitere Quellen und Punkte (Bau 03.12.2026; Recherche zum Teil durch einen Helfer, siehe grenzwerte_fakten_helfer.json) ----------
BT_ENQ = "https://www.bundestag.de/dokumente/textarchiv/2025/kw28-de-enquete-corona-1097380"
BPB_UA = "https://www.bpb.de/kurz-knapp/lexika/handwoerterbuch-politisches-system/511480/untersuchungsausschuesse/"
BT_DH = "https://bundestag.de/resource/blob/196186/5a3df2ef61eb240a8166b1cae202cedb/Kapitel_08_10_Enquete-Kommissionen.pdf"
PROT12 = "https://www.bundestag.de/resource/blob/1146218/2025-12-15_12-Sitzung.pdf"
BT_KW51 = "https://www.bundestag.de/dokumente/textarchiv/2025/kw51-pa-enquete-12-sitzung-1128850"
AEBL = "https://www.aerzteblatt.de/news/bnd-bericht-zu-corona-ursprung-merkel-weist-vorwurf-der-vertuschung-zuruck"
CORR = "https://correctiv.org/?p=71342"
HOUSE = "https://oversight.house.gov/release/final-report-covid-select-concludes-2-year-investigation-issues-500-page-final-report-on-lessons-learned-and-the-path-forward/"
EP_COVI = "https://www.europarl.europa.eu/news/en/press-room/20221003IPR42120/covid-19-debate-with-the-pharmaceutical-industry"
EMA = "https://www.ema.europa.eu/de/news/ema-recommends-first-covid-19-vaccine-authorisation-eu"
FULLFACT = "https://fullfact.org/health/coronavirus-vaccine-pfizer-transmission-test/"
MMWR = "https://www.cdc.gov/mmwr/volumes/70/wr/mm7031e2.htm"
CDC_ST = "https://archive.cdc.gov/www_cdc_gov/media/releases/2021/s0730-mmwr-covid-19.html"
BREG12 = "https://www.bundesregierung.de/breg-de/service/archiv-bundesregierung/impfangebot-12-jahre-1947904"
NATO_HAAG = "https://www.nato.int/en/about-us/official-texts-and-resources/official-texts/2025/06/25/the-hague-summit-declaration"
ZDF = "https://www.zdfheute.de/politik/deutschland/wehretat-bundeswehr-verteidigung-haushalt-anstieg-100.html"
HIB22 = "https://www.bundestag.de/presse/hib/kurzmeldungen-905352"
HIB26 = "https://www.bundestag.de/presse/hib/kurzmeldungen-1178320"
BMF_ST = "https://www.bundesfinanzministerium.de/Monatsberichte/Ausgabe/2025/11/Inhalte/Kapitel-2-Analysen/2-1-steuerschaetzung-oktober-2025.html?nn=237786"
NATO_PDF = "https://nato.int/content/dam/nato/webready/documents/finance/def-exp-2025-en.pdf"
HIB_VD = "https://www.bundestag.de/webarchiv/presse/hib/2020_06/702206-702206"
RAB15 = "https://bmcpublichealth.biomedcentral.com/articles/10.1186/s12889-015-2016-7"
VZNRW = "https://www.verbraucherzentrale.nrw/faq/lebensmittel/lithiumorotat-40582"
WHO96 = "https://www.who.int/publications/i/item/9241561734"
EU_NF = "https://food.ec.europa.eu/safety/novel-food/decisions-terminating-procedure_en"
EFSA12 = "https://www.efsa.europa.eu/en/press/news/120727"
ALTM = "https://www.altmetric.com/details/89401426/twitter/page:20"
HD24 = "https://www.heidelberg24.de/deutschland/vitamin-d-corona-gesundheit-infektion-coronavirus-schutz-covid-19-forschung-kassel-hna-zr-90042738.html"
COL16 = D("10.1136/bmj.h6704"); COL17 = D("10.1377/hlthaff.2016.1231"); JOLL = D("10.1136/bmj-2022-071230")
RAB18 = D("10.1186/s12889-018-5769-y"); KESS = D("10.1001/jamapsychiatry.2017.2362"); UTAD = D("10.1186/s40303-016-0018-8"); POST = D("10.1093/ndt/gfac340")

P = [p for p in P if not (p["f"] == "0:25" and p["st"] == "o") and not (p["th"] == "Omega-3" and p["st"] == "o")]
for p in P: p.pop("top", None)
P += [
 dict(th="Enquete", f="0:02", st="t", top=1, a="Die Enquete-Kommission ist kein Untersuchungsausschuss: Geladene müssen nicht kommen und nicht unter Eid aussagen. Sie kam, weil der Untersuchungsausschuss der AfD abgelehnt wurde.",
      s="Der Unterschied stimmt: Ein Untersuchungsausschuss kann Zeugen zum Erscheinen und zur Aussage zwingen, eine Enquete-Kommission nicht. Der Bundestag setzte die Kommission am 10.07.2025 auf Antrag von CDU/CSU und SPD ein und lehnte am selben Tag den AfD-Antrag auf einen Untersuchungsausschuss ab (146 Ja, 450 Nein). Dass sie deswegen kam, steht in den Quellen nicht.",
      q=L("Bundestag, Juli 2025", BT_ENQ) + " · " + L("bpb: Untersuchungsausschüsse", BPB_UA) + " · " + L("Datenhandbuch des Bundestags", BT_DH)),
 dict(th="Enquete", f="0:11", st="t", top=1, a="Jens Spahn sagte in der Kommission, die Herkunft des Virus sei für die Bewältigung egal, und es sei „nie um Fremdschutz“ gegangen.",
      s="Laut Wortprotokoll vom 15.12.2025 sagte Spahn, die Herkunft habe für ihn als Minister einen „überschaubaren Unterschied“ gemacht; ein Laborursprung sei bis heute nicht erwiesen. Zur Impfung: Ziel der Entwicklung sei der Schutz vor schweren Verläufen gewesen, nie der Schutz Dritter vor Ansteckung. Der Kern deckt sich; das Wort „egal“ fiel so nicht.",
      q=L("Wortprotokoll der 12. Sitzung, S. 16–18", PROT12) + " · " + L("Bundestag, Dezember 2025", BT_KW51)),
 dict(th="Enquete", f="0:13", st="t", a="[Gesprächspartner] Der BND teilte der Bundesregierung schon 2020 mit, das Virus stamme mit 80–95 % Wahrscheinlichkeit aus einem Labor.",
      s="So berichteten es „Zeit“ und „Süddeutsche Zeitung“ am 12.03.2025; das Kanzleramt sei persönlich unterrichtet worden. Eine amtliche Bestätigung des Inhalts liegt in den geprüften Quellen nicht vor. Das Kanzleramt ließ die Hinweise Ende 2024 von Wissenschaftlern prüfen; die Sprecherin von Angela Merkel wies den Vorwurf der Vertuschung zurück.",
      q=L("Ärzteblatt, 13.03.2025", AEBL)),
 dict(th="Enquete", f="0:06", st="t", a="Christian Drosten sagte 2014 in der „Wirtschaftswoche“ sinngemäß, die PCR sei so empfindlich, dass sie auch Gesunde als Fälle zählt und so eine Pandemie vortäuscht.",
      s="Das Interview erschien am 16.05.2014 und betraf MERS in Saudi-Arabien. Drosten nannte die PCR sehr empfindlich und erklärte den Anstieg der Fallzahlen damit, dass plötzlich auch Menschen ohne Beschwerden getestet und gezählt wurden; er riet zur engeren Falldefinition. Ob sich das auf 2020 übertragen lässt, wird verschieden gesehen: Die Rechercheredaktion Correctiv verneint es, Nehls sieht einen Widerspruch [seine Sicht].",
      q=L("Correctiv, mit Link zum Interview", CORR)),
 dict(th="Enquete", f="0:14", st="t", a="Anfang 2020 verabredeten Forscher um Fauci und Drosten in einer Telefonkonferenz, gegen die Labor-These vorzugehen; E-Mails zeigten, dass sie intern anders dachten.",
      s="Der Abschlussbericht des Corona-Unterausschusses im US-Repräsentantenhaus (Dezember 2024, Bericht der republikanischen Mehrheit) hält einen Laborursprung für am wahrscheinlichsten und schreibt, Fauci habe das Fachpapier „Proximal Origin“ angestoßen. Die Demokraten im Ausschuss bewerteten das anders. Eine Teilnahme Drostens an der Telefonkonferenz und der Wortlaut der E-Mails sind in den hier geöffneten Quellen nicht belegt ❓.",
      q=L("US-Repräsentantenhaus, Dezember 2024", HOUSE)),
 dict(th="Enquete", f="0:16", st="t", a="[Gesprächspartner] Eine Pfizer-Managerin sagte bei einer Anhörung auf EU-Ebene, man habe nie erforscht, ob die Impfung die Weitergabe verhindert.",
      s="Am 10.10.2022 sagte Janine Small (Pfizer) im Corona-Sonderausschuss des EU-Parlaments, vor der Markteinführung sei das nicht getestet worden. Die Zulassungsstudie prüfte den Schutz vor Erkrankung mit Beschwerden (95 %). Die EMA schrieb am 21.12.2020, ob auch Ansteckungen ohne Beschwerden verhindert werden, müssten weitere Studien zeigen.",
      q=L("EU-Parlament, 10.10.2022", EP_COVI) + " · " + L("EMA, 21.12.2020", EMA) + " · " + L("Full Fact", FULLFACT)),
 dict(th="Enquete", f="0:17", st="t", a="Die CDC veröffentlichte im Mai/Juni 2021 einen Ausbruch in Massachusetts: gleich viel Virus bei Geimpften und Ungeimpften, mehr Geimpfte auf der Intensivstation; danach wieder Masken für Geimpfte.",
      s="Der Bericht erschien am 30.07.2021: 469 Fälle, 74 % vollständig geimpft, ähnliche Ct-Werte (22,8 und 21,5). Von 5 Krankenhausfällen waren 4 geimpft; Intensivfälle nennt der Bericht nicht, Todesfälle gab es keine. Die Maskenempfehlung kam am 27.07.2021. Die Autoren schreiben, die Daten erlaubten keinen Schluss auf die Wirksamkeit der Impfung, weil in dem Bezirk 69 % geimpft waren.",
      q=L("CDC, Wochenbericht MMWR", MMWR) + " · " + L("CDC, Erklärung vom 30.07.2021", CDC_ST)),
 dict(th="Enquete", f="0:10", st="t", a="Die STIKO war gegen die Impfung von Kindern und Schwangeren; Spahn trieb sie politisch voran.",
      s="Für 12- bis 17-Jährige ohne Vorerkrankung gab es bis zum 16.08.2021 keine allgemeine Empfehlung der STIKO. Die Gesundheitsminister von Bund und Ländern beschlossen am 02.08.2021 Impfangebote für alle ab 12 Jahren, mit ärztlicher Aufklärung; die STIKO folgte am 16.08.2021 auf Grundlage neuer Daten. Für Schwangere ab dem zweiten Schwangerschaftsdrittel und für Stillende sprach sie die Empfehlung am 10.09.2021 aus; veröffentlicht wurde sie am 17.09.2021 (Epidemiologisches Bulletin 38/2021). Bis dahin galt sie nur für Schwangere mit Vorerkrankungen oder erhöhtem Risiko, nach ärztlicher Beratung.",
      q=L("Bundesregierung, August 2021", BREG12) + " · " + L("Ärzteblatt, 10.09.2021", AEB_SCHW) + " · " + L("RKI, Epidemiologisches Bulletin 38/2021", RKI38)),
 dict(th="Lithium", f="0:25", st="o", a="Die Deutschen nehmen im Schnitt nur ein Dreißigstel Milligramm Lithium am Tag auf.",
      s="❓ Bundesweite Daten zur Lithium-Zufuhr in Deutschland wurden nicht gefunden. Die Verbraucherzentrale spricht von sehr geringen Mengen aus Wasser und Nahrung. Eine niederländische Messung an Nierentransplantierten fand im Tagesurin im Median rund 0,02 mg [eigene Umrechnung aus 3,03 Mikromol] – eine ähnliche Größenordnung, aber keine Zahl für Deutschland.",
      q=L("Verbraucherzentrale NRW", VZNRW) + " · " + L("Post u. a. 2023, über PubMed", POST)),
 dict(th="Lithium", f="0:26", st="t", a="Die WHO führt Lithium nicht bei den möglicherweise essenziellen, sondern bei den „hochtoxischen“ Spurenelementen.",
      s="Der WHO-Bericht von 1996 teilt 19 Spurenelemente in drei Gruppen: lebensnotwendig, wahrscheinlich lebensnotwendig und „möglicherweise giftig“ – wobei Stoffe der dritten Gruppe in kleinen Mengen auch lebensnotwendige Aufgaben haben können. Das Inhaltsverzeichnis führt Lithium als eigenes Kapitel hinter Fluorid, Blei, Cadmium, Quecksilber, Arsen und Aluminium und vor Zinn – also bei den acht Elementen der dritten Gruppe [eigene Zuordnung nach dem Inhaltsverzeichnis: 6 + 5 + 8 = 19]. Das Wort „hochtoxisch“ steht in der Beschreibung der WHO nicht; der Wortlaut des Lithium-Kapitels ❓ wurde nicht eingesehen.",
      q=L("WHO, Übersicht zum Bericht von 1996", WHO96) + " · " + L("Inhaltsverzeichnis des Berichts (Bibliothekskatalog)", WHO96_TOC)),
 dict(th="Lithium", f="0:28", st="o", a="Die Hirnliga warnt ältere Menschen in Briefen vor Lithium und bittet zugleich um Spenden.",
      s="❓ Ein solches Schreiben oder eine Stellungnahme der Hirnliga zu Lithium wurde bei der Suche nicht gefunden."),
 dict(th="Lithium", f="0:23", st="o", a="Die EU-Kommission antwortete auf die Anfragen: Die EFSA müsse erst bewerten; nötig seien Anträge und Studien.",
      s="❓ Die Anfragen und Antworten selbst wurden nicht gefunden. Belegt ist: Die Kommission beendete am 27.03.2026 ein Zulassungsverfahren für Lithiumorotat als neuartiges Lebensmittel ohne Zulassung; einen Grund nennt ihre Liste nicht. Das BVL warnte im September 2026, Lebensmittel mit zugesetztem Lithium dürften nicht verkauft werden.",
      q=L("EU-Kommission, beendete Verfahren", EU_NF) + " · " + L("Verbraucherzentrale NRW", VZNRW) + " · " + L("Pharmazeutische Zeitung", PZ)),
 dict(th="Lithium", f="0:24", st="t", a="Wer deutlich weniger als 1 mg Lithium am Tag aufnimmt, entwickelt eher eine Demenz.",
      s="Eine dänische Auswertung von 2017 mit rund 74.000 Demenzkranken fand: Bei mehr als 15 Mikrogramm Lithium je Liter Trinkwasser war Demenz um 17 % seltener als bei 2–5, bei 5–10 dagegen häufiger. Die Autoren schließen andere Einflüsse des Wohnorts nicht aus. Gemessen wurde der Gehalt im Wasser, keine Tagesmenge von 1 mg.",
      q=L("Kessing u. a. 2017, über PubMed", KESS)),
 dict(th="Geld", f="0:31", st="g", a="[Gesprächspartner] In Mexiko ist der Verbrauch von Softdrinks durch die Zuckersteuer deutlich gesunken.",
      s="Mexiko erhebt seit dem 01.01.2014 einen Peso je Liter. Die Käufe besteuerter Getränke lagen 2014 um 5,5 bis 6 % und 2015 um 9,7 % unter dem erwarteten Wert, bei ärmeren Haushalten stärker. Es sind Beobachtungsdaten aus den Einkäufen von Haushalten.",
      q=L("Colchero u. a. 2016", COL16) + " · " + L("Colchero u. a. 2017, beide über PubMed", COL17)),
 dict(th="Geld", f="0:32", st="t", a="Die Mehrwertsteuer auf frisches Obst, Gemüse und Kartoffeln bringt rund 2 Mrd. Euro im Jahr.",
      s="2022 schätzte die Bundesregierung die Mindereinnahmen bei 0 % auf Obst, Gemüse und Hülsenfrüchte auf rund 2 Mrd. Euro. Im Mai 2026 nannte sie 1,5 Mrd. Euro für Obst und 2,0 Mrd. Euro für Gemüse und Kartoffeln, zusammen 3,5 Mrd. Euro.",
      q=L("Bundestag, hib 392/2022", HIB22) + " · " + L("Bundestag, hib 402/2026", HIB26)),
 dict(th="Geld", f="0:32", st="o", a="Rund 27 Cent mehr je Softdrink würden diese Mehrwertsteuer ersetzen.",
      s="❓ Die Rechnung wird im Gespräch nicht hergeleitet und ist hier nicht nachgerechnet; dafür fehlt die verkaufte Menge."),
 dict(th="Geld", f="0:33", st="t", top=1, a="Die NATO hat 5 % der Wirtschaftsleistung für die Rüstung durchgesetzt; für Deutschland sind das 2030 rund 183,7 Mrd. Euro im Jahr.",
      s="Beschlossen wurden am 25.06.2025 in Den Haag 5 % bis 2035: mindestens 3,5 % für die Kernverteidigung und bis zu 1,5 % für verteidigungsnahe Ausgaben wie Infrastruktur. Die Bundesregierung plante im Juni 2025 für 2029 mit 152,8 Mrd. Euro (3,5 %). Die Zahl 183,7 Mrd. Euro steht im Finanzplan der Bundesregierung bis 2030 als Verteidigungsetat für das Jahr 2030 (Berichte vom Juli 2026). Sie gehört zum Ziel von 3,5 % für die Kernverteidigung, das Deutschland schon 2029 erreichen will – nicht zu den vollen 5 %.",
      q=L("NATO, Erklärung von Den Haag", NATO_HAAG) + " · " + L("ZDFheute, 23.06.2025", ZDF) + " · " + L("ESUT, Juli 2026: Finanzplan bis 2030", ESUT) + " · " + L("Tagesspiegel: Fünf Zahlen zum Haushalt", TSP)),
 dict(th="Geld", f="0:34", st="t", a="Das sind 47 bis 48 Cent von jedem Steuer-Euro.",
      s="Gemessen an allen Steuereinnahmen von Bund, Ländern und Gemeinden (2025: rund 991 Mrd. Euro; Schätzung für 2030: rund 1.155 Mrd. Euro) wären 183,7 Mrd. Euro etwa 16 bis 19 Cent je Euro [eigene Rechnung]. Auf die Steuern des Bundes allein bezogen passt die Zahl: Auf den Bund entfielen 2025 rund 390 Mrd. Euro; 183,7 Mrd. Euro sind davon rund 47 % [eigene Rechnung]. Dabei stehen Ausgaben des Jahres 2030 neben Einnahmen des Jahres 2025; die Steuern des Bundes für 2030 ❓ wurden nicht abgerufen.",
      q=L("BMF, Steuerschätzung Oktober 2025", BMF_ST) + " · " + L("Bundesregierung zur Steuerschätzung, Oktober 2025", BREG_ST)),
 dict(th="Geld", f="0:34", st="g", a="[Gesprächspartner] Derzeit gibt Deutschland rund 2 % der Wirtschaftsleistung für Verteidigung aus.",
      s="Passt: Die NATO nennt für 2024 geschätzt 2,0 % (2014: 1,16 %; 2023: 1,61 %). Die Planung der Bundesregierung für 2025 lag bei 2,4 %.",
      q=L("NATO, Verteidigungsausgaben 2014–2025", NATO_PDF) + " · " + L("ZDFheute, 23.06.2025", ZDF)),
 dict(th="Omega-3", f="0:36", st="o", a="[Gesprächspartner] 5 % der Deutschen nehmen Omega-3-Präparate, aber 50 % der Norweger und Finnen.",
      s="❓ Die Statistik wird im Gespräch nicht benannt und wurde nicht gefunden."),
 dict(th="Omega-3", f="0:42", st="t", a="Nehls’ Töchter nahmen in der Schwangerschaft 4 g Omega-3 am Tag; der Gesprächspartner empfahl 3 g.",
      s="Die EFSA sah 2012 bei Erwachsenen bis 5 g EPA und DHA am Tag aus Präparaten keine Sicherheitsbedenken; eine Obergrenze legte sie mangels Daten nicht fest. Als ausreichend für Herz und Kreislauf nennt sie 250 mg am Tag. Eine eigene Angabe für Schwangere steht auf der geprüften Seite nicht ❓.",
      q=L("EFSA, 27.07.2012", EFSA12)),
 dict(th="Vitamin D", f="0:51", st="g", a="Karl Lauterbach schrieb im September 2020 auf Twitter, Studien zeigten bei Vitamin-D-Mangel mehr Ansteckungen und schwerere Verläufe.",
      s="Einen solchen Beitrag gab es: Lauterbach schrieb zu einer US-Studie über Vitamin D und Corona-Tests, Vitamin-D-Mangel sei auch bei anderen Infektionen ein Risikofaktor und schwäche die Abwehr. Wortlaut und genaues Datum sind hier nicht am Original geprüft ❓.",
      q=L("Altmetric, Beiträge zur Studie", ALTM) + " · " + L("heidelberg24", HD24)),
 dict(th="Vitamin D", f="0:51", st="t", a="Die AfD beantragte im Juni 2020 im Bundestag, Vitamin D breit zu messen und die Versorgung zu bezuschussen; alle anderen lehnten ab.",
      s="Den Antrag gab es (Drucksache 19/20118, Juni 2020): Abwehrkräfte mit Vitamin D stärken, über die Folgen eines Mangels aufklären, die Versorgung verbessern. Breite Messungen und ein Zuschuss stehen in der Kurzmeldung des Bundestags nicht; Der Gesundheitsausschuss empfahl am 01.07.2020 die Ablehnung – mit den Stimmen von CDU/CSU, SPD, FDP, Linken und Grünen gegen die AfD. Die Abstimmung im Plenum ❓ wurde nicht nachgelesen.",
      q=L("Bundestag, hib 645/2020", HIB_VD) + " · " + L("Antrag, Drucksache 19/20118", BT20118) + " · " + L("Beschlussempfehlung, Drucksache 19/20709", BT20709)),
 dict(th="Vitamin D", f="0:51", st="u", a="Dass Vitamin D vor Ansteckung und schwerem Verlauf schützt, wurde „komplett ignoriert“.",
      s="Untersucht wurde es: Eine britische Studie mit Zufallszuteilung und 6.200 Teilnehmenden (CORONAVIT, 2022) bot Vitamin-D-Test und Präparat an und fand dadurch weder weniger Atemwegsinfekte noch weniger Covid-19. Zuvor hatten Beobachtungsstudien Zusammenhänge zwischen niedrigen Werten und schweren Verläufen gezeigt.",
      q=L("Jolliffe u. a. 2022, über PubMed", JOLL)),
]
_TOP = ("auf keiner Positivliste", "alle Kriterien eines essenziellen", "nur etwa 16 nmol/l", "Optimal sind 120–125", "rund 6.000 IE")
for p in P:
    if any(t in p["a"] for t in _TOP): p["top"] = 1
_RF = ["Enquete", "Lithium", "Geld", "Omega-3", "Vitamin D"]
P.sort(key=lambda p: (_RF.index(p["th"]), p["f"]))
zaehl = lambda th: {k: sum(1 for p in P if p["th"] == th and p["st"] == k) for k in "gtuo"}

# ---------- Reiter 1: Überblick ----------
kopf = {"typ": "folge", "k": K, "kompakt": True, "art": "Gespräch", "kanal": "Kanal Dr. Michael Nehls",
    "titel": "Vorsicht, Lithium und Vitamin D: Die Grenzwerte schaden", "gast": "Michael Nehls",
    "rolle": "im Gespräch mit einem Arzt und Buchautor ❓ (Name im Transkript nicht genannt)",
    "datum": "2026 ❓", "dauer": "54 Min.", "url": URL,
    "thema": "Corona-Enquete, Lithium und die EU, Zuckersteuer, Omega-3 und Vitamin D – mit seiner Kritik an den geltenden Grenz- und Referenzwerten.",
    "kacheln": [["5", "Themen"], [str(len(P)), "Abgleich-Punkte"], ["8", "Diagramme"], ["18", "Abschnitte"]],
    "wege": [[K + "ab", "📖", "Gespräch", "18 Abschnitte zum Aufklappen"], [K + "zeit", "🗓", "Zeitachse", "Ereignisse, Personen, Studien, Begriffe, Zahlen"], [K + "abgleich", "⚖️", "Abgleich", "alle Punkte, Diagramme, Prüfstand"]]}

kurz = abs_("⚡ In 30 Sekunden", [
    "**Lithium:** für Nehls lebensnotwendig, 1 mg am Tag genüge [seine Sicht]. In der EU ist es als Nahrungsergänzung nicht zugelassen.",
    "**Vitamin D:** Er zielt auf 120–125 nmol/l im Blut und nimmt 6.000 IE am Tag. DGE und BfR nennen 50 nmol/l und 800 IE.",
    "**Corona-Enquete:** für ihn keine Aufarbeitung, weil niemand unter Eid aussagen muss [seine Sicht].",
    "**Außerdem:** Zuckersteuer, Rüstungsausgaben, Omega-3 in der Schwangerschaft."])

themen = {"typ": "themenfelder", "k": K, "titel": "🧭 Worum es geht – fünf Themen",
    "text": "Der Balken zeigt die Anteile an 51 Minuten Gespräch (ohne Einstieg und Schluss). Karte antippen: Kernaussagen und Sprung ins Video.",
    "felder": [
     {"k": "enq", "satz": "Für Nehls ist die Kommission keine Aufarbeitung, sondern Öffentlichkeitsarbeit [seine Sicht].", "n": "Corona-Enquete im Bundestag", "i": "🏛️", "von": "0:01", "bis": "0:18", "kern": [
        "Die Kommission sei keine Aufarbeitung: Geladene müssten weder erscheinen noch unter Eid aussagen [seine Sicht].",
        "Je Fragerunde blieben fünf Minuten. Fragen und Antworten seien aber dokumentiert und öffentlich.",
        "Aus der Befragung von Jens Spahn gibt Nehls wieder: Der Ursprung des Virus sei „egal“, und es sei „nie um Fremdschutz“ gegangen. Was im Wortprotokoll steht, zeigt der Abgleich."],
      "st": zaehl("Enquete")},
     {"k": "li", "satz": "Lithium sei lebensnotwendig und werde zu Unrecht wie ein Gift behandelt [seine Sicht].", "n": "Lithium und die EU", "i": "⚗️", "von": "0:18", "bis": "0:31", "kern": [
        "Lithium erfülle alle Kriterien eines essenziellen Spurenelements; nötig sei etwa 1 mg am Tag [seine Sicht].",
        "Nach seinem Vortrag im EU-Parlament (Juni 2025) kam ein Antrag nicht auf die Tagesordnung; es folgten Anfragen an die EU-Kommission.",
        "Eine Harvard-Arbeit in „Nature“ (6. August 2025) verbindet Lithiummangel im Gehirn mit Alzheimer-Veränderungen.",
        "Die Warnung vor Giftigkeit hält er für unlogisch: In der Psychiatrie werde mehr als das Hundertfache gegeben."],
      "st": zaehl("Lithium")},
     {"k": "geld", "satz": "Zuckersteuer statt Mehrwertsteuer auf Gemüse; Kritik am 5-Prozent-Ziel der NATO [seine Sicht].", "n": "Zuckersteuer und Rüstung", "i": "💶", "von": "0:31", "bis": "0:36", "kern": [
        "Rund 27 Cent Abgabe je Softdrink könnten die Mehrwertsteuer auf Obst, Gemüse und Kartoffeln ersetzen, etwa 2 Mrd. Euro [seine Rechnung].",
        "Das 5-Prozent-Ziel der NATO bedeute für 2030 rund 184 Mrd. Euro im Jahr; die Gemüse-Mehrwertsteuer entspreche vier Tagen davon [seine Rechnung]."],
      "st": zaehl("Geld")},
     {"k": "o3", "satz": "Fast alle seien mit Omega-3 unterversorgt; Algenöl gehöre auf den Tisch [seine Sicht].", "n": "Omega-3", "i": "🐟", "von": "0:36", "bis": "0:44", "kern": [
        "Der Omega-3-Index liege in Deutschland bei 4–5 %; gut seien mindestens 8 %, aus seiner Sicht eher 11 %.",
        "Algenöl gehöre wie Olivenöl auf den Tisch, nicht in die Kapsel [seine Sicht].",
        "Wer in der Schwangerschaft keinen Fisch esse, habe ein 60-mal höheres Risiko für eine Wochenbettdepression [seine Angabe]."],
      "st": zaehl("Omega-3")},
     {"k": "vd", "satz": "Die 800 IE der DGE seien zu wenig; nötig seien Blutwerte um 120–125 nmol/l [seine Sicht].", "n": "Vitamin D", "i": "☀️", "von": "0:44", "bis": "0:52", "kern": [
        "Die 800 IE der DGE seien zu wenig: Ohne Sonne ergäben sie nur rund 16 nmol/l [seine Rechnung].",
        "Sein Ziel sind 120–125 nmol/l; dafür nehme er selbst rund 6.000 IE am Tag.",
        "Als Maßstab nennt er Maasai und Hadza (110–115 nmol/l) und eine Stillstudie mit 6.400 IE.",
        "Der Gesprächspartner nennt 100–150 nmol/l und für die meisten 5.000 IE am Tag."],
      "st": zaehl("Vitamin D")}]}

skala = {"typ": "skala", "titel": "☀️ Vitamin-D-Blutwert: Wer nennt welchen Wert?", "einheit": "nmol/l", "min": 0, "max": 175,
    "zonen": [{"bis": 30, "t": "unter 30: Mangel", "f": "#865324"}, {"bis": 50, "t": "30–50: suboptimal", "f": "#8a6d1a"},
              {"bis": 125, "t": "ab 50: angemessen", "f": "#006f79"}, {"t": "ab 125: mögliche Überversorgung", "f": "#605791"}],
    "marken": [
     {"w": 16, "art": "a", "t": "so viel brächten 800 IE ohne Sonne [Nehls’ Rechnung]"},
     {"w": 50, "art": "b", "t": "Zielwert von DGE und BfR; laut BfR mit 800 IE auch ohne Sonne erreichbar"},
     {"w": 115, "art": "b", "t": "Mittelwert bei Maasai und Hadza (im Gespräch: 110–115)"},
     {"von": 120, "bis": 125, "art": "a", "t": "Zielwert von Nehls"},
     {"von": 100, "bis": 150, "art": "a", "t": "Zielbereich des Gesprächspartners"},
     {"w": 148, "art": "b", "t": "schwangere Maasai (im Gespräch: rund 140)"}],
    "quelle": "Einteilung: " + L("Verbraucherzentrale, Tabelle nach RKI", VZD) + " · " + L("DGE", DGE) + " · " + L("BfR 2023", BFR23) + " · " + L("Luxwolda 2012", LUX12) + " und " + L("2013", LUX13) + ", über PubMed",
    "hinweis": "Die farbigen Bereiche sind die Einteilung der Fachstellen und beziehen sich auf die Knochen. Nehls begründet seinen höheren Zielwert mit Immunsystem und Gehirn [seine Sicht]."}

zufuhr = {"typ": "groessen", "titel": "☀️ Vitamin D am Tag: Empfehlungen und genannte Mengen", "einheit": "IE",
    "zeilen": [
     {"n": "Säugling: Schätzwert der DGE", "w": 400, "art": "b"},
     {"n": "Erwachsene ohne Sonne: Schätzwert der DGE", "w": 800, "art": "b", "u": "zugleich die Höchstmenge je Tagesdosis, die das BfR für Nahrungsergänzung empfiehlt"},
     {"n": "Obergrenze der EFSA für Erwachsene", "w": 4000, "art": "b", "u": "tolerierbare Gesamtzufuhr am Tag, 2023 bestätigt"},
     {"n": "Gesprächspartner: „die meisten Normalgewichtigen“", "w": 5000, "art": "a"},
     {"n": "Nehls selbst", "w": 6000, "art": "a"},
     {"n": "Stillstudie von 2015 (Dosis der Mutter)", "w": 6400, "art": "b", "u": "Studiendosis mit Blut- und Urinkontrollen, keine Empfehlung"}],
    "quelle": L("DGE", DGE) + " · " + L("BfR, Höchstmengen", BFRH) + " · " + L("EFSA 2023", EFSA) + " · " + L("Hollis u. a. 2015, über PubMed", HOLLIS),
    "hinweis": "IE = Internationale Einheiten am Tag; 40 IE entsprechen 1 Mikrogramm."}

lithium = {"typ": "groessen", "log": True, "titel": "⚗️ Lithium am Tag: drei Größenordnungen", "einheit": "mg",
    "zeilen": [
     {"n": "Zufuhr in Deutschland laut Nehls („ein Dreißigstel“)", "w": 0.033, "wt": "≈ 0,03 mg", "art": "a", "u": "❓ Verzehrsdaten dazu noch nicht geprüft"},
     {"n": "Vorschlag Schrauzer 2002 (vorläufig)", "w": 1, "wt": "1 mg", "art": "b", "u": "kein offizieller Referenzwert – die DGE nennt keinen"},
     {"n": "1 Retardtablette Lithiumcarbonat (450 mg)", "w": 84.7, "wt": "≈ 85 mg", "art": "b", "u": "12,2 mmol Lithium laut Fachinformation, in mg umgerechnet [Ergänzung]"},
     {"n": "Erhaltungstherapie, meist 2 Tabletten", "w": 169, "wt": "≈ 170 mg", "art": "b", "u": "nur ärztlich und mit Kontrolle des Blutspiegels"}],
    "quelle": L("Schrauzer 2002, über PubMed", SCHRAUZER) + " · " + L("Fachinformation Quilonum retard", FI) + " · " + L("Fachinformation Quilonorm (Österreich)", FIAT),
    "hinweis": "Die Abstände passen zur Aussage im Gespräch („mehr als das Hundertfache“). Ob 1 mg nötig ist, bleibt offen: Nehls sagt ja, die Fachstellen sehen dafür keinen Nachweis. Lithium hat eine geringe therapeutische Breite – kein Lithium ohne Arzt."}

BT_TEXT = "Hier steht nur, ob Gesagtes und Daten übereinstimmen – kein Urteil darüber, wer Recht hat. Punkt antippen: Daten und Quelle."
bilanz = {"typ": "bilanz", "k": K, "titel": "⚖️ Abgleich auf einen Blick", "text": BT_TEXT, "punkte": P, "zeige": 8, "mehr": "Alle %d Punkte mit Quellen" % len(P)}

faden = abs_("🔦 Aus Nehls’ Sicht – der rote Faden", [
    "[seine Sicht] Behörden schauen nur auf die Gefahr einer Überdosis und übersehen den Schaden durch Mangel – bei Lithium wie bei Vitamin D.",
    "[seine Sicht] Maßstab sollte die Natur sein: Blutwerte von Naturvölkern, die Muttermilch, die Ernährung der frühen Menschen.",
    "[seine Sicht] Politik und Fachgesellschaften seien an Aufklärung nicht interessiert, weder bei Corona noch bei Nährstoffen. Wie die Fachstellen ihre Werte begründen, steht im Abgleich."])

hinweis = hin("**Gesundheitsthemen:** Was im Gespräch gesagt wird, ist als „[seine Sicht]“ gekennzeichnet; daneben steht der Stand der Fachstellen. Das ist keine Empfehlung. Lithium und hoch dosiertes Vitamin D nur nach Rücksprache mit Ärztin oder Arzt. Die Bewertung bleibt bei dir.")

steck = tab(["🗂 Steckbrief", ""],
    ["Titel", "Vorsicht, Lithium und Vitamin D: Die Grenzwerte schaden"],
    ["Kanal", "Dr. Michael Nehls (YouTube) – " + L("Video ansehen", URL)],
    ["Gesprächspartner", "❓ im Transkript nicht genannt. Hinweise aus dem Gespräch: Arzt mit eigenen Patienten, lebt in der Schweiz, hat ein Buch über Omega-3 und eine Masterarbeit zu Vitamin D geschrieben, verschickt einen Newsletter."],
    ["Länge", "54 Min."],
    ["Datum", "2026 ❓ – im Transkript steht kein Datum (abgerufen am 03.12.2026); aufgenommen nach dem 15.12.2025, dem Tag der Befragung von Jens Spahn; die genannten 183,7 Mrd. Euro stehen im Finanzplan bis 2030, über den im Juli 2026 berichtet wurde"],
    ["Grundlage", "automatisch erzeugte Untertitel; Hörfehler sind berichtigt (z. B. „Litium“, „Enket“, „Hirnliger“)"],
    ["Weggelassen", "eine Bemerkung über das Privatleben eines Politikers [0:11], eine unbelegte Bemerkung über die Einkünfte eines Wissenschaftlers [0:07] und der Name eines Herstellers [0:39]"])

diagramme = {"typ": "diagramme", "titel": "📊 Die Zahlen auf einen Blick", "text": "Dunkelgrau: im Gespräch genannt. Farbig: Fachstellen und Studien.",
    "tafeln": [{"n": "Vitamin-D-Wert", "b": skala}, {"n": "Vitamin D am Tag", "b": zufuhr}, {"n": "Lithium", "b": lithium}]}
baum = {"typ": "baum", "titel": "🌳 Themenbaum des Gesprächs", "wurzel": "Grenzwerte im Gespräch",
  "unter": "Michael Nehls · eigener Kanal · 2026 ❓ · 54 Min.",
  "knoten": [
   {"t": "🏛️ Corona-Enquete", "k": [{"t": "Kein Untersuchungsausschuss [0:02]"}, {"t": "Fünf Minuten je Frage [0:05]"}, {"t": "Drosten und die PCR [0:06]"}, {"t": "Spahn: Labor, Fremdschutz [0:09]"}, {"t": "BND und Telefonkonferenz [0:13]"}, {"t": "Pfizer, CDC-Bericht [0:16]"}]},
   {"t": "⚗️ Lithium und die EU", "k": [{"t": "Antrag und Anfragen [0:19]"}, {"t": "Harvard-Arbeit in „Nature“ [0:22]"}, {"t": "1 mg am Tag [0:23]"}, {"t": "„Hochtoxisch“? Kochsalz-Vergleich [0:26]"}, {"t": "Hirnliga, Paracelsus [0:28]"}]},
   {"t": "💶 Zuckersteuer und Rüstung", "k": [{"t": "Mexiko, 27 Cent je Softdrink [0:31]"}, {"t": "Gemüse ohne Mehrwertsteuer [0:32]"}, {"t": "5 % für die NATO [0:33]"}, {"t": "47 Cent je Steuer-Euro [0:34]"}]},
   {"t": "🐟 Omega-3", "k": [{"t": "5 % gegen 50 % [0:36]"}, {"t": "Index 4–5 %, Ziel 8–11 % [0:37]"}, {"t": "Lebertran in Norwegen [0:38]"}, {"t": "Algenöl auf den Tisch [0:40]"}, {"t": "Schwangerschaft, „Faktor 60“ [0:42]"}]},
   {"t": "☀️ Vitamin D", "k": [{"t": "800 IE und die Faustformel [0:44]"}, {"t": "Ziel 120–125 nmol/l [0:46]"}, {"t": "Maasai, Hadza, Stillen [0:47]"}, {"t": "5.000 bis 6.000 IE [0:49]"}, {"t": "Corona, Lauterbach, AfD-Antrag [0:50]"}]}]}
klapp = lambda t, u, *b: {"typ": "klapp", "titel": t, "unter": u, "bloecke": list(b)}
faden["titel"] = "Drei Leitgedanken"
r1 = R(K, G + ": Überblick", kopf, kurz, themen, diagramme, bilanz, hinweis,
       klapp("🔦 Aus Nehls’ Sicht – der rote Faden", "sein Standpunkt in drei Sätzen", faden),
       klapp("🌳 Themenbaum und Skizzen", "Gliederung des Gesprächs, zwei Zeichnungen", baum,
             {"typ": "illu", "id": "grenzwerte_sonne", "titel": "Skizze: Vitamin D – vom Sonnenlicht zum Blutwert (schematisch)"},
             {"typ": "illu", "id": "grenzwerte_euweg", "titel": "Skizze: Lithium im EU-Parlament – Antrag und Anfrage (Darstellung laut Nehls, schematisch)"}),
       klapp("🗂 Steckbrief", "Kanal, Länge, Datum, Grundlage", steck))

# ---------- Reiter 2: Gespräch ----------
TH = [{"k": "enq", "n": "Corona-Enquete"}, {"k": "li", "n": "Lithium und die EU"}, {"k": "geld", "n": "Zuckersteuer und Rüstung"},
      {"k": "o3", "n": "Omega-3"}, {"k": "vd", "n": "Vitamin D"}, {"k": "r", "n": "Einstieg und Schluss"}]
ABG = "{{a:nehls-" + K + "abgleich|Abgleich}}"
aufrufe = {"typ": "groessen", "titel": "👁 Aufrufe der Enquete-Sitzungen laut Nehls", "einheit": "Aufrufe",
    "zeilen": [
     {"n": "Bundestagskanal: ganze Sitzung, nach einer Woche", "w": 1000, "wt": "≈ 1.000", "art": "a"},
     {"n": "Ausschnitte bei der AfD", "w": 75000, "wt": "50.000–100.000", "art": "a"},
     {"n": "Nehls’ eigener Kanal, in wenigen Tagen", "w": 350000, "wt": "300.000–400.000", "art": "a"}],
    "hinweis": "Alle drei Angaben stammen aus dem Gespräch [0:07–0:08] und sind nicht geprüft ❓."}
o3skala = {"typ": "skala", "titel": "🐟 Omega-3-Index: genannte Werte und Einteilung", "einheit": "%", "min": 0, "max": 12,
    "zonen": [{"bis": 4, "t": "bis 4 %: sehr niedrig", "f": "#865324"}, {"bis": 6, "t": "über 4 bis 6 %: niedrig", "f": "#8a6d1a"},
              {"bis": 8, "t": "über 6 bis 8 %: mittel", "f": "#376393"}, {"t": "über 8 %: hoch", "f": "#006f79"}],
    "marken": [
     {"w": 2, "art": "a", "t": "darunter gebe es keine Messwerte [Nehls]"},
     {"von": 4, "bis": 5, "art": "a", "t": "Deutschland laut Nehls"},
     {"w": 8, "art": "a", "t": "„ideal mindestens 8 %“ [Nehls]"},
     {"w": 11, "art": "a", "t": "Nehls’ eigene Vermutung für den besten Wert"},
     {"von": 0, "bis": 4, "art": "b", "t": "Europa in der weltweiten Übersicht von 2016"}],
    "quelle": "Einteilung und Europa-Wert: " + L("Stark u. a. 2016, über PubMed", STARK),
    "hinweis": "Der Omega-3-Index ist der Anteil von EPA und DHA an den Fettsäuren der roten Blutkörperchen. Die Einteilung stammt aus der Übersichtsarbeit; einen amtlichen Zielwert gibt es nicht."}
vdstatus = {"typ": "groessen", "titel": "☀️ Vitamin-D-Blutwerte der Erwachsenen in Deutschland", "einheit": "%",
    "zeilen": [
     {"n": "unter 30 nmol/l (Mangel)", "w": 15, "wt": "rund 15 %", "art": "b"},
     {"n": "30 bis unter 50 nmol/l (suboptimal)", "w": 41, "wt": "41 %", "art": "b"},
     {"n": "ab 50 nmol/l (angemessen)", "w": 44, "wt": "rund 44 %", "art": "b"},
     {"n": "davon über 75 nmol/l", "w": 9, "wt": "9 %", "art": "b", "u": "Nehls’ Zielwert von 120–125 nmol/l liegt noch darüber"}],
    "quelle": L("Verbraucherzentrale, nach Daten des RKI", VZD),
    "hinweis": "Die Anteile stammen aus der bundesweiten Untersuchung des RKI; wie alt die Messungen sind, steht im Prüfstand."}

def A(titel, von, bis, th, liste, dazu=None):
    liste = [re.sub(r"\s*\[\d:\d\d(?:–\d:\d\d)?\](?=[.!?]?$)", "", liste[0])] + liste[1:]   # die Kopfzeile bekommt den Sprung von selbst
    b = {"typ": "abschnitt", "titel": "%s [%s–%s]" % (titel, von, bis), "th": th, "liste": liste}
    if dazu: b["dazu"] = dazu
    return b

AB = [
 A("🎬 Vorschau-Ausschnitt und Begrüßung", "0:00", "0:01", "r", [
    "Das Video beginnt mit einem Ausschnitt aus dem späteren Lithium-Teil [0:25]. Danach begrüßt der Gesprächspartner Nehls: Man habe schon mehrere Gespräche über Vitamin D, Omega-3 und Lithium geführt, heute solle es „ein bisschen politischer“ werden.",
    "📌 Er zählt auf, wo Nehls zuletzt aufgetreten sei: Interview bei Tucker Carlson, Gespräch mit US-Gesundheitsminister Kennedy, Enquete-Kommission des Bundestags, Vortrag auf EU-Ebene [0:01].",
    "❓ Die Auftritte bei Carlson und Kennedy sind hier nicht geprüft. Den Vortrag hielt Nehls nicht vor der EU-Kommission, sondern im EU-Parlament – das berichtigt er selbst [0:19]."]),
 A("🏛️ Enquete-Kommission statt Untersuchungsausschuss", "0:01", "0:04", "enq", [
    "Hat die Kommission zur Aufarbeitung beigetragen? Nehls verneint: Aufarbeitung sei das „auf keinen Fall“ gewesen und auch nicht beabsichtigt [seine Sicht].",
    "📌 Zur Entstehung [seine Sicht]: Die AfD habe einen Untersuchungsausschuss gewollt. Der sei abgelehnt worden; die Kommission sei das, was man dem entgegengestellt habe [0:02].",
    "📌 Den Unterschied erklärt er am US-Kongress: Dort müsse ein Geladener erscheinen und unter Eid aussagen. In der Enquete könnten Geladene wegbleiben, Fragen offen lassen und sogar lügen, ohne Folgen [0:02–0:03].",
    "💬 „Ich habe es mal despektierlich Kaspertheater genannt.“ [0:03]",
    "📌 Eingeladen habe ihn die AfD-Gruppe, die „akribische Vorarbeit“ leiste. Er betont: Er sei kein Mitglied der AfD und wäre auch auf Einladung von CDU, CSU oder Grünen gekommen [0:03–0:04].",
    "📌 Als Arzt gehe es ihm um Vorbeugung: Was muss geschehen, damit so etwas nicht noch einmal passiert? Das sei nicht das Ziel der Kommission [seine Sicht] [0:04].",
    "🔗 Auftrag und Rechte der Kommission laut Bundestag: " + ABG + "."]),
 A("⏱️ Fünf Minuten je Frage; Drosten und der PCR-Test", "0:04", "0:09", "enq", [
    "Der Gesprächspartner nennt die Kommission ein „stumpferes Schwert“ als den Untersuchungsausschuss. Einen Vorteil sieht er: Fragen und Antworten sind dokumentiert und im Netz einsehbar [0:04–0:05].",
    "📌 Je Runde blieben fünf Minuten für Fragen an Geladene wie Spahn, Drosten oder Lauterbach. Viele ließen die Zeit verstreichen [seine Sicht] [0:05].",
    "💬 „Die warten einfach nur auf den Gong.“ [0:06]",
    "📌 Bei Christian Drosten habe er die Zeit deshalb genutzt, um dessen frühere Aussagen vorzutragen: 2014, zur MERS-Welle, habe Drosten in der „Wirtschaftswoche“ sinngemäß gesagt, die PCR sei so empfindlich, dass sie auch Gesunde als Fälle zähle [0:06–0:07].",
    "📌 Nehls’ Folgerung: Dieses Prinzip habe Drosten 2020 selbst verletzt [seine Sicht] [0:07].",
    "📌 Aufrufe [seine Angaben]: Die dreistündige Sitzung habe auf dem Bundestagskanal nach einer Woche rund 1.000 Aufrufe gehabt, Ausschnitte bei der AfD 50.000 bis 100.000, sein eigener Kanal 300.000 bis 400.000 in wenigen Tagen. Das Interesse sei inzwischen „fast weg“ [0:07–0:08].",
    "📌 Der Gesprächspartner lobt die Fragen von Nehls und von Professor Homburg [0:09]."], [aufrufe]),
 A("🧬 Spahn: Laborursprung und Kinderimpfung", "0:09", "0:12", "enq", [
    "Nehls befragte den früheren Gesundheitsminister Jens Spahn. Zwei Antworten nennt er „ein extremes Highlight“ [0:09].",
    "📌 Erstens: Spahn sei laut seinem eigenen Buch früh informiert worden, dass das Virus aus einem Labor stammen könnte. Er habe geantwortet, für die Bewältigung sei die Herkunft egal [Nehls’ Wiedergabe] [0:09–0:10].",
    "📌 Nehls widerspricht: Bei einem konstruierten Virus könne der Bauplan Eigenschaften enthalten, die man noch nicht kenne; mit der Impfung sei der Bauplan des Spike-Proteins gespritzt worden [seine Sicht] [0:10].",
    "📌 Zweitens fragte er nach der Impfung von Kindern und Schwangeren: Die STIKO sei dagegen gewesen, Spahn habe sie politisch vorangetrieben [seine Sicht]. Spahns Antwort laut Nehls: weil Eltern und Jugendliche es wollten [0:10–0:11].",
    "💬 „Es ging ja nie um Fremdschutz.“ – so gibt Nehls Spahn wieder [0:11].",
    "📌 Für Nehls steht das im Gegensatz zur 2G-Regel, die mit dem Schutz anderer begründet worden sei. In einem Gericht oder Untersuchungsausschuss hätte die Aussage Folgen [seine Sicht] [0:12].",
    "🔗 Wortlaut aus der Sitzung und Zeitleiste der STIKO: " + ABG + "."]),
 A("🔬 BND, Labor-These und die Telefonkonferenz 2020", "0:12", "0:16", "enq", [
    "Der Gesprächspartner ergänzt: Der BND habe der Bundesregierung schon 2020 mitgeteilt, das Virus stamme mit 80 bis 95 % Wahrscheinlichkeit aus einem Labor [0:13].",
    "📌 Hätten die Menschen das gewusst, wären Maßnahmen und Zustimmung anders verlaufen – darin sind sich beide einig [ihre Sicht] [0:13].",
    "📌 Nehls zur Gain-of-Function-Forschung: Viren im Labor zu bauen, um sich auf sie vorzubereiten, ergebe nur Sinn, wenn genau diese Variante später auch auftrete [seine Sicht] [0:13–0:14].",
    "📌 Ende Januar, Anfang Februar 2020 hätten sich Forscher in einer Telefonkonferenz verabredet, gegen die Labor-These vorzugehen. Er nennt Anthony Fauci und für Deutschland Christian Drosten [seine Sicht] [0:14].",
    "📌 Freigeklagte E-Mails zeigten, dass Beteiligte intern einen Laborursprung für wahrscheinlich hielten und öffentlich das Gegenteil sagten [seine Sicht] [0:15]. Der Gesprächspartner fügt an, man habe erwogen, das FBI zu informieren [0:15].",
    "📌 Nehls verweist auf einen eigenen Vortrag von 15 Minuten im Bundestag, außerhalb der Kommission [0:15].",
    "🔗 Was zu BND-Einschätzung, Telefonkonferenz und E-Mails belegt ist: " + ABG + "."]),
 A("🛡️ Fremdschutz: Pfizer im EU-Parlament, CDC-Bericht", "0:16", "0:18", "enq", [
    "Der Gesprächspartner: Auf dem Fremdschutz habe ein großer Teil der Corona-Maßnahmen beruht [0:16].",
    "📌 Eine Pfizer-Managerin habe bei einer Anhörung auf EU-Ebene gesagt, man habe nie untersucht, ob die Impfung die Weitergabe verhindert [Wiedergabe des Gesprächspartners] [0:16].",
    "📌 Nehls: Es habe früh Hinweise gegen einen Fremdschutz gegeben. Die US-Behörde CDC habe einen Ausbruch in Massachusetts veröffentlicht – gleich viel Virus bei Geimpften und Ungeimpften (PCR-Zyklen um 20), mehr Geimpfte auf der Intensivstation [seine Wiedergabe] [0:17].",
    "📌 Danach habe die CDC auch Geimpften wieder Masken empfohlen, „im Mai, Juni 2021“. In Deutschland sei das nicht angekommen [seine Sicht] [0:17].",
    "🔗 Datum, Zahlen und Einschränkungen des CDC-Berichts: " + ABG + "."]),
 A("🇪🇺 EU-Parlament: Antrag und Anfragen zu Lithium", "0:18", "0:21", "li", [
    "Überleitung: im Bundestag fünf Minuten, im EU-Parlament ein langer Vortrag über Lithium. Nehls stellt klar, dass er nicht vor der EU-Kommission sprach, sondern im Parlament – inzwischen zweimal [0:18–0:19].",
    "📌 Stand laut Nehls: zwei Anträge und drei Anfragen von Abgeordneten [0:19].",
    "📌 Sein „Königsweg“ ist die Anerkennung als lebensnotwendig: Lithium erfülle alle Kriterien eines essenziellen Spurenelements, werde aber nicht anerkannt und sei verboten, weil es auf keiner Positivliste stehe [seine Sicht] [0:19–0:20].",
    "💬 „Das ist ja alles verboten, was nicht offiziell erlaubt ist.“ [0:20]",
    "📌 Sein Vergleich: Das sei, als würde man Magnesium, Selen oder Zink plötzlich verbieten [seine Sicht] [0:20].",
    "📌 Der erste Antrag sei gleich nach seinem anderthalbstündigen Vortrag gestellt worden. Im Gesundheitsausschuss kam er nicht auf die Tagesordnung – „damit ist es de facto abgelehnt“ [0:20–0:21].",
    "📌 Deshalb der zweite Weg: Anfragen. Darauf müsse die EU-Kommission binnen sechs Wochen antworten [0:21].",
    "📚 [Ergänzung] Lithium steht nicht in der EU-Richtlinie 2002/46/EG; das BVL warnt vor solchen Produkten ([Pharmazeutische Zeitung](" + PZ + ")). Mehr im " + ABG + "."]),
 A("🧠 Die Harvard-Arbeit in „Nature“", "0:21", "0:23", "li", [
    "Während der Wartezeit erschien am 6. August 2025 eine Arbeit der Harvard-Universität in „Nature“. Nehls hat sich das Datum gemerkt, „weil es so wichtig war“ [0:21–0:22].",
    "📌 Inhalt laut Nehls: Lithium habe eine natürliche Aufgabe im Gehirn. Senke man es bei Mäusen um 50 %, entstünden Veränderungen wie bei schnellerem Altern und Alzheimer; gleiche man den Mangel aus, verschwänden sie [0:22].",
    "📌 Bei verstorbenen Alzheimer-Patienten sei von etwa 26 untersuchten Mineralstoffen nur Lithium deutlich mit der Krankheit verbunden gewesen [0:22–0:23]. ❓ Die Zahl 26 ist nicht geprüft.",
    "📌 Das bestätige, was er 2016 in seiner „Unified Theory of Alzheimer’s“ geschrieben habe: Lithium sei für das Gehirn lebensnotwendig [seine Sicht] [0:23].",
    "📚 [Ergänzung] Die Arbeit ([Aron u. a. 2025, über PubMed](" + ARON + ")) nennt Lithium-Ersatz einen möglichen Ansatz; die Versuche liefen an Mäusen. Die Verbraucherzentrale hält einen Schutz vor Demenz beim Menschen bislang für nicht belegt."]),
 A("⚗️ Antwort der EU und das eine Milligramm", "0:23", "0:26", "li", [
    "Die Antwort der EU-Kommission gibt Nehls so wieder: Die EFSA müsse erst bewerten; nötig seien Anträge und klinische Studien, weil Lithium giftig sein könne [0:23].",
    "📌 1 mg am Tag gelte als nötige Menge. Schon 2002 habe ein „eminenter Forscher“ 1 mg als Tagesmenge vorgeschlagen [0:23–0:24]. 📚 Gemeint ist Gerhard Schrauzer.",
    "📌 Begründung aus der Menschheitsgeschichte: Meeresmuscheln seien Grundnahrung gewesen; damit komme man auf etwa 1 mg am Tag [seine Sicht] [0:24].",
    "📌 Weniger Lithium erhöhe die Wahrscheinlichkeit einer Demenz. Alzheimer habe aber viele Ursachen; ein einzelner Stoff heile nicht („Gesetz des Minimums“) [seine Sicht] [0:24].",
    "💬 Behörden hätten nichts Besseres zu tun, als „den Mangel an Lithium in der Bevölkerung zu verwalten“ [0:25].",
    "📌 Im zweiten Vortrag im EU-Parlament habe er die Harvard-Arbeit erläutert [0:25].",
    "📌 Die Deutschen nähmen im Schnitt nur ein Dreißigstel dieses Milligramms auf. Wo mehr Lithium im Trinkwasser sei, sinke die Sterblichkeit, und viele Krankheiten gingen zurück [seine Angaben] [0:25–0:26]."], [lithium]),
 A("☠️ „Hochtoxisch“? Kochsalz-Vergleich, Hirnliga, Paracelsus", "0:26", "0:31", "li", [
    "Nehls über die WHO: Sie sehe Hinweise auf eine Rolle bei Herz-Kreislauf-Krankheiten und Einweisungen in die Psychiatrie und halte Lithium nach Tierversuchen für wahrscheinlich lebensnotwendig. Sie führe es aber nicht unter den „möglicherweise essenziellen“, sondern unter den giftigen Spurenelementen [seine Wiedergabe] [0:26].",
    "📌 Sein Gegenargument: Auch Wasser und Kochsalz sind in großer Menge giftig. Jedes wirksame Spurenelement lasse sich überdosieren [0:26–0:27].",
    "💬 „Heißt das jetzt, wir müssen Kochsalz verbieten?“ [0:27]",
    "📌 Die Hirnliga schreibe ältere Menschen an, warne vor Lithium und bitte zugleich um Spenden für klinische Studien [seine Wiedergabe]. Er nennt das „böse“ [0:28].",
    "📌 Der Gesprächspartner zitiert Paracelsus aus Einsiedeln: Allein die Dosis macht das Gift. Ärzte hätten Respekt vor Lithium, weil in der Psychiatrie nahe an der Giftgrenze behandelt werde – mit mehr als dem Hundertfachen von 1 mg [0:28–0:29].",
    "📌 Nehls’ Gedankenspiel: Würde Kochsalz hoch dosiert als Arznei zugelassen, müsste es nach derselben Logik aus den Supermärkten verschwinden [0:29–0:30]. Der Gesprächspartner stellt klar: ein erfundenes Beispiel, Kochsalz wirkt nicht gegen Schizophrenie [0:31].",
    "📌 Sein Schluss: Die EU-Kommission lasse sich nicht überzeugen und habe doch Macht über die Bürger [seine Sicht] [0:30].",
    "📚 [Ergänzung] Lithium-Arzneien haben eine geringe therapeutische Breite; der Blutspiegel wird überwacht ([Fachinformation](" + FI + ")). Kein Lithium ohne Arzt."]),
 A("🥤 Zuckersteuer und Mehrwertsteuer auf Gemüse", "0:31", "0:33", "geld", [
    "Der Gesprächspartner: In Deutschland werde gerade eine Zuckersteuer diskutiert – aus seiner Sicht wegen der Einnahmen, nicht wegen der Gesundheit. Mexiko habe sie seit Langem; der Verbrauch von Softdrinks sei deutlich gesunken [0:31].",
    "📌 Nehls hat für sein Buch „Die Alzheimer-Lüge“ gerechnet: Rund 27 Cent mehr je Softdrink würden reichen, um frisches Obst, Gemüse und Kartoffeln von der Mehrwertsteuer zu befreien [seine Rechnung] [0:32].",
    "📌 Diese Mehrwertsteuer (7 %) bringe etwa 2 Mrd. Euro im Jahr [seine Angabe] [0:32–0:33].",
    "📌 Wichtig ist ihm der Tausch im selben Bereich: ungesunde Lebensmittel teurer, gesunde billiger [0:33].",
    "📌 Das Buch sei vergriffen und werde nach 15 Jahren überarbeitet [0:32]."]),
 A("🪖 Fünf Prozent für die Rüstung", "0:33", "0:36", "geld", [
    "Nehls stört, dass die NATO 5 % des Bruttoinlandsprodukts für die Rüstung durchgesetzt habe [seine Sicht] [0:33].",
    "📌 [seine Rechnung] Für 2030 ergebe das 183,7 Mrd. Euro im Jahr. Die Gemüse-Mehrwertsteuer von 2 Mrd. Euro entspreche vier Tagen dieses Etats [0:33–0:34].",
    "📌 Der Gesprächspartner stellt klar: Gemeint sind 5 % der gesamten Wirtschaftsleistung, nicht des Bundeshaushalts. Derzeit liege Deutschland bei rund 2 % [0:34].",
    "📌 [seine Rechnung] Auf den Steuer-Euro gerechnet seien das 47 bis 48 Cent, also fast die Hälfte [0:34–0:35].",
    "💬 „Wer in Gottes Namen soll uns denn bedrohen hier?“ [0:35]",
    "📌 Der Gesprächspartner: Geld für Rüstung fehle bei Bahn, Krankenhäusern, Kitas und Brücken. Dagegen müssten Millionen demonstrieren [seine Sicht] [0:35–0:36].",
    "📚 [Ergänzung] Nachgerechnet: 183,7 Mrd. Euro geteilt durch 365 Tage sind rund 0,5 Mrd. Euro am Tag; vier Tage ergeben 2 Mrd. Euro. Die Rechnung geht in sich auf. Die amtlichen Zahlen stehen im " + ABG + "."]),
 A("🐟 Omega-3: Index, Lebertran, Algenöl", "0:36", "0:41", "o3", [
    "Der Gesprächspartner nennt eine Statistik: 5 % der Deutschen nähmen Omega-3-Präparate, aber 50 % der Norweger und Finnen [0:36].",
    "📌 Nehls: Es sollten 100 % sein. Der Mangel mindere Hirnleistung, seelische Widerstandskraft und den Mut, für seine Rechte einzutreten [seine Sicht] [0:36–0:37].",
    "📌 Zahlen [seine Angaben]: Omega-3-Index in Deutschland 4–5 %, bei Veganern oft niedriger. Gut seien mindestens 8 %; er vermutet eher 11 %, weil die Plazenta diesen Wert anstrebe. Unter 2 % gebe es keine Messwerte – das sei wohl nicht mit dem Leben vereinbar [0:37–0:38].",
    "📌 Warum Norwegen? Seine Vermutung: Lebertran wurde gegen Rachitis gegeben, also wegen Vitamin D; das Omega-3 kam mit [0:38–0:39].",
    "📌 Der Gesprächspartner sah auf einem norwegischen Schiff Fischöl- und Vitamin-D-Kapseln am Frühstücksbuffet: Dort gelte das als Nahrung, nicht als Arznei [0:39].",
    "📌 Nehls zu seinem Buch „Die Algenöl-Revolution“: Fischöl reiche nicht für die Weltbevölkerung. Algenöl gehöre in der Flasche auf den Tisch, nicht in die Kapsel [seine Sicht] [0:39–0:40].",
    "💬 „Es muss wie Olivenöl auf dem Tisch stehen.“ [0:40]",
    "📌 Der Gesprächspartner: Der Durchschnittsmensch brauche einen Teelöffel Algenöl am Tag, ersatzweise vier Kapseln [seine Angabe] [0:41]."], [o3skala]),
 A("🤰 Omega-3 in der Schwangerschaft", "0:41", "0:44", "o3", [
    "Nehls: Seine beiden Töchter hätten in der Schwangerschaft 4 g Omega-3 am Tag genommen, vor allem in der zweiten Hälfte, wenn der Kopf des Kindes wächst [0:42].",
    "📌 Der Gesprächspartner habe Schwangeren 3 g empfohlen. Er rät, den Omega-3-Index vor der Zeugung, zu Beginn und drei Monate vor der Geburt zu messen; Ziel seien 8–11 % für Mutter und Kind [seine Sicht] [0:42].",
    "📌 Bei Mangel werde zuerst das Kind versorgt, die Mutter gerate in den Mangel – bei Vitamin D sei es ebenso [seine Sicht] [0:42–0:43].",
    "📌 Nehls: Das wirke auf den Hippocampus der Mutter und fördere die Wochenbettdepression. Eine Studie habe einen „Faktor 60“ zwischen Frauen mit und ohne Fisch gezeigt [seine Angabe] [0:43].",
    "💬 „Faktor 60 ist unfassbar.“ [0:43]",
    "📚 [Ergänzung] Die bekannte Arbeit dazu ([Hibbeln 2002, über PubMed](" + HIBBELN + ")) vergleicht 22 Länder, nicht einzelne Frauen. Mengen in der Schwangerschaft bitte mit Ärztin oder Arzt besprechen; was DGE und EFSA nennen, steht im " + ABG + "."]),
 A("☀️ Vitamin D: 800 IE und die Faustformel", "0:44", "0:47", "vd", [
    "Die Frage: Die DGE empfiehlt Erwachsenen 800 IE am Tag – warum reicht das aus Nehls’ Sicht nicht? [0:44]",
    "📌 Seine Faustformel aus dem Buch „Alzheimer ist heilbar“: Rund 50 IE am Tag heben den Blutwert um 1 nmol/l – nicht ganz geradlinig [0:44].",
    "📌 Die DGE nennt er einen steuerbegünstigten Verein, den im Wesentlichen der Staat bezahle; wessen Interessen sie vertrete, wisse er nicht [seine Sicht] [0:45].",
    "📌 Die 800 IE gälten laut DGE für den Fall, dass die Haut selbst nichts bildet. Wer lange keine Sonne sehe, komme damit nach seiner Faustformel nur auf 16 nmol/l [seine Rechnung] [0:45].",
    "📌 Für die Knochen würden 50 nmol/l genannt, „manche sagen sogar 75“ [0:45–0:46].",
    "💬 „Es ist wie ein Tropfen auf den heißen Stein.“ [0:46]",
    "📌 Für Immunsystem und Gehirn brauche es mehr: 120–125 nmol/l. Er selbst nehme dafür rund 6.000 IE am Tag, seine Familie ähnlich, mit gelegentlicher Messung [0:46–0:47].",
    "📚 [Ergänzung] Das BfR schreibt dagegen, mit 800 IE lasse sich auch ohne Sonne im Allgemeinen 50 nmol/l erreichen ([BfR 2023](" + BFR23 + "))."], [skala]),
 A("🌍 Naturvölker, Stillen und 6.000 IE", "0:47", "0:50", "vd", [
    "Nehls: Die Natur sei ihm als Ratgeber wichtiger als eine vom Staat bezahlte Stelle [seine Sicht] [0:47].",
    "📌 Hadza und Maasai hätten ohne Präparate 110–115 nmol/l, in der Schwangerschaft 140 [0:47–0:48].",
    "📌 Stillen: Ein Säugling brauche rund 500 IE am Tag. Nehme die Mutter etwa 6.400 IE, bekomme das Kind diese Menge über die Milch – das zeige eine Studie von 2015 [0:48].",
    "📌 Seine Folgerung: Schon in der Steinzeit habe die Sonne über die Haut etwa 6.000 IE geliefert [seine Sicht] [0:49].",
    "📌 Der Gesprächspartner: Bei seinen Patienten ziele er auf 100–150 nmol/l (40–60 ng/ml), „besser in der Nähe von 150“. Die meisten Normalgewichtigen bräuchten dafür 5.000 IE am Tag, Übergewichtige und Schwangere mehr; ab und zu messen [seine Sicht] [0:49–0:50].",
    "📚 [Ergänzung] Die EFSA nennt 4.000 IE am Tag als tolerierbare Obergrenze, auch für Schwangere und Stillende ([EFSA 2023](" + EFSA + ")). Die Autoren der Maasai-Messung schreiben, ob dieser Wert bei westlicher Lebensweise der beste sei, sei ungewiss."], [zufuhr]),
 A("🦠 Corona, Lauterbach-Brief und der AfD-Antrag", "0:50", "0:52", "vd", [
    "Der Gesprächspartner: Laut Metaanalysen seien ab 125 nmol/l (50 ng/ml) keine Corona-Toten mehr beobachtet worden [0:50].",
    "📌 Nehls: Karl Lauterbach habe ihm im Oktober 2022 geschrieben, er sorge sich um seine Gesundheit, er möge sich impfen lassen. Nehls antwortete mit einem offenen Brief [seine Angabe] [0:50–0:51]. ❓ Der Briefwechsel ist hier nicht geprüft.",
    "📌 Lauterbach habe im September 2020 getwittert, es wundere ihn nicht, dass Studien bei Vitamin-D-Mangel mehr Ansteckungen und schwerere Verläufe zeigen [seine Wiedergabe] [0:51].",
    "💬 „Da war plötzlich nur noch die Impfung die einzige Alternative.“ [0:51]",
    "📌 Die AfD habe im Juni 2020 im Bundestag beantragt, Vitamin D breit zu messen und die Versorgung zu bezuschussen; alle anderen hätten abgelehnt [seine Wiedergabe] [0:51–0:52].",
    "📚 [Ergänzung] Die Arbeit hinter der Aussage zu 125 nmol/l ([Borsche u. a. 2021, über PubMed](" + BORSCHE + ")) hat den Nullpunkt errechnet, nicht beobachtet. Was große Studien mit Zufallszuteilung ergaben, steht im " + ABG + "."]),
 A("🗣️ Vorwurf der AfD-Nähe, Schlusswort", "0:52", "0:54", "r", [
    "Der Gesprächspartner: Für AfD-Positionen in seinem Newsletter habe er „richtig Prügel“ bekommen [0:52].",
    "📌 Sein Gegenbeispiel: Würde die AfD das Zähneputzen empfehlen, höre man damit auch nicht auf [0:52].",
    "📌 Nehls: Bei Medscape habe ein deutscher Diabetologe die Vitamin-D-Gabe mit nationalsozialistischem Gedankengut in Verbindung gebracht [seine Wiedergabe] [0:52]. ❓ nicht geprüft",
    "📌 Schlusswort: die Bitte, das Video zu teilen und zu besprechen [0:53]."])]
T = [(re.search(r"\[(\d:\d\d)–", b["titel"]).group(1), re.search(r"–(\d:\d\d)\]", b["titel"]).group(1), re.sub(r"^\S+\s|\s\[.*$", "", b["titel"]), b["th"]) for b in AB]
r2 = R(K + "ab", G + ": Gespräch",
       txt("Das Band zeigt die Themen im Zeitverlauf. Abschnitt antippen: Kernaussagen 📌, kurze Zitate 💬, Ergänzungen 📚 und Offenes ❓. Wo es passt, steht das Diagramm gleich im Abschnitt. Zeitangaben springen ins Video."),
       {"typ": "gespraech", "dauer": "0:54", "themen": TH, "teile": [{"von": a, "bis": b, "t": t, "th": th} for a, b, t, th in T]},
       *AB)

# ---------- Reiter 3: Zeitachse und Verzeichnisse ----------
def Z(z, j, t, f="", e=False): return {"z": z, "j": j, "t": t, "f": ("[%s]" % f) if f else "", "e": e}
zeit = {"typ": "zeitachse", "titel": "🗓 Zeitachse – Ereignisse, die im Gespräch vorkommen", "eintraege": [
    Z("16. Jh.", 1538, "Paracelsus: Allein die Dosis macht das Gift – so zitiert ihn der Gesprächspartner.", "0:28"),
    Z("2002", 2002, "Gerhard Schrauzer schlägt 1 mg Lithium am Tag als vorläufige Tagesmenge vor.", "0:23"),
    Z("2002", 2002, "Ländervergleich von Hibbeln: mehr Fisch, seltener Wochenbettdepression. Im Gespräch ohne Namen als Studie mit „Faktor 60“.", "0:43", True),
    Z("2008–2011", 2008, "Das RKI misst bundesweit die Vitamin-D-Blutwerte von Erwachsenen (DEGS1) – die bisher letzte bundesweite Messung.", "", True),
    Z("2012 und 2013", 2012, "Veröffentlichungen zu Vitamin-D-Werten bei Maasai und Hadza in Tansania: im Mittel 115 nmol/l, bei Schwangeren 148.", "0:47"),
    Z("1. Januar 2014", 2014, "Mexiko führt eine Abgabe von einem Peso je Liter auf gezuckerte Getränke ein.", "0:31", True),
    Z("16. Mai 2014", 2014, "Interview von Christian Drosten zur MERS-Welle in der „Wirtschaftswoche“.", "0:06"),
    Z("2015", 2015, "Stillstudie von Hollis: 6.400 IE Vitamin D für die Mutter versorgen das Kind über die Milch.", "0:48"),
    Z("2016", 2016, "Nehls veröffentlicht seine „Unified Theory of Alzheimer’s Disease“.", "0:23"),
    Z("2020", 2020, "Der BND hält laut späteren Medienberichten einen Laborunfall für die wahrscheinlichste Ursache der Pandemie.", "0:13"),
    Z("Anfang Februar 2020", 2020, "Telefonkonferenz von Forschern zum Ursprung des Virus (laut Nehls) ❓ – in den hier geöffneten Quellen nicht belegt.", "0:14"),
    Z("Juni 2020", 2020, "Antrag der AfD im Bundestag zu Vitamin D (Drucksache 19/20118).", "0:51"),
    Z("September 2020", 2020, "Beitrag von Karl Lauterbach auf Twitter zu Vitamin-D-Mangel und Infektionen.", "0:51"),
    Z("21. Dezember 2020", 2020, "Die EMA empfiehlt die Zulassung des ersten Corona-Impfstoffs; ob er Ansteckungen ohne Beschwerden verhindert, sei noch zu klären.", "", True),
    Z("30. Juli 2021", 2021, "Die US-Behörde CDC veröffentlicht den Ausbruch in Massachusetts; drei Tage zuvor empfahl sie Masken auch für Geimpfte. Nehls nennt „Mai, Juni 2021“.", "0:17"),
    Z("2. August 2021", 2021, "Die Gesundheitsminister beschließen Impfangebote für alle ab 12 Jahren; die STIKO empfiehlt sie allgemein am 16. August.", "0:10", True),
    Z("Oktober 2021", 2021, "Arbeit von Borsche u. a. zu Vitamin D und Corona-Sterblichkeit; im Gespräch ohne Namen als „Metaanalyse“.", "0:50", True),
    Z("10. Oktober 2022", 2022, "Anhörung im Corona-Sonderausschuss des EU-Parlaments mit Janine Small (Pfizer).", "0:16"),
    Z("Oktober 2022", 2022, "Brief von Karl Lauterbach an Nehls und dessen offener Antwortbrief (laut Nehls) ❓.", "0:50"),
    Z("12. März 2025", 2025, "„Zeit“ und „Süddeutsche Zeitung“ berichten über die BND-Einschätzung von 2020.", "", True),
    Z("Juni 2025", 2025, "Nehls spricht im EU-Parlament über Lithium; Abgeordnete stellen danach einen Antrag (laut Nehls).", "0:21"),
    Z("25. Juni 2025", 2025, "NATO-Gipfel in Den Haag: 5 % der Wirtschaftsleistung bis 2035.", "0:33"),
    Z("10. Juli 2025", 2025, "Der Bundestag setzt die Enquete-Kommission zur Corona-Pandemie ein und lehnt den Untersuchungsausschuss der AfD ab.", "0:02"),
    Z("6. August 2025", 2025, "„Nature“ veröffentlicht die Harvard-Arbeit zu Lithium und Alzheimer.", "0:22"),
    Z("1. Dezember 2025", 2025, "Die Enquete-Kommission befragt Christian Drosten (10. Sitzung).", "0:06", True),
    Z("15. Dezember 2025", 2025, "Die Enquete-Kommission befragt Jens Spahn (12. Sitzung).", "0:09", True),
    Z("27. März 2026", 2026, "Die EU-Kommission beendet ein Zulassungsverfahren für Lithiumorotat ohne Zulassung.", "", True),
    Z("September 2026", 2026, "Das BVL warnt vor Nahrungsergänzungsmitteln mit Lithium.", "", True)]}
personen = tab(["👤 Person", "Wer / was", "Rolle im Gespräch", "Fundstelle"],
    ["Michael Nehls", "Arzt, Molekulargenetiker, Autor; Sachverständiger der Enquete-Kommission", "Gast auf dem eigenen Kanal", "[0:00]"],
    ["Gesprächspartner ❓", "Name im Transkript nicht genannt; Arzt, lebt in der Schweiz, Autor eines Omega-3-Buchs", "stellt die Fragen, bringt eigene Zahlen ein", "[0:01]"],
    ["Jens Spahn", "Bundesgesundheitsminister 2018–2021", "von Nehls in der Kommission befragt", "[0:09]"],
    ["Christian Drosten", "Virologe, Charité", "in der Kommission befragt; Interview von 2014", "[0:06]"],
    ["Karl Lauterbach", "Bundesgesundheitsminister 2021–2025", "Brief an Nehls, Beitrag zu Vitamin D", "[0:50]"],
    ["Anthony Fauci", "früherer Leiter des US-Instituts NIAID", "Beispiel für Aussagen unter Eid; Telefonkonferenz 2020", "[0:02, 0:14]"],
    ["Professor Homburg", "im Gespräch nur mit Nachnamen; weiterer Sachverständiger ❓", "seine Fragen werden gelobt", "[0:09]"],
    ["Janine Small 📚", "Pfizer-Managerin; im Gespräch ohne Namen", "Anhörung im EU-Parlament 2022", "[0:16]"],
    ["Gerhard Schrauzer 📚", "Chemiker; im Gespräch „eminenter Forscher“", "schlug 2002 1 mg Lithium am Tag vor", "[0:23]"],
    ["Paracelsus", "Arzt des 16. Jahrhunderts, geboren bei Einsiedeln", "„Die Dosis macht das Gift“", "[0:28]"],
    ["Tucker Carlson, Robert F. Kennedy Jr.", "US-Moderator; US-Gesundheitsminister", "frühere Gespräche mit Nehls (laut Gesprächspartner) ❓", "[0:01]"],
    ["Ursula von der Leyen, Angela Merkel", "EU-Kommissionspräsidentin; frühere Bundeskanzlerin", "nur am Rand erwähnt", "[0:19, 0:12]"],
    ["Maasai und Hadza", "Völker in Tansania", "Maßstab für den „natürlichen“ Vitamin-D-Wert [seine Sicht]", "[0:47]"])
studien = tab(["📚 Studie oder Schrift", "Worum es geht", "Fundstelle", "Link"],
    ["Aron u. a., „Nature“ 2025", "Lithium im Gehirn und Alzheimer; Versuche an Mäusen, Gewebe Verstorbener", "[0:22]", L("über PubMed", ARON)],
    ["Schrauzer 2002", "vorläufiger Vorschlag: 1 mg Lithium am Tag", "[0:23]", L("über PubMed", SCHRAUZER)],
    ["Nehls 2016, „Unified Theory of Alzheimer’s Disease“", "Alzheimer als Folge mehrerer Mängel im Lebensstil; in der Zusammenfassung kommt Lithium nicht vor", "[0:23]", L("über PubMed", UTAD)],
    ["WHO 1996, Spurenelemente", "Einteilung in drei Gruppen", "[0:26]", L("WHO", WHO96)],
    ["Drosten, „Wirtschaftswoche“ 2014", "Interview zur MERS-Welle und zur PCR", "[0:06]", L("Correctiv mit Link", CORR)],
    ["CDC, Wochenbericht vom 30.07.2021", "Ausbruch in Barnstable County, Massachusetts", "[0:17]", L("CDC", MMWR)],
    ["Luxwolda u. a. 2012 und 2013", "Vitamin-D-Werte bei Maasai und Hadza", "[0:47]", L("2012", LUX12) + " · " + L("2013, über PubMed", LUX13)],
    ["Hollis u. a. 2015", "Stillstudie mit 6.400 IE für die Mutter", "[0:48]", L("über PubMed", HOLLIS)],
    ["Hibbeln 2002 📚", "Fischverzehr und Wochenbettdepression in 22 Ländern", "[0:43]", L("über PubMed", HIBBELN)],
    ["Borsche u. a. 2021 📚", "Vitamin D und Corona-Sterblichkeit", "[0:50]", L("über PubMed", BORSCHE)],
    ["Bücher von Nehls", "„Die Alzheimer-Lüge“, „Alzheimer ist heilbar“, „Die Algenöl-Revolution“; das Lithium-Buch nennt er ohne Titel", "[0:20, 0:32, 0:39, 0:44]", "–"],
    ["Buch von Jens Spahn", "„Wir werden einander viel verzeihen müssen“ 📚 – Nehls nennt den Titel ungefähr", "[0:09]", "–"])
begriffe = tab(["📖 Begriff", "Erklärung", "Fundstelle"],
    ["Enquete-Kommission", "Gremium des Bundestags aus Abgeordneten und Sachverständigen; berät und berichtet, kann aber niemanden zur Aussage zwingen", "[0:02]"],
    ["Untersuchungsausschuss", "Gremium des Bundestags mit Rechten ähnlich einem Gericht: Zeugen müssen erscheinen und aussagen", "[0:02]"],
    ["Fremdschutz", "Schutz anderer vor Ansteckung, im Unterschied zum Schutz der geimpften Person selbst", "[0:11]"],
    ["Gain of Function", "Forschung, bei der Erreger im Labor neue Eigenschaften bekommen", "[0:13]"],
    ["PCR-Zyklen (Ct-Wert)", "Zahl der Vervielfältigungsrunden, bis der Test anschlägt; je niedriger, desto mehr Erbgut des Virus war in der Probe", "[0:17]"],
    ["2G", "Zugang nur für Geimpfte und Genesene", "[0:12]"],
    ["Positivliste", "Liste der Vitamine und Mineralstoffe, die in der EU in Nahrungsergänzungsmitteln erlaubt sind (Richtlinie 2002/46/EG)", "[0:20]"],
    ["Essenzielles Spurenelement", "Stoff, den der Körper in kleinsten Mengen braucht und nicht selbst bilden kann", "[0:19]"],
    ["EFSA", "Europäische Behörde für Lebensmittelsicherheit", "[0:23]"],
    ["Gesetz des Minimums", "Wachstum richtet sich nach dem knappsten Stoff; Nehls überträgt das auf das Gehirn [seine Sicht]", "[0:24]"],
    ["Hirnliga 📚", "Verein deutscher Alzheimer-Forscher", "[0:28]"],
    ["Omega-3-Index", "Anteil der Fettsäuren EPA und DHA in den roten Blutkörperchen, in Prozent", "[0:37]"],
    ["Wochenbettdepression", "Depression nach der Geburt (postpartale Depression)", "[0:43]"],
    ["IE", "Internationale Einheiten; bei Vitamin D sind 40 IE ein Mikrogramm", "[0:44]"],
    ["nmol/l und ng/ml", "zwei Einheiten für den Vitamin-D-Blutwert (25-OH-Vitamin D); 1 ng/ml sind 2,5 nmol/l", "[0:49]"],
    ["DGE", "Deutsche Gesellschaft für Ernährung, ein eingetragener Verein, der Referenzwerte veröffentlicht", "[0:45]"],
    ["Tolerierbare Obergrenze 📚", "Menge, die auf Dauer täglich als unbedenklich gilt; für Vitamin D laut EFSA 4.000 IE", "–"],
    ["STIKO", "Ständige Impfkommission beim RKI", "[0:10]"],
    ["BIP", "Bruttoinlandsprodukt: der Wert aller Waren und Dienste eines Jahres", "[0:34]"])
_ST = {"g": "deckt sich", "t": "teils", "u": "Unterschied", "o": "offen ❓", "": "nicht geprüft"}
zahlen = tab(["📊 Zahl im Gespräch", "Angabe", "Stand im Abgleich", "Fundstelle"],
    *[[n, w, _ST[s], "[%s]" % f] for n, w, s, f in [
    ("Fragezeit je Runde in der Kommission", "5 Minuten", "", "0:05"),
    ("Aufrufe: Bundestagskanal / AfD / Nehls’ Kanal", "rund 1.000 / 50.000–100.000 / 300.000–400.000", "", "0:08"),
    ("Labor-Wahrscheinlichkeit laut BND", "80–95 %", "t", "0:13"),
    ("PCR-Zyklen im CDC-Bericht", "um 20", "t", "0:17"),
    ("Anträge und Anfragen im EU-Parlament", "2 und 3", "o", "0:19"),
    ("Antwortfrist der EU-Kommission", "6 Wochen", "", "0:21"),
    ("Lithium-Absenkung im Mäuseversuch", "50 %", "g", "0:22"),
    ("Untersuchte Mineralstoffe", "etwa 26", "", "0:22"),
    ("Lithium-Tagesmenge", "1 mg", "g", "0:23"),
    ("Lithium-Zufuhr in Deutschland", "ein Dreißigstel Milligramm", "o", "0:25"),
    ("Lithium in der Psychiatrie", "mehr als das Hundertfache", "g", "0:29"),
    ("Aufschlag je Softdrink", "27 Cent", "o", "0:32"),
    ("Mehrwertsteuer auf Obst, Gemüse, Kartoffeln", "rund 2 Mrd. Euro", "t", "0:32"),
    ("NATO-Ziel", "5 % der Wirtschaftsleistung", "t", "0:33"),
    ("Verteidigung 2030", "183,7 Mrd. Euro", "t", "0:33"),
    ("Anteil am Steuer-Euro", "47–48 Cent", "t", "0:34"),
    ("Verteidigung heute", "rund 2 %", "g", "0:34"),
    ("Omega-3-Präparate: Deutschland / Norwegen, Finnland", "5 % / 50 %", "o", "0:36"),
    ("Omega-3-Index: Deutschland / Ziel / Nehls’ Vermutung", "4–5 % / mindestens 8 % / 11 %", "g", "0:37"),
    ("Omega-3 in der Schwangerschaft", "4 g (Töchter), 3 g (Gesprächspartner)", "t", "0:42"),
    ("Wochenbettdepression ohne Fisch", "Faktor 60", "t", "0:43"),
    ("Vitamin D laut DGE", "800 IE", "g", "0:44"),
    ("Faustformel", "50 IE je 1 nmol/l", "g", "0:44"),
    ("Blutwert mit 800 IE ohne Sonne", "16 nmol/l", "u", "0:45"),
    ("Zielwert Nehls / Gesprächspartner", "120–125 / 100–150 nmol/l", "u", "0:46"),
    ("Tagesmenge Nehls / Gesprächspartner", "6.000 / 5.000 IE", "u", "0:47"),
    ("Maasai und Hadza / schwanger", "110–115 / 140 nmol/l", "g", "0:47"),
    ("Stillstudie: Dosis der Mutter", "6.400 IE", "g", "0:48"),
    ("Keine Corona-Toten ab", "125 nmol/l", "t", "0:50")]])
r3 = R(K + "zeit", G + ": Zeitachse",
       txt("Oben die Ereignisse in zeitlicher Folge; Einträge mit 📚 sind Ergänzungen, die im Gespräch nicht oder ohne Namen vorkommen. Darunter vier Verzeichnisse zum Aufklappen."),
       zeit,
       klapp("👤 Personen", "13 Einträge", personen),
       klapp("📚 Studien und Schriften", "mit Fundstelle und Link", studien),
       klapp("📖 Begriffe", "von Enquete bis Omega-3-Index", begriffe),
       klapp("📊 Zahlen-Verzeichnis", "jede genannte Zahl mit dem Stand des Abgleichs", zahlen))

# ---------- Reiter 4: Abgleich ----------
vdstatus["zeilen"][0]["u"] = "nach den ursprünglichen Laborwerten 30,2 %; nach Angleichung der Messverfahren rund 15 %"
vdstatus["quelle"] = L("Verbraucherzentrale, nach Daten des RKI", VZD) + " · " + L("Rabenberg u. a. 2015", RAB15) + " · " + L("Rabenberg u. a. 2018, über PubMed", RAB18)
vdstatus["hinweis"] = "Gemessen in der RKI-Untersuchung DEGS1 von 2008 bis 2011 an rund 7.000 Erwachsenen. Eine neuere bundesweite Messung wurde nicht gefunden."
geld = {"typ": "groessen", "titel": "💶 Milliarden im Vergleich", "einheit": "Mrd. Euro",
    "zeilen": [
     {"n": "Mehrwertsteuer auf Obst, Gemüse, Kartoffeln laut Nehls", "w": 2, "wt": "2", "art": "a"},
     {"n": "dieselbe Steuer laut Bundesregierung (Mai 2026)", "w": 3.5, "wt": "3,5", "art": "b", "u": "1,5 für Obst, 2,0 für Gemüse und Kartoffeln"},
     {"n": "Wehretat 2025", "w": 62.4, "wt": "62,4", "art": "b"},
     {"n": "Verteidigung 2029 nach Planung (3,5 %)", "w": 152.8, "wt": "152,8", "art": "b"},
     {"n": "Verteidigung 2030 laut Nehls", "w": 183.7, "wt": "183,7", "art": "a", "u": "Verteidigungsetat 2030 im Finanzplan der Bundesregierung"}],
    "quelle": L("Bundestag, hib 402/2026", HIB26) + " · " + L("ZDFheute, 23.06.2025, nach Planung des BMF", ZDF),
    "hinweis": "Nehls’ Vergleich „vier Tage Verteidigung = ein Jahr Gemüse-Mehrwertsteuer“ geht mit seinen Zahlen rechnerisch auf [Ergänzung]."}
nato = {"typ": "kurs", "id": K + "-nato", "titel": "📈 Verteidigungsausgaben Deutschlands (% der Wirtschaftsleistung)",
    "reihen": [{"name": "Deutschland, Anteil am BIP", "kurz": "% BIP", "einheit": "% des BIP", "dez": 2, "hoeherGut": None,
                "punkte": [[2014, 1.16], [2015, 1.16], [2016, 1.18], [2017, 1.21], [2018, 1.23], [2019, 1.33], [2020, 1.49], [2021, 1.43], [2022, 1.48], [2023, 1.61], [2024, 2.0]]}],
    "hoeherGut": None, "vergleich": False,
    "quelle": L("NATO: Defence Expenditure of NATO Countries (2014–2025), Tabelle 3, Stand 03.06.2025", NATO_PDF) + " – abgerufen 03.12.2026",
    "hinweis": "Bezug zum Gespräch [0:34]: „wir sind jetzt gerade mal bei 2 %“. Der Wert für 2024 ist ein Schätzwert der NATO; berechnet in Preisen von 2021. Das Ziel von Den Haag sind 5 % bis 2035, davon 3,5 % für die Kernverteidigung."}
diagr4 = {"typ": "diagramme", "titel": "📊 Diagramme zum Abgleich", "text": "Dunkelgrau: im Gespräch genannt. Farbig: Fachstellen und Studien.",
    "tafeln": [{"n": "Vitamin-D-Wert", "b": skala}, {"n": "Vitamin D am Tag", "b": zufuhr}, {"n": "Versorgung", "b": vdstatus},
               {"n": "Lithium", "b": lithium}, {"n": "Omega-3", "b": o3skala}, {"n": "Geld", "b": geld}]}
PS = dict(pruefstand=True)
ps_text = dict(txt("**Gleicher Maßstab für beide Seiten.** Oben steht, was Daten und Fachstellen zu den Aussagen sagen. Hier steht, was auf Seiten von Staat, Behörden und Institutionen belegt ist – Entscheidungen, Lücken, spät Veröffentlichtes. Nur Punkte mit Quelle; die Bewertung bleibt bei dir."), **PS)
ps_staat = dict(tab(["🏛️ Staat und Institutionen im Prüfstand", "Was belegt ist 📚", "Quelle"],
    ["Übertragungsschutz bei der Zulassung", "Die EMA empfahl den ersten Corona-Impfstoff am 21.12.2020 mit 95 % Wirksamkeit gegen Erkrankung mit Beschwerden und hielt fest: Ob er auch Ansteckungen ohne Beschwerden verhindert, müssten weitere Studien zeigen.", L("EMA, 21.12.2020", EMA)],
    ["Ziel der Impfstoffentwicklung", "Jens Spahn sagte am 15.12.2025 in der Enquete-Kommission, Schutz Dritter vor Ansteckung sei nie Ziel der Entwicklung gewesen; Ziel sei der Schutz vor schweren Verläufen gewesen. Kindern sei die Impfung ohne Pflicht und auf Grundlage von Empfehlungen angeboten worden.", L("Wortprotokoll, 12. Sitzung", PROT12)],
    ["Impfangebot für Jugendliche", "Die Gesundheitsministerkonferenz beschloss am 02.08.2021 Impfangebote für alle 12- bis 17-Jährigen, als die STIKO die Impfung nur bei Vorerkrankung empfahl. Voraussetzung war ärztliche Aufklärung; am 16.08.2021 änderte die STIKO ihre Empfehlung auf Grundlage neuer Daten.", L("Bundesregierung", BREG12)],
    ["Masken auch für Geimpfte (USA)", "Die CDC empfahl am 27.07.2021 Masken in Innenräumen unabhängig vom Impfstatus, wo sich das Virus stark ausbreitete. Die Leiterin begründete das mit ähnlich hohen Virusmengen bei Geimpften im Ausbruch von Massachusetts; den Bericht dazu veröffentlichte die CDC drei Tage später.", L("CDC, 30.07.2021", CDC_ST)],
    ["BND-Einschätzung zum Ursprung", "Laut „Zeit“ und „Süddeutscher Zeitung“ (12.03.2025) lag dem Kanzleramt seit 2020 eine BND-Einschätzung zum wahrscheinlichen Laborursprung vor; öffentlich wurde sie fünf Jahre später. Das Kanzleramt ließ sie Ende 2024 von Wissenschaftlern prüfen; die Sprecherin von Angela Merkel wies den Vorwurf der Vertuschung zurück.", L("Ärzteblatt, 13.03.2025", AEBL)],
    ["Lithiumorotat als Lebensmittel", "Die EU-Kommission beendete am 27.03.2026 das Zulassungsverfahren ohne Zulassung. Ihre Liste nennt keinen Grund; die Verbraucherzentrale schreibt, Grund sei in der Regel eine negative Sicherheitsbewertung.", L("EU-Kommission", EU_NF) + " · " + L("Verbraucherzentrale NRW", VZNRW)],
    ["Höchstmengen für Vitamin D", "Verbindliche Höchstmengen für Vitamine in Nahrungsergänzungsmitteln gibt es in Deutschland und der EU bisher nicht. Das BfR gibt Empfehlungen ab – für Vitamin D höchstens 20 Mikrogramm je Tagesdosis – und begründet sie mit den Daten zur Versorgung.", L("BfR, Höchstmengenvorschläge", BFRH)]), **PS)
ps_daten = dict(tab(["📉 Daten, die nicht erhoben wurden", "Was dazu belegt ist 📚", "Quelle"],
    ["Vitamin-D-Blutwerte der Erwachsenen", "Die letzte veröffentlichte bundesweite Messung ist DEGS1 des RKI von 2008 bis 2011. 2018 veröffentlichte das RKI Werte, die nachträglich an ein einheitliches Messverfahren angeglichen waren; der Anteil unter 30 nmol/l sank dadurch rechnerisch von 30 auf rund 15 %. Eine neuere bundesweite Messung wurde nicht gefunden.", L("Rabenberg u. a. 2015", RAB15) + " · " + L("Rabenberg u. a. 2018, über PubMed", RAB18)],
    ["Lithium-Zufuhr in Deutschland", "Bundesweite Daten zur Aufnahme über Nahrung und Trinkwasser wurden nicht gefunden. Die Verbraucherzentrale (Stand 31.08.2026) verweist darauf, dass Lithium als nicht lebensnotwendig gilt und die DGE deshalb keinen Referenzwert nennt.", L("Verbraucherzentrale NRW", VZNRW)],
    ["Quelldaten zum Ursprung des Virus", "Christian Drosten erklärte nach der Prüfung im Auftrag des Kanzleramts, ohne Zugang zu den Quelldaten des BND fehle ihm die Grundlage für ein wissenschaftliches Urteil; die Beteiligten unterliegen der Geheimhaltung.", L("Ärzteblatt, 13.03.2025", AEBL)]), **PS)
ps_fragen = dict(abs_("❓ Offene Fragen an die Institutionen", [
    "Plant das RKI eine neue bundesweite Messung der Vitamin-D-Blutwerte bei Erwachsenen? Die letzte stammt aus den Jahren 2008 bis 2011.",
    "Erhebt eine Bundesbehörde die Lithium-Zufuhr über Nahrung und Trinkwasser, damit sich die Hinweise aus den Trinkwasser-Studien einordnen lassen?",
    "Aus welchem Grund wurde das Zulassungsverfahren für Lithiumorotat im März 2026 beendet? Die Liste der EU-Kommission nennt keinen.",
    "Werden die Quelldaten der BND-Einschätzung zum Ursprung des Virus für eine unabhängige Prüfung zugänglich gemacht?",
    "Auf welche Daten stützte die Gesundheitsministerkonferenz am 02.08.2021 das Impfangebot für alle ab 12 Jahren, zwei Wochen vor der geänderten Empfehlung der STIKO?",
    "Wann werden verbindliche Höchstmengen für Vitamine in Nahrungsergänzungsmitteln festgelegt?"]), **PS)
ps_stand = dict(abs_("⚖️ Stand der Belege", [
    "Belegt ist vieles, worauf Nehls sich stützt: Lithium steht auf keiner Positivliste, Schrauzer schlug 1 mg vor, die Harvard-Arbeit erschien am 6. August 2025, Maasai und Hadza haben Werte um 115 nmol/l, die Stillstudie nutzte 6.400 IE. Die Enquete-Kommission hat keine Zwangsmittel, und Jens Spahn sagte dort, Schutz Dritter sei nie Ziel der Impfstoffentwicklung gewesen.",
    "Ebenso belegt ist, wo Fachstellen anders rechnen oder werten: Das BfR hält 50 nmol/l mit 800 IE für erreichbar, die EFSA nennt 4.000 IE als Obergrenze, die vom RKI genutzte Einteilung sieht ab 125 nmol/l eine mögliche Überversorgung. Für Lithium sehen BVL und Verbraucherzentrale keinen belegten Bedarf.",
    "An mehreren Stellen weicht das Gesagte von den Unterlagen ab: Der CDC-Bericht erschien Ende Juli 2021 und nennt keine Intensivfälle; das NATO-Ziel gilt für 2035 und enthält 1,5 % für verteidigungsnahe Ausgaben; die Studie zum „Faktor 60“ vergleicht Länder, nicht einzelne Frauen.",
    "Offen bleiben: die Lithium-Zufuhr in Deutschland, das Schreiben der Hirnliga, die Antworten der EU-Kommission, die Statistik zu Omega-3-Präparaten, die 27 Cent je Softdrink und der Briefwechsel mit Karl Lauterbach.",
    "Ein Urteil, wer Recht hat, steht hier nicht. Die Bewertung bleibt bei dir."]), **PS)
offen = abs_("❓ Offen geblieben", [
    "Name des Gesprächspartners: steht nicht im Transkript und wurde am 03.12.2026 auch bei der Suche nicht gefunden.",
    "Datum der Aufnahme: nicht genannt; nicht vor 2026, denn die genannten 183,7 Mrd. Euro stehen im Finanzplan bis 2030, über den im Juli 2026 berichtet wurde.",
    "Lithium-Zufuhr in Deutschland („ein Dreißigstel Milligramm“): keine bundesweiten Daten gefunden.",
    "Anfragen an die EU-Kommission und deren Antworten: auch bei der Nachsuche am 03.12.2026 nicht gefunden.",
    "Schreiben der Hirnliga an ältere Menschen: nicht gefunden.",
    "Statistik „5 % gegen 50 %“ bei Omega-3-Präparaten: nicht gefunden.",
    "27 Cent je Softdrink: Herleitung nicht gefunden.",
    "Steuereinnahmen des Bundes für 2030: nicht abgerufen (für 2025 belegt).",
    "Wortlaut des Lithium-Kapitels im WHO-Bericht von 1996: nicht eingesehen (Einordnung nach dem Inhaltsverzeichnis).",
    "Abstimmung im Plenum über den AfD-Antrag 19/20118: nicht nachgelesen (Empfehlung des Ausschusses belegt).",
    "Aufrufzahlen der Sitzungen, Briefwechsel mit Karl Lauterbach, Medscape-Beitrag eines Diabetologen: nicht geprüft."])
def _links(*objs):
    aus, seh = [], set()
    def lauf(o):
        if isinstance(o, str):
            for t, u in re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", o):
                if u not in seh: seh.add(u); aus.append([t.replace(", über PubMed", "").replace(", beide über PubMed", "") + (" (über PubMed)" if "doi.org" in u and "efsa" not in u else ""), u])
        elif isinstance(o, dict): [lauf(v) for v in o.values()]
        elif isinstance(o, (list, tuple)): [lauf(v) for v in o]
    lauf(objs); return aus
quellen4 = {"typ": "quellen", "eintraege": [["Video: Vorsicht, Lithium und Vitamin D: Die Grenzwerte schaden – Kanal Dr. Michael Nehls", URL]] + _links(P, diagr4, nato, ps_staat, ps_daten, studien)}
r4 = R(K + "abgleich", G + ": Abgleich",
       txt("Zuerst die Diagramme, dann alle %d Punkte nach Themen, dann der Prüfstand für Staat und Institutionen. Links stehen die Aussagen aus dem Gespräch, darunter jeweils Daten und Quelle. **Keine Empfehlung:** Lithium und hoch dosiertes Vitamin D nur nach Rücksprache mit Ärztin oder Arzt." % len(P)),
       diagr4, nato,
       {"typ": "bilanz", "k": K, "titel": "⚖️ Alle Punkte", "text": BT_TEXT, "punkte": P, "filter": True, "zu": True, "gruppen": True},
       ps_text,
       dict(klapp("🏛️ Staat und Institutionen im Prüfstand", "7 belegte Punkte mit Quelle", ps_staat), **PS),
       dict(klapp("📉 Daten, die nicht erhoben wurden", "3 Lücken: Vitamin-D-Werte, Lithium-Zufuhr, BND-Quelldaten", ps_daten), **PS),
       dict(klapp("❓ Offene Fragen an die Institutionen", "6 Fragen, aus den Punkten abgeleitet", dict(ps_fragen, titel="Fragen")), **PS),
       ps_stand,
       klapp("❓ Offen geblieben", "was nicht belegt oder nicht geprüft werden konnte", offen),
       hin("Zum Thema Lithium im Trinkwasser und Suizidraten: Hilfe in seelischen Krisen gibt die Telefonseelsorge, 0800 111 0 111, kostenlos und rund um die Uhr."),
       klapp("🔗 Quellen", "alle Links dieses Abgleichs", quellen4))

# ---------- Einbau bei A-01 vor „web“ (wiederholbar) ----------
Q = 'quelle/gruenwissen.html'; h = open(Q).read()
m = re.search(r'(<script type="application/json" id="daten">)(.*?)(</script>)', h, re.S); d = json.loads(m.group(2))
U = next(x for x in d['autoren'] if x['id'] == 'nehls'); neu = [r1, r2, r3, r4]; ids = [r['id'] for r in neu]
U['reiter'] = [r for r in U['reiter'] if r['id'] not in ids]
i = next(n for n, r in enumerate(U['reiter']) if r['id'] == 'web'); U['reiter'][i:i] = neu
for z in U['steckbrief']:
    if z[0] == 'Ausgewertete Videos': z[1] = '2 (Stand 03.12.2026)'
qe = next(r for r in U['reiter'] if r['id'] == 'quellen')['bloecke'][0]['eintraege']
if not any(e[1] == URL for e in qe): qe.insert(1, ['Video: Vorsicht, Lithium und Vitamin D: Die Grenzwerte schaden – Kanal Dr. Michael Nehls', URL])
h = h[:m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + h[m.end(2):]
open(Q, 'w').write(h); print('eingebaut:', ids, '·', len(P), 'Punkte', {k: sum(1 for p in P if p['st'] == k) for k in 'gtuo'})
