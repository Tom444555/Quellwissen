"""Nehls-Video „Vorsicht, Lithium und Vitamin D: Die Grenzwerte schaden“ (Kürzel grenzwerte).
Stand 03.12.2026: VORSCHAU des neuen Folgen-Aufbaus – Überblick fertig, die drei anderen Reiter als Gerüst.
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
zaehl = lambda th: {k: sum(1 for p in P if p["th"] == th and p["st"] == k) for k in "gtuo"}

# ---------- Reiter 1: Überblick ----------
kopf = {"typ": "folge", "k": K, "kompakt": True, "art": "Gespräch", "kanal": "Kanal Dr. Michael Nehls",
    "titel": "Vorsicht, Lithium und Vitamin D: Die Grenzwerte schaden", "gast": "Michael Nehls",
    "rolle": "im Gespräch mit einem Arzt und Buchautor ❓ (Name im Transkript nicht genannt)",
    "datum": "2026 ❓", "dauer": "54 Min.", "url": URL,
    "thema": "Corona-Enquete, Lithium und die EU, Zuckersteuer, Omega-3 und Vitamin D – mit seiner Kritik an den geltenden Grenz- und Referenzwerten.",
    "kacheln": [["5", "Themen"], [str(len(P)), "Abgleich-Punkte"], ["3", "Diagramme"], ["18", "Abschnitte"]],
    "wege": [[K + "ab", "📖", "Gespräch", "18 Abschnitte zum Aufklappen"], [K + "zeit", "🗓", "Zeitachse", "Ereignisse, Personen, Studien, Begriffe"], [K + "abgleich", "⚖️", "Abgleich", "Aussagen neben Daten, alle Diagramme"]]}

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
        "Aus der Befragung von Jens Spahn gibt Nehls wieder: Der Ursprung des Virus sei „egal“, und es sei „nie um Fremdschutz“ gegangen ❓ [Wortlaut noch nicht am Protokoll geprüft]."],
      "st": zaehl("Enquete"), "folgt": "weitere Punkte folgen"},
     {"k": "li", "satz": "Lithium sei lebensnotwendig und werde zu Unrecht wie ein Gift behandelt [seine Sicht].", "n": "Lithium und die EU", "i": "⚗️", "von": "0:18", "bis": "0:31", "kern": [
        "Lithium erfülle alle Kriterien eines essenziellen Spurenelements; nötig sei etwa 1 mg am Tag [seine Sicht].",
        "Nach seinem Vortrag im EU-Parlament (Juni 2025) kam ein Antrag nicht auf die Tagesordnung; es folgten Anfragen an die EU-Kommission.",
        "Eine Harvard-Arbeit in „Nature“ (6. August 2025) verbindet Lithiummangel im Gehirn mit Alzheimer-Veränderungen.",
        "Die Warnung vor Giftigkeit hält er für unlogisch: In der Psychiatrie werde mehr als das Hundertfache gegeben."],
      "st": zaehl("Lithium")},
     {"k": "geld", "satz": "Zuckersteuer statt Mehrwertsteuer auf Gemüse; Kritik am 5-Prozent-Ziel der NATO [seine Sicht].", "n": "Zuckersteuer und Rüstung", "i": "💶", "von": "0:31", "bis": "0:36", "kern": [
        "Rund 27 Cent Abgabe je Softdrink könnten die Mehrwertsteuer auf Obst, Gemüse und Kartoffeln ersetzen, etwa 2 Mrd. Euro [seine Rechnung].",
        "Das 5-Prozent-Ziel der NATO bedeute für 2030 rund 184 Mrd. Euro im Jahr; die Gemüse-Mehrwertsteuer entspreche vier Tagen davon [seine Rechnung]."],
      "folgt": "Abgleich folgt"},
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

BT_TEXT = "Hier steht nur, ob Gesagtes und Daten übereinstimmen – kein Urteil darüber, wer Recht hat. Geprüft sind bisher die Punkte zu Lithium, Vitamin D und Omega-3."
bilanz = {"typ": "bilanz", "k": K, "titel": "⚖️ Abgleich auf einen Blick", "text": BT_TEXT, "punkte": P, "zeige": 6, "mehr": "Alle %d Punkte mit Quellen" % len(P)}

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
    ["Datum", "2026 ❓ – im Transkript steht kein Datum (abgerufen am 03.12.2026); frühestens Dezember 2025"],
    ["Grundlage", "automatisch erzeugte Untertitel; Hörfehler sind berichtigt (z. B. „Litium“, „Enket“, „Hirnliger“)"],
    ["Weggelassen", "eine Bemerkung über das Privatleben eines Politikers [0:11]"])

diagramme = {"typ": "diagramme", "titel": "📊 Die Zahlen auf einen Blick", "text": "Dunkelgrau: im Gespräch genannt. Farbig: Fachstellen und Studien.",
    "tafeln": [{"n": "Vitamin-D-Wert", "b": skala}, {"n": "Vitamin D am Tag", "b": zufuhr}, {"n": "Lithium", "b": lithium}]}
klapp = lambda t, u, *b: {"typ": "klapp", "titel": t, "unter": u, "bloecke": list(b)}
faden["titel"] = "Drei Leitgedanken"
r1 = R(K, G + ": Überblick", kopf, kurz, themen, diagramme, bilanz, hinweis,
       klapp("🔦 Aus Nehls’ Sicht – der rote Faden", "sein Standpunkt in drei Sätzen", faden),
       klapp("🌳 Themenbaum und Skizzen", "kommen beim Bau dazu", txt("Hier stehen nach der Freigabe der Themenbaum des Gesprächs und zwei Zeichnungen.")),
       klapp("🗂 Steckbrief", "Kanal, Länge, Datum, Grundlage", steck))

# ---------- Reiter 2–4: Gerüst für die Vorschau ----------
TH = [{"k": "enq", "n": "Corona-Enquete"}, {"k": "li", "n": "Lithium und die EU"}, {"k": "geld", "n": "Zuckersteuer und Rüstung"},
      {"k": "o3", "n": "Omega-3"}, {"k": "vd", "n": "Vitamin D"}, {"k": "r", "n": "Einstieg und Schluss"}]
T = [("0:00", "0:01", "Vorschau-Ausschnitt und Begrüßung", "r"),
     ("0:01", "0:04", "Enquete-Kommission statt Untersuchungsausschuss", "enq"),
     ("0:04", "0:09", "Fünf Minuten je Frage; Drosten und der PCR-Test", "enq"),
     ("0:09", "0:12", "Spahn: Laborursprung und Kinderimpfung", "enq"),
     ("0:12", "0:16", "BND, Labor-These und die Telefonkonferenz 2020", "enq"),
     ("0:16", "0:18", "Fremdschutz: Pfizer im EU-Parlament, CDC-Bericht", "enq"),
     ("0:18", "0:21", "EU-Parlament: Antrag und Anfragen zu Lithium", "li"),
     ("0:21", "0:23", "Die Harvard-Arbeit in „Nature“", "li"),
     ("0:23", "0:26", "Antwort der EU und das eine Milligramm", "li"),
     ("0:26", "0:31", "„Hochtoxisch“? Kochsalz-Vergleich, Hirnliga, Paracelsus", "li"),
     ("0:31", "0:33", "Zuckersteuer und Mehrwertsteuer auf Gemüse", "geld"),
     ("0:33", "0:36", "Fünf Prozent für die Rüstung", "geld"),
     ("0:36", "0:41", "Omega-3: Index, Lebertran, Algenöl", "o3"),
     ("0:41", "0:44", "Omega-3 in der Schwangerschaft", "o3"),
     ("0:44", "0:47", "Vitamin D: 800 IE und die Faustformel", "vd"),
     ("0:47", "0:50", "Naturvölker, Stillen und 6.000 IE", "vd"),
     ("0:50", "0:52", "Corona, Lauterbach-Brief und der AfD-Antrag", "vd"),
     ("0:52", "0:54", "Vorwurf der AfD-Nähe, Schlusswort", "r")]
r2 = R(K + "ab", G + ": Gespräch",
       hin("**Vorschau.** Dieser Reiter wird nach deiner Freigabe gefüllt: 18 Abschnitte zum Aufklappen, jeder mit Zeitspanne, Kernaussagen und kurzen Zitaten. Neu: Das passende Diagramm steht direkt im Abschnitt, nicht erst im Abgleich. Das Band zeigt schon die Gliederung."),
       {"typ": "gespraech", "dauer": "0:54", "themen": TH, "teile": [{"von": a, "bis": b, "t": t, "th": th} for a, b, t, th in T]},
       tab(["Zeit", "Abschnitt"], *[["[%s–%s]" % (a, b), t] for a, b, t, th in T]))
r3 = R(K + "zeit", G + ": Zeitachse",
       hin("**Vorschau.** Nach der Freigabe stehen hier: die Zeitachse der genannten Ereignisse (unten ein erster Stand), dann die Verzeichnisse – Personen, Studien mit Fundstelle und Link, Begriffe (IE, nmol/l, Omega-3-Index, Obergrenze) und neu ein Zahlen-Verzeichnis: jede im Gespräch genannte Zahl mit dem Stand des Abgleichs."),
       {"typ": "zeitachse", "titel": "🗓 Zeitachse – Ereignisse, die im Gespräch vorkommen", "eintraege": [
        {"z": "2002", "j": 2002, "t": "Schrauzer schlägt 1 mg Lithium am Tag als vorläufige Tagesmenge vor.", "f": "[0:23]", "e": False},
        {"z": "2014", "j": 2014, "t": "Interview von Christian Drosten zur MERS-Welle in der „Wirtschaftswoche“ (laut Nehls) ❓ noch nicht geprüft.", "f": "[0:06]", "e": False},
        {"z": "2015", "j": 2015, "t": "Stillstudie von Hollis: 6.400 IE Vitamin D für die Mutter.", "f": "[0:48]", "e": False},
        {"z": "Anfang 2020", "j": 2020, "t": "Telefonkonferenz von Forschern zum Ursprung des Virus (laut Nehls) ❓ noch nicht geprüft.", "f": "[0:14]", "e": False},
        {"z": "Juni 2020", "j": 2020, "t": "Antrag der AfD im Bundestag zu Vitamin D (laut Nehls) ❓ noch nicht geprüft.", "f": "[0:51]", "e": False},
        {"z": "2021", "j": 2021, "t": "Bericht der US-Behörde CDC über einen Ausbruch in Massachusetts (laut Nehls) ❓ noch nicht geprüft.", "f": "[0:16]", "e": False},
        {"z": "Oktober 2021", "j": 2021, "t": "Arbeit von Borsche u. a. zu Vitamin D und Corona-Sterblichkeit erscheint; im Gespräch ohne Namen als „Metaanalyse“ erwähnt.", "f": "[0:50]", "e": True},
        {"z": "2022", "j": 2022, "t": "Brief von Karl Lauterbach an Nehls und dessen offener Antwortbrief (laut Nehls).", "f": "[0:50]", "e": False},
        {"z": "Juni 2025", "j": 2025, "t": "Nehls spricht im EU-Parlament über Lithium.", "f": "[0:21]", "e": False},
        {"z": "6. August 2025", "j": 2025, "t": "„Nature“ veröffentlicht die Harvard-Arbeit zu Lithium und Alzheimer.", "f": "[0:22]", "e": False},
        {"z": "März 2026", "j": 2026, "t": "Die EU-Kommission beendet ein Zulassungsverfahren für Lithiumorotat; eine Zulassung wird nicht erteilt (Verbraucherzentrale).", "f": "", "e": True},
        {"z": "Spätsommer 2026", "j": 2026, "t": "Das BVL warnt vor Nahrungsergänzungsmitteln mit Lithium ❓ genaues Datum offen.", "f": "", "e": True}]})
r4 = R(K + "abgleich", G + ": Abgleich",
       hin("**Vorschau.** Aufbau nach der Freigabe: je Thema zuerst die Diagramme, dann die Punkte; ganz unten der Prüfstand für Staat und Institutionen. Die Liste lässt sich schon jetzt nach Stand filtern. Der Teil zu Corona-Enquete, Zuckersteuer und Rüstung folgt beim Bau."),
       {"typ": "bilanz", "k": K, "titel": "⚖️ Alle Punkte", "text": BT_TEXT, "punkte": P, "filter": True},
       hin("Hilfe in seelischen Krisen: Telefonseelsorge 0800 111 0 111, kostenlos und rund um die Uhr."))

# ---------- Einbau bei A-01 vor „web“ (wiederholbar) ----------
Q = 'quelle/gruenwissen.html'; h = open(Q).read()
m = re.search(r'(<script type="application/json" id="daten">)(.*?)(</script>)', h, re.S); d = json.loads(m.group(2))
U = next(x for x in d['autoren'] if x['id'] == 'nehls'); neu = [r1, r2, r3, r4]; ids = [r['id'] for r in neu]
U['reiter'] = [r for r in U['reiter'] if r['id'] not in ids]
i = next(n for n, r in enumerate(U['reiter']) if r['id'] == 'web'); U['reiter'][i:i] = neu
h = h[:m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + h[m.end(2):]
open(Q, 'w').write(h); print('eingebaut:', ids, '·', len(P), 'Punkte', {k: sum(1 for p in P if p['st'] == k) for k in 'gtuo'})
