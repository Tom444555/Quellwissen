"""Hüther-Vortrag „KI und die Menschwerdung des Affen“ (Entrepreneurship Summit 2026, Kanal EntrepreneurshipTV, Kürzel summit).
Stand 03.12.2026: neuer Folgen-Aufbau (Überblick mit Themenfeldern, Diagramm-Reitern, Abgleich-Bilanz; Diagramme in den Abschnitten).
Aufruf aus dem Repo-Hauptordner:  python3 werkzeug/gen/huether/gen_summit.py  → schreibt die vier Reiter bei A-13 (huether) vor „web“.
Andere Quelle zum Testen:  QW_Q=<pfad>/test.html python3 …/gen_summit.py"""
import json, os, re, sys
sys.path.insert(0, 'werkzeug')
from bausteine import *

K = "summit"; G = "Summit"; AUTOR = "huether"
Q = os.environ.get('QW_Q', 'quelle/gruenwissen.html')
URL = "https://www.youtube.com/watch?v=KoEM_HRwTI0"
SCHULTZ = "https://doi.org/10.31887/DCNS.2016.18.1/wschultz"
CHARB = "https://doi.org/10.1016/j.neuropharm.2013.08.028"
GHITZA = "https://doi.org/10.1016/j.neubiorev.2009.11.009"
HEIMLER = "https://doi.org/10.1016/j.neubiorev.2020.06.034"
VT = "Video: Gerald Hüther – KI und die Menschwerdung des Affen | Summit 2026 – Kanal EntrepreneurshipTV"
L = lambda t, u: "[%s](%s)" % (t, u)
ABG = "{{a:huether-" + K + "abgleich|Abgleich}}"
UNG = "{{a:huether-ungeskriptet|{ungeskriptet}-Gespräch}}"
SCH = "{{a:huether-schmidt|Gespräch bei Tobias Schmidt}}"

ENGW = "https://en.wikipedia.org/wiki/The_Part_Played_by_Labour_in_the_Transition_from_Ape_to_Man"
ENGT = "https://www.projekt-gutenberg.org/engels/anteil/anteil.html"
MORRIS = "https://en.wikipedia.org/wiki/The_Naked_Ape"
SUTOU = "https://pmc.ncbi.nlm.nih.gov/articles/PMC3510307"
PAGEL = "https://www.oncology.ox.ac.uk/publication/178172"
EKTO = "https://embryology.med.unsw.edu.au/embryology/index.php/Ectoderm"
BONO = "https://www.nature.com/articles/srep00291"
IPSS = "https://www.ipss.go.jp/ps-doukou/j/doukou14/doukou14_s.pdf"
GHAZ = "https://bmcpublichealth.biomedcentral.com/articles/10.1186/s12889-019-6677-5"
FALLE = "https://en.wikipedia.org/wiki/The_Boy_and_the_Filberts"
BPB = "https://www.bpb.de/izpb/48537/im-zeichen-von-reform-und-modernisierung-1961-bis-1971"
WELT = "https://germanhistorydocs.org/de/zwei-deutsche-staaten-1961-1989/das-scheitern-der-ddr-beim-ueberholen-ohne-einzuholen-30-juli-1970.pdf"
DELPHI = "https://en.wikipedia.org/wiki/Know_thyself"
DIAM = "https://annualreviews.org/doi/full/10.1146/annurev-psych-113011-143750"
BION = "https://bionumbers.hms.harvard.edu/bionumber.aspx?id=108621"
MPGE = "https://www.mpg.de/571562/energiesparen-beginnt-im-kopf"
EVA = "https://www.eva.mpg.de/homo-sapiens.html"
GERL = "https://www.mdpi.com/2075-4698/15/1/6"
RKI = "https://edoc.rki.de/handle/176904/7893"
KANT = "https://germanhistorydocs.ghi-dc.org/pdf/deu/12_EnlightPhilos_Doc.2_German.pdf"
DBIO = "https://www.deutsche-biographie.de/pnd11579722X.html"
SUMMIT = "https://entrepreneurship.de/en/termine/summit-26"

# ---------- Abgleich-Punkte (g deckt sich · t teils · u Unterschied · o offen) ----------
P = [
 dict(th="evo", f="0:01", st="t", a="„Der nackte Affe“ von Desmond Morris war ein berühmtes Buch, als Hüther „so 20“ war; Wissenschaftler hätten damals gesagt, uns unterscheide vom Affen nur die Nacktheit.",
      s="Das Buch erschien 1967 (Hüther, geboren 1951, war damals 15 oder 16). Morris war Zoologe und Verhaltensforscher; er verglich den Menschen in vielen Merkmalen mit anderen Primaten, etwa beim größten Gehirn unter den höheren Primaten. Spärliches Haar deutete er unter anderem als Verstärkung der Paarbindung über die Tastlust. Dass Fachleute nur die Nacktheit als Unterschied sahen, ist Hüthers Zuspitzung [seine Sicht].",
      q=L("Wikipedia: The Naked Ape", MORRIS) + " · " + L("Deutsche Biographie", DBIO)),
 dict(th="evo", f="0:02", st="t", top=1, a="Nackt wurden wir durch Partnerwahl (sexuelle Selektion): Nacktheit stärkte die Bindung von Mann und Frau und damit den Schutz der Kinder.",
      s="Sexuelle Selektion ist eine von mehreren Erklärungen. Pagel und Bodmer (2003) sehen den Hauptgrund in weniger Parasiten und nennen sexuelle Selektion bei beiden Geschlechtern als Verstärker; andere Arbeiten nennen die Kühlung des Körpers. Eine Übersicht von 2012 hält fest, dass keine der Erklärungen schlüssig belegt ist – Haut und Haare bleiben fossil kaum erhalten.",
      q=L("Pagel und Bodmer 2003", PAGEL) + " · " + L("Sutou 2012, Genes to Cells", SUTOU)),
 dict(th="evo", f="0:02", st="o", a="Bonobos paaren sich auch von vorn und sind vorn schon nackt.",
      s="Belegt sind bei Bonobos Genitalkontakte von Angesicht zu Angesicht; eine Studie mit 14 Weibchen zählte 674 solcher Kontakte zwischen Weibchen in 1.093 Beobachtungsstunden. Zur Behaarung der Vorderseite und zur Paarung von Männchen und Weibchen wurde keine Quelle geprüft ❓.",
      q=L("Clay und Zuberbühler 2012", BONO)),
 dict(th="evo", f="0:04", st="t", top=1, a="Haut und Gehirn stammen aus dem Ektoderm; wer eine sich langsamer differenzierende Haut auswählt, wählt auch ein langsamer und dadurch differenzierter wachsendes Gehirn.",
      s="Die Herkunft deckt sich mit der Embryologie: Aus dem Ektoderm entstehen die Oberhaut mit Teilen der Haarfollikel und über die Neuralplatte Gehirn und Rückenmark. Dass ein langsameres Ausreifen der Haut mit einem langsameren, komplexeren Gehirn gekoppelt ist, steht in den geprüften Quellen nicht; es ist Hüthers Hypothese ❓.",
      q=L("UNSW Embryology: Ectoderm", EKTO)),
 dict(th="evo", f="0:01", st="t", a="Die Menschheitsentwicklung läuft seit rund 100.000 Jahren („oder wie lange“).",
      s="Die ältesten bekannten Funde des Homo sapiens (Jebel Irhoud, Marokko) sind rund 300.000 Jahre alt; die heutige Hirnform entstand laut Max-Planck-Institut erst später innerhalb dieser Linie. Engels schreibt von Vorfahren „vor mehreren hunderttausend Jahren“. Hüther nennt die Zahl selbst als ungefähr.",
      q=L("MPI für evolutionäre Anthropologie, 07.06.2017", EVA) + " · " + L("Engels, Volltext", ENGT)),
 dict(th="evo", f="0:11", st="g", top=1, a="Friedrich Engels schrieb über den „Anteil der Arbeit an der Menschwerdung des Affen“: Durch Tätigsein und Werkzeuge gestaltet der Mensch seine Welt und entwickelt sich selbst.",
      s="Die Schrift gibt es: Engels schrieb sie 1876, sie blieb unvollendet und erschien 1896 nach seinem Tod – ein Aufsatz, kein Buch. Er schreibt, die Arbeit habe „den Menschen selbst geschaffen“; die Hand sei Organ und Produkt der Arbeit, Arbeit und Sprache hätten das Gehirn geformt. Dass es dabei um Selbstorganisation geht, ist Hüthers Lesart [seine Sicht].",
      q=L("Engels, Volltext bei Projekt Gutenberg", ENGT) + " · " + L("Wikipedia", ENGW)),
 dict(th="arbeit", f="0:15", st="t", a="Wer alles Maschinen überlässt, bei dem bilden sich Bereiche in Hirn und Körper zurück; deshalb hätten so viele Beschwerden an Rücken und Bewegungsapparat.",
      s="Dass Rückenschmerzen häufig sind, ist belegt: In der RKI-Studie BURDEN 2020 hatten 61,3 % der Erwachsenen in den letzten zwölf Monaten Rückenschmerzen, 15,5 % chronische. Ob Bequemlichkeit durch Maschinen die Ursache ist, untersucht die Studie nicht ❓.",
      q=L("RKI, BURDEN 2020", RKI)),
 dict(th="hirn", f="0:19", st="t", top=1, a="Das Gehirn strebt immer den Zustand an, in dem es am wenigsten Energie verbraucht; deshalb greifen wir so gern zu kurzfristigen Lösungen.",
      s="Belegt ist der hohe Bedarf: rund 2 % des Körpergewichts, rund 20 % des Ruheumsatzes. Die Max-Planck-Gesellschaft beschreibt zudem, dass Nervenimpulse sehr sparsam ablaufen. Dass Energiesparen das ordnende Prinzip ist und Verführbarkeit erklärt, ist Hüthers Modell [seine Sicht]; dieselbe Idee steht im " + SCH + ".",
      q=L("BioNumbers, nach Attwell und Laughlin 2001", BION) + " · " + L("Max-Planck-Gesellschaft, 10.09.2009", MPGE)),
 dict(th="hirn", f="0:21", st="t", a="Findet man eine Lösung, schütten Nervenzellen im Mittelhirn Botenstoffe aus, die „wie Dünger“ wirken; die Netzwerke bauen sich zeitlebens um.",
      s="Laut Übersichtsarbeit (Schultz 2016) melden die meisten Dopamin-Nervenzellen im Mittelhirn eine Belohnung, die besser ausfällt als erwartet; das ist grundlegend für Lernen und wirkt auf die Plastizität der Nervenzellen. Wachstumsfaktoren wie BDNF sind auch bei Erwachsenen wichtig für Lernen und synaptische Plastizität (Ghitza u. a. 2010). Die Formbarkeit nimmt mit dem Alter ab, lässt sich aber über die ganze Lebensspanne wieder anstoßen (Heimler und Amedi 2020). „Dünger“ ist Hüthers Bild [seine Sicht].",
      q=L("Schultz, Dialogues in Clinical Neuroscience 2016", SCHULTZ) + " · " + L("Ghitza u. a., Neurosci Biobehav Rev 2010", GHITZA) + " · " + L("Heimler und Amedi, Neurosci Biobehav Rev 2020", HEIMLER)),
 dict(th="verf", f="0:06", st="o", a="Ein Hersteller von VR-Brillen in Frankfurt habe ihm vor rund 20 Jahren gesagt, die Entwicklung bezahle die Pornoindustrie.",
      s="❓ Ein persönliches Gespräch; eine Quelle zur Finanzierung der VR-Entwicklung wurde nicht geprüft.",
      q="–"),
 dict(th="verf", f="0:17", st="o", top=1, a="In Teilen Afrikas fange man Affen mit einem hohlen Baum: Der Affe greift nach dem Köder und lässt die Faust nicht los.",
      s="Als Erzählung ist die „Affenfalle“ verbreitet: Englische Berichte aus viktorianischer Zeit beschreiben einen Köder in Kokosnuss oder Gefäß; ähnlich ist die Äsop zugeschriebene Fabel vom Jungen mit der Hand im Krug. Als tatsächliche Jagdweise ist sie in der geprüften Quelle nicht belegt ❓. Hüther nennt das Bild später selbst „nur eine Metapher“ [0:27].",
      q=L("Wikipedia: The Boy and the Filberts", FALLE)),
 dict(th="verf", f="0:22", st="t", top=1, a="In Japan haben junge Menschen kaum noch Sex miteinander, weil sie Angst voreinander haben und nur noch mit VR-Brillen umgehen.",
      s="Japans amtliche Erhebung zeigt: 2010 hatten 36,2 % der unverheirateten Männer und 38,7 % der Frauen von 18 bis 34 noch keine sexuelle Erfahrung – mehr als 2005, aber weniger als 1987. Eine Studie mit Daten bis 2015 findet einen Anstieg seit 1992 und einen Zusammenhang mit geringem Einkommen; rund 80 % der Betroffenen wollten heiraten. VR-Brillen oder Angst als Ursache untersucht keine der Quellen ❓.",
      q=L("IPSS 2010, Tab. 2-2", IPSS) + " · " + L("Ghaznavi u. a. 2019", GHAZ)),
 dict(th="verf", f="0:27", st="t", a="Drogen wie Heroin wirken über die körpereigenen Opiate und versetzen die Netzwerke in einen scheinbaren Glückszustand.",
      s="Laut Übersichtsarbeit (Charbogne u. a. 2014) ist das körpereigene Opioid-System Teil des Belohnungskreises; seine Rezeptoren binden körpereigene Stoffe wie β-Endorphin. Genetische Studien zeigen den μ-Opioid-Rezeptor dieses Systems als Hauptangriffspunkt von Morphin und Heroin. Den „scheinbaren Glückszustand“ der Netzwerke untersucht die Arbeit nicht ❓. Hier steht keine Bewertung von Wirkung oder Risiko.",
      q=L("Charbogne u. a., Neuropharmacology 2014", CHARB)),
 dict(th="ki", f="0:25", st="t", top=1, a="Wer seine Texte, Suchen und sein Wissen ganz der KI überlässt, verliert diese Fähigkeiten – „dann brauche ich am Ende kein Gehirn mehr“.",
      s="Eine Befragung von 666 Menschen in Großbritannien (2025) fand: Wer KI-Werkzeuge häufiger nutzt, lagert mehr Denkarbeit aus (r = 0,72) und schneidet beim kritischen Denken schwächer ab (r = −0,68); Jüngere nutzten KI am meisten. Die Studie beruht auf Selbstauskünften und zeigt Zusammenhänge, keine Ursache; der Autor fordert Langzeitstudien. 2025 erschien eine Korrektur.",
      q=L("Gerlich 2025, Societies", GERL)),
 dict(th="stirn", f="0:31", st="t", a="Gegen Verführung hilft das Stirnhirn mit seinen exekutiven Funktionen: Impulse hemmen, Frust aushalten, planen, Folgen abschätzen, sich in andere hineinversetzen.",
      s="Die Fachübersicht von Diamond nennt drei Kernfunktionen – Hemmung, Arbeitsgedächtnis, geistige Flexibilität – und beschreibt sie unter anderem als „resisting temptations“ und Nachdenken vor dem Handeln. Sie lassen sich laut Übersicht durch Übung verbessern. Einfühlung zählt dort nicht ausdrücklich dazu ❓.",
      q=L("Diamond 2013, Annual Review of Psychology", DIAM)),
 dict(th="stirn", f="0:35", st="t", a="„Erkenne dich selbst“ steht seit 3000 Jahren in Delphi geschrieben.",
      s="Der Spruch stand am Apollon-Tempel in Delphi; belegt ist er spätestens für das 5. Jahrhundert v. Chr., also seit rund 2.400 bis 2.500 Jahren. Das genaue Datum der Inschrift ist unbekannt; als Sprichwort ist er wohl älter. Auch das " + SCH + " greift Delphi auf.",
      q=L("Wikipedia: Know thyself", DELPHI)),
 dict(th="stirn", f="0:40", st="g", top=1, a="Kant nannte das den Austritt aus der selbstverschuldeten Unmündigkeit.",
      s="Kants Aufsatz vom 30.09.1784 beginnt: Aufklärung sei der „Ausgang des Menschen aus seiner selbst verschuldeten Unmündigkeit“. Passend zu Hüthers Gedanken der Bequemlichkeit schreibt Kant auch: „Es ist so bequem, unmündig zu sein.“ Hüther sagt „Austritt“ statt „Ausgang“.",
      q=L("Kant 1784, Volltext beim GHI", KANT)),
 dict(th="frage", f="0:46", st="g", a="Walter Ulbricht sagte, die DDR wolle den Westen „überholen ohne einzuholen“.",
      s="Die Bundeszentrale für politische Bildung bestätigt die Formel als Losung Ulbrichts in der Wirtschaftsreform; an diesem Kurs hielt er in der Wirtschaftskrise 1970 fest. Die „Welt“ schrieb am 30.07.1970 über ihr Scheitern. Hüther deutet die Losung für sich um: einen anderen, besseren Weg gehen [seine Sicht].",
      q=L("bpb, DDR 1961–1971", BPB) + " · " + L("Die Welt 30.07.1970 bei GHDI", WELT)),
]
_RF = ["evo", "arbeit", "hirn", "verf", "ki", "stirn", "frage"]
P.sort(key=lambda p: (_RF.index(p["th"]), int(p["f"].split(":")[0]) * 60 + int(p["f"].split(":")[1])))
zaehl = lambda th: {k: sum(1 for p in P if p["th"] == th and p["st"] == k) for k in "gtuo"}

# ---------- Diagramme ----------
hirnenergie = {"typ": "groessen", "titel": "🧠 Gehirn: Gewicht und Energie", "einheit": "%",
    "zeilen": [
     {"n": "Anteil am Körpergewicht", "w": 2, "wt": "rund 2 %", "art": "b"},
     {"n": "Anteil am Energieverbrauch in Ruhe", "w": 20, "wt": "rund 20 %", "art": "b", "u": "Hüther: Das Gehirn sucht den Zustand mit dem geringsten Energieaufwand [seine Sicht]"}],
    "quelle": L("BioNumbers, nach Attwell und Laughlin 2001", BION) + " · " + L("Max-Planck-Gesellschaft, 10.09.2009", MPGE),
    "hinweis": "Werte für erwachsene Menschen. Dass Energiesparen Verführbarkeit erklärt, ist Hüthers Modell [0:19]."}
zeiten = {"typ": "groessen", "titel": "⏳ Zeitspannen im Vortrag", "einheit": "Jahre", "log": True,
    "zeilen": [
     {"n": "Menschheitsentwicklung laut Hüther", "w": 100000, "wt": "100.000 („oder wie lange“)", "art": "a", "u": "[0:01], [0:13]"},
     {"n": "älteste Funde des Homo sapiens", "w": 300000, "wt": "rund 300.000", "art": "b"},
     {"n": "„Erkenne dich selbst“ in Delphi laut Hüther", "w": 3000, "wt": "3.000", "art": "a", "u": "[0:35]"},
     {"n": "Inschrift belegt seit spätestens", "w": 2426, "wt": "5. Jh. v. Chr.", "art": "b", "u": "Balken: vom Ende des 5. Jh. v. Chr. bis 2026"},
     {"n": "„Warum muss das 2000 Jahre dauern“", "w": 2000, "wt": "2.000", "art": "a", "u": "[0:40]"},
     {"n": "Kants Aufsatz zur Aufklärung (1784)", "w": 242, "wt": "242", "art": "b"},
     {"n": "Engels’ Schrift (1876)", "w": 150, "wt": "150", "art": "b"},
     {"n": "„Der nackte Affe“ (1967)", "w": 59, "wt": "59", "art": "b"}],
    "quelle": L("MPI EVA 2017", EVA) + " · " + L("Know thyself", DELPHI) + " · " + L("Kant 1784", KANT) + " · " + L("Engels", ENGW) + " · " + L("The Naked Ape", MORRIS),
    "hinweis": "Logarithmische Achse; Jahre bis 2026 gerechnet aus den Jahreszahlen der Quellen."}
japan = {"typ": "groessen", "titel": "🇯🇵 Japan: ohne sexuelle Erfahrung", "einheit": "%",
    "zeilen": [
     {"n": "unverheiratete Männer 18–34 (2010)", "w": 36.2, "wt": "36,2 %", "art": "b"},
     {"n": "unverheiratete Frauen 18–34 (2010)", "w": 38.7, "wt": "38,7 %", "art": "b"},
     {"n": "alle Männer 30–34 (2015)", "w": 12.7, "wt": "12,7 %", "art": "b"},
     {"n": "alle Frauen 30–34 (2015)", "w": 11.9, "wt": "11,9 %", "art": "b"}],
    "quelle": L("IPSS 2010, Tab. 2-2", IPSS) + " · " + L("Ghaznavi u. a. 2019", GHAZ),
    "hinweis": "Zwei Erhebungen mit verschiedenen Gruppen (nur Unverheiratete bzw. alle). Hüther [0:22]: junge Menschen hätten „praktisch kaum noch Sex“; als Grund nennt er VR-Brillen – das untersucht keine der Quellen."}
ruecken = {"typ": "groessen", "titel": "🦴 Rücken- und Nackenschmerz", "einheit": "%",
    "zeilen": [
     {"n": "Rückenschmerzen in 12 Monaten", "w": 61.3, "wt": "61,3 %", "art": "b"},
     {"n": "Nackenschmerzen in 12 Monaten", "w": 45.7, "wt": "45,7 %", "art": "b"},
     {"n": "chronische Rückenschmerzen", "w": 15.5, "wt": "15,5 %", "art": "b"}],
    "quelle": L("RKI, BURDEN 2020 (veröffentlicht 10.03.2021)", RKI),
    "hinweis": "Telefonbefragung von 5.009 Erwachsenen, Oktober 2019 bis März 2020. Hüther [0:15] führt die Beschwerden auf Bequemlichkeit durch Maschinen zurück [seine Sicht]; die Ursache untersucht die Studie nicht."}
jkurs = {"typ": "kurs", "id": "huether-" + K + "-japan", "titel": "📈 Japan: Unverheiratete 18–34 ohne sexuelle Erfahrung (%)",
    "reihen": [
     {"name": "Männer, unverheiratet, 18–34 Jahre", "kurz": "Männer", "einheit": "%", "dez": 1, "hoeherGut": None,
      "punkte": [[1987, 43.1], [1992, 41.5], [1997, 35.7], [2002, 35.3], [2005, 31.9], [2010, 36.2]]},
     {"name": "Frauen, unverheiratet, 18–34 Jahre", "kurz": "Frauen", "einheit": "%", "dez": 1, "hoeherGut": None,
      "punkte": [[1987, 65.3], [1992, 56.3], [1997, 43.5], [2002, 37.3], [2005, 36.3], [2010, 38.7]]}],
    "hoeherGut": None, "vergleich": True,
    "quelle": L("IPSS, 14. Erhebung zu Geburten (2010), Tab. 2-2", IPSS) + " – abgerufen 03.12.2026",
    "hinweis": "Bezug zum Vortrag [0:22]. Werte für 2015 und 2021 konnten nicht geöffnet werden ❓. Die Reihe zählt nur Unverheiratete; der Anteil der Unverheirateten selbst hat sich in dieser Zeit verändert."}

# ---------- Reiter 1: Überblick ----------
NAB = 15
NDIA = 5
kopf = {"typ": "folge", "k": K, "kompakt": True, "art": "Vortrag", "kanal": "EntrepreneurshipTV",
    "titel": "KI und die Menschwerdung des Affen | Summit 2026", "gast": "Gerald Hüther",
    "rolle": "Neurobiologe, Autor, Vorstand der Akademie für Potentialentfaltung – Vortrag beim Entrepreneurship Summit 2026, danach Fragen der Moderatorin",
    "datum": "2026 ❓", "dauer": "51 Min.", "url": URL,
    "thema": "Drei Sprünge vom Affen zum Menschen – Nacktheit, Arbeit, KI – und warum der eigentliche Schritt für Hüther darin liegt, nicht mehr verführbar zu sein.",
    "kacheln": [["7", "Themen"], [str(len(P)), "Abgleich-Punkte"], [str(NDIA), "Diagramme"], [str(NAB), "Abschnitte"]],
    "wege": [[K + "ab", "📖", "Vortrag", "%d Abschnitte zum Aufklappen" % NAB], [K + "zeit", "🗓", "Zeitachse", "Ereignisse, Personen, Schriften, Begriffe, Zahlen"], [K + "abgleich", "⚖️", "Abgleich", "alle Punkte, Diagramme, Prüfstand"]]}

kurz = abs_("⚡ In 30 Sekunden", [
    "**Drei Sprünge:** Nacktheit durch Partnerwahl, Arbeit und Werkzeuge (nach Engels), jetzt die KI – jeder Sprung habe eine bequeme Sackgasse [seine Sicht].",
    "**Verführbarkeit:** Das Gehirn spart Energie und greift deshalb gern zur schnellen Lösung – wie der Affe, der den Köder nicht loslässt.",
    "**Ausweg:** Erkenne dich selbst; ein gut vernetztes Stirnhirn lernt man durch Erfahrung, nicht durch Unterricht. KI nutzen, aber nicht alles abgeben.",
    "**Abgleich:** Engels, Kant und Ulbricht decken sich; Nacktheit, Ektoderm-Gedanke, Japan und KI-Studien nur teils; Affenfalle und Botenstoffe offen."])

TH = [{"k": "evo", "n": "Vom Affen zum Menschen"}, {"k": "arbeit", "n": "Arbeit und Maschinen"}, {"k": "hirn", "n": "Gehirn und Energie"},
      {"k": "verf", "n": "Verführbarkeit"}, {"k": "ki", "n": "Künstliche Intelligenz"}, {"k": "stirn", "n": "Stirnhirn und Erziehung"},
      {"k": "frage", "n": "Fragerunde"}]

def A(titel, von, bis, th, liste, dazu=None):
    liste = [re.sub(r"\s*\[\d:\d\d(?:–\d:\d\d)?\](?=[.!?]?$)", "", liste[0])] + liste[1:]   # Kopfzeile bekommt den Sprung von selbst
    b = {"typ": "abschnitt", "titel": "%s [%s–%s]" % (titel, von, bis), "th": th, "liste": liste}
    if dazu: b["dazu"] = dazu
    return b

AB = [
 A("🐒 Drei Sprünge und der nackte Affe", "0:00", "0:06", "evo", [
    "Hüther kündigt drei entscheidende Schritte vom Affen zum Menschen an; den letzten erlebten wir gerade. Der erste beginnt mit Desmond Morris’ Buch „Der nackte Affe“.",
    "📌 Damals hätten Wissenschaftler nahegelegt, uns unterscheide vom Affen nur die Nacktheit – das entmutige, wenn man nach „100.000 Jahren“ noch der nackte Affe sei [0:01].",
    "📌 Nacktheit sei durch Partnerwahl entstanden: Sie sollte die Bindung von Mann und Frau stärken, damit Kinder geschützt aufwachsen und sich ihr Gehirn langsam und komplex entwickeln kann [0:02–0:04] [seine Sicht].",
    "📌 Für Fachleute: Haut stammt aus dem Ektoderm, aus dem auch Neuroektoderm und Gehirn hervorgehen. Wer eine langsamer reifende Haut auswählt, wähle ein langsamer reifendes, differenzierteres Gehirn [0:04–0:05].",
    "💬 „eine Breakthrough Innovation“ [0:05]",
    "🔗 Morris, Partnerwahl, Bonobos und Ektoderm im " + ABG + ": Die Embryologie deckt sich, die Kopplung von Haut- und Hirntempo ist offen ❓.",
    "📚 [Ergänzung] Morris veröffentlichte das Buch 1967; Hüther war damals 15 oder 16."]),
 A("🥽 VR-Brillen und der Möglichkeitsraum", "0:06", "0:11", "verf", [
    "Vor rund 20 Jahren habe ihm ein VR-Brillen-Entwickler in Frankfurt gesagt, die Pornoindustrie bezahle die Entwicklung.",
    "📌 Wer Begegnung durch solche Angebote ersetze, falle aus der Fortpflanzung heraus – eine „Sackgasse“ [0:07].",
    "📌 Das Gehirn organisiere sich selbst und baue seine Netzwerke zeitlebens um, ohne genetischen Plan; deshalb seien wir „alle Suchende“ [0:08–0:09].",
    "📌 Entrepreneurship versteht Hüther als ständigen Versuch, den Möglichkeitsraum des Menschen zu erweitern. Zu fragen sei: Dient eine Erfindung der Entfaltung – oder ist sie eine Sackgasse? [0:09–0:10]",
    "❓ Die Aussage zur Finanzierung der VR-Entwicklung ist nicht geprüft."]),
 A("🔨 Engels: Arbeit macht den Menschen", "0:11", "0:14", "evo", [
    "Die zweite Stufe sieht Hüther in Friedrich Engels’ Schrift über den „Anteil der Arbeit an der Menschwerdung des Affen“; er fragt das Publikum, wer sie kennt.",
    "📌 Engels habe verstanden, dass der Mensch sich selbst entfaltet und durch Tätigsein Gestalter seiner Welt wird; neue Möglichkeiten schaffen neue Verschaltungen im Gehirn [0:12–0:13].",
    "📌 So seien Werkzeuge entstanden und immer besser geworden – bis zu den Maschinen des letzten Jahrhunderts, „bis auf den Mond“ [0:13–0:14].",
    "🔗 Engels im " + ABG + ": deckt sich – die Schrift ist von 1876, erschien 1896 und ist ein unvollendeter Aufsatz.",
    "📚 [Ergänzung] Engels: Die Hand sei „nicht nur das Organ der Arbeit, sie ist auch ihr Produkt“."]),
 A("🚗 Maschinen nehmen ab – und wir verlernen", "0:14", "0:17", "arbeit", [
    "Bequemlichkeit hat einen Preis: Wer alles Maschinen überlässt, verliert die Fähigkeit, es selbst zu tun.",
    "📌 Beispiel: 500 Meter zum Bäcker – und trotzdem das Auto [0:14].",
    "📌 Bereiche in Hirn und Körper bildeten sich zurück; daher die vielen Beschwerden an Rücken und Bewegungsapparat [0:15] [seine Sicht].",
    "📌 Wer das Auto stehen lässt, obwohl er fahren könnte: „Das ist das, wo der Affe aufhört und der Mensch anfängt“ [0:16].",
    "🔗 Rückenschmerz-Daten im " + ABG + ": häufig belegt, die Ursache ist offen.",
    "❓ „In Regensburg“ geben die Untertitel an [0:15] – der Vortrag fand in Berlin statt [unklar]."],
   dazu=[ruecken]),
 A("🍌 Die Affenfalle", "0:17", "0:19", "verf", [
    "Hüther erzählt von einer Affenfalle, wie Jäger in Teilen Afrikas sie nutzen sollen: ein hohler Baum, ein Loch, ein Köder dahinter.",
    "📌 Der Affe greift hinein, ballt die Faust um den Köder und bekommt sie nicht mehr heraus – er wird gefangen, „ein Opfer seiner Verführbarkeit“ [0:18].",
    "📌 Das größte Problem sei, dass wir alle verführbar sind: kurzfristig ein Begehren stillen, langfristig Probleme bekommen [0:18–0:19].",
    "🔗 Affenfalle im " + ABG + ": als Erzählung seit viktorianischer Zeit verbreitet, als Jagdweise offen ❓.",
    "📚 [Ergänzung] Hüther selbst nennt das Bild später „nur eine Metapher“ [0:27]."]),
 A("⚡ Das Gehirn spart Energie", "0:19", "0:22", "hirn", [
    "Verführbarkeit sei „hirntechnisch erklärbar“: Das Gehirn – wie jede lebendige Gemeinschaft – suche den Zustand mit dem geringsten Energieaufwand.",
    "📌 Durcheinander (Inkohärenz) koste viel Energie; eine Lösung bringe Kohärenz, das erlebe man als Begeisterung [0:19–0:21].",
    "📌 Dabei würden im Mittelhirn Botenstoffe frei, die „wie Dünger“ wirkten und das Lösungsmuster fest verankern [0:21].",
    "💬 „Dem Gehirn ist das zunächst erstmal nämlich egal“ – ob die Lösung langfristig gut ist [0:22].",
    "🔗 Energiebedarf im " + ABG + ": belegt; Energiesparen als ordnendes Prinzip ist Hüthers Modell, wie auch im " + SCH + ".",
    "❓ Die Aussagen zu Botenstoffen sind nicht geprüft."],
   dazu=[hirnenergie]),
 A("🇯🇵 Japan: Angst voreinander", "0:22", "0:24", "verf", [
    "VR-Brillen seien eine kurzfristige Lösung; wer sie oft nutze, verfestige die Verschaltungen und komme davon nicht mehr los.",
    "📌 In Japan hätten junge Menschen kaum noch Sex, weil sie Angst voreinander hätten und nicht wüssten, wie es geht [0:22–0:23].",
    "📌 Inzwischen gebe es dort Angebote, die jungen Menschen beibringen, wieder körperlich in Kontakt zu kommen [0:23].",
    "🔗 Japan im " + ABG + ": Amtliche Daten zeigen viele Unerfahrene unter Unverheirateten, aber auch, dass der Anteil 1987 höher lag; VR als Ursache ist nicht untersucht ❓."],
   dazu=[japan]),
 A("🤖 KI: Alles kann auch der Avatar", "0:24", "0:27", "ki", [
    "Die KI biete eine nie dagewesene Möglichkeit: Fast alles, was Menschen lernen, könne auch die Maschine lernen.",
    "📌 Damit hebe sich „auf den ersten Blick unser Menschsein auf“; die größte Herausforderung sei, die eigene Verführbarkeit zu verringern [0:24–0:25].",
    "💬 „dann brauche ich am Ende kein Gehirn mehr“ [0:25]",
    "📌 Drei Fähigkeiten seien in Gefahr: Partnerwahl und Fortpflanzung, tätiges Gestalten, denkendes Verstehen [0:25–0:26].",
    "📌 Die Fallen seien „kein Zufall“ – sie gäben Gelegenheit, zur Vernunft zu kommen [0:26].",
    "🔗 KI-Nutzung und Denken im " + ABG + ": eine Befragung zeigt einen Zusammenhang, keine Ursache. KI kommt auch im " + UNG + " vor."]),
 A("💊 Drogen, Kaufen, Karriere", "0:27", "0:31", "verf", [
    "Die Affenfalle sei nur eine Metapher; unsere Verführungen seien vielfältiger.",
    "📌 Drogen lösten den Kohärenzzustand künstlich aus, etwa über die körpereigenen Opiate [0:27].",
    "📌 Zwei Grundbedürfnisse – Verbundenheit und Freiheit – ließen sich in vielen Gemeinschaften nicht zugleich erfüllen; entweder „klebrig“ oder Anpassung verlangend [0:28].",
    "📌 Ersatz suche man im Einkaufen, in Karriere, Macht, Reichtum und Ruhm; wer sich etwa mit Ellenbogen in einer Partei hocharbeite, werde darin zwar gut, habe aber nur genommen, „was sich gerade angeboten hat“ [0:29–0:30] [seine Sicht].",
    "❓ Die Aussage zu Drogen und körpereigenen Opiaten ist nicht geprüft."]),
 A("🧠 Das Stirnhirn als Gegenkraft", "0:31", "0:35", "stirn", [
    "Gegen die Verführung stehe das langfristige Denken: die exekutiven Funktionen des Stirnhirns.",
    "📌 Impulse kontrollieren, Frust aushalten, langfristig planen, Folgen überschauen – sonst merke man „erst dann in 20 Jahren“, dass es falsch war [0:31].",
    "📌 Jeder Mensch sei „hundertprozentig in der Lage“, sich zu befreien; die große Aufgabe sei, einander zu helfen, weniger verführbar zu sein [0:32].",
    "📌 Beispiele: zu Fuß gehen statt Auto, nicht zum Vergnügen um die Welt fliegen; der Spatz in der Hand gegen die Taube auf dem Dach [0:32–0:33].",
    "📌 Gedankenspiel: Ohne Verführbarkeit ginge „überhaupt nichts“ – kein Kind ließe sich zum Bravsein, kein Lehrer zum Erziehen verführen [0:33–0:34].",
    "🔗 Exekutive Funktionen im " + ABG + ": Kernfunktionen decken sich weitgehend, Einfühlung zählt die Übersicht nicht dazu."]),
 A("🏛 Erkenne dich selbst – Disziplin statt Gehorsam", "0:35", "0:39", "stirn", [
    "Sex und VR-Brillen, Maschinen und Gebrechlichkeit habe man noch hingenommen – wer aber das Denken abgebe, verliere das Eigentliche des Menschen.",
    "📌 Den Ausweg kenne man seit „3000 Jahren“ aus Delphi: Erkenne dich selbst – auch die eigene Bedürftigkeit [0:35].",
    "📌 Ein gut vernetzter Frontallappen lasse sich nicht unterrichten; es gebe keinen Lehrplan für Handlungsplanung und Folgenabschätzung [0:36–0:37].",
    "📌 Wer den Nutzen von Disziplin selbst erfahre, werde selbstdiszipliniert; Druck erzeuge nur Gehorsam [0:37–0:38] [seine Sicht].",
    "📌 Kinder sollten immer schneller schulreif werden, „inzwischen heißt es ja auch kriegstüchtig“ – für ihn eine „katastrophale“ Entwicklung, die aber zum Nachdenken zwinge [0:38].",
    "🔗 Delphi im " + ABG + ": belegt seit spätestens dem 5. Jh. v. Chr.; Delphi auch im " + SCH + "."],
   dazu=[zeiten]),
 A("🔓 Der Affe, der loslassen lernt", "0:39", "0:43", "ki", [
    "Die KI sei eine großartige Leistung, kein Unternehmer werde auf sie verzichten – das sei „völlig in Ordnung“.",
    "📌 Bild: der Affe, der das Werkzeug mit schmaler Hand nutzt, wenn er es braucht, und alles, was er allein kann, selbst tut – so baue er seine exekutiven Funktionen auf [0:39–0:40].",
    "📌 Der eigentliche Übergang vom Affen zum Menschen sei, unverführbar zu werden; Kant nannte das den Ausgang aus der selbstverschuldeten Unmündigkeit [0:40].",
    "📌 Bisher sei es für die Gesellschaft vorteilhaft gewesen, viele verführbare Menschen zu haben; mit der KI, die alle erfasse, komme das ans Ende [0:41–0:42] [seine Sicht].",
    "💬 „wir müssen versuchen, uns gegenseitig zu stärken“ [0:42]",
    "🔗 Kant im " + ABG + ": deckt sich; Kant zitiert Hüther auch im " + UNG + "."]),
 A("💬 Frage: Kann KI beim Denken helfen?", "0:43", "0:46", "frage", [
    "**[Gastgeberin]** Die Moderatorin fragt nach Publikumsfragen: Hilft geschicktes Prompten, die eigenen Fähigkeiten auszubauen? Die KI zeige ja, wenn eine Frage unpräzise war.",
    "📌 Hüther: Er habe einen eigenen Text von der KI verbessern lassen; das Ergebnis sei „Dimensionen besser“ gewesen – sie habe nur seine Logikbrüche entfernt [0:43–0:44].",
    "📌 Dann habe er gemerkt: Der logische Text „lebt nicht mehr“; er brauche Fehler, Unsicherheit und Vages – also schreibe er lieber selbst [0:45].",
    "❓ „aus Slides“ (Herkunft der Fragen) [unklar] [0:43]."]),
 A("🏁 Überholen ohne einzuholen", "0:46", "0:48", "frage", [
    "**[Gastgeberin]** Wer KI bewusst nicht nutzt – Fahrrad statt Auto –, riskiere, nicht mehr konkurrenzfähig zu sein. Wonach soll man entscheiden?",
    "📌 Hüther: Verbraucher sollten wählen, wo sich jemand Mühe gegeben hat; Hersteller sollten fragen, ob immer härterer Wettbewerb langfristig trägt [0:46].",
    "📌 Er zitiert Walter Ulbricht: „überholen ohne einzuholen“ – für ihn: einen anderen, kürzeren, nachhaltigeren Weg gehen [0:47] [seine Sicht].",
    "🔗 Ulbricht im " + ABG + ": deckt sich – die Losung stammt aus der DDR-Wirtschaftspolitik um 1970."]),
 A("🧩 Was der Maschine fehlt", "0:48", "0:51", "frage", [
    "**[Gastgeberin]** Welche Fähigkeiten sollten Gründer neben dem Stirnhirn stärken – oder entwickeln sie sich durch die KI von selbst?",
    "📌 Hüther: Lange galt der Verstand als das, was uns vom Affen unterscheidet; nun hätten wir ein Gerät gebaut, das schlauer ist als wir – „eine Kränkung“ [0:48–0:49].",
    "📌 Maschinen hätten keine Bedürfnisse und keine Absicht; Kreativität sei die Suche nach einer Lösung für ein Bedürfnis [0:49–0:50] [seine Sicht].",
    "📌 Ob KI Bewusstsein habe oder denke: „Weiß ich nicht“ – erst müsse man Bewusstsein, Denken und Intelligenz bestimmen [0:50].",
    "❓ Aussagen über Bewusstsein und Bedürfnisse von Maschinen sind Deutungen; sie wurden nicht als Abgleich-Punkt geprüft."])]
assert len(AB) == NAB, len(AB)
T = [(re.search(r"\[(\d:\d\d)–", b["titel"]).group(1), re.search(r"–(\d:\d\d)\]", b["titel"]).group(1), re.sub(r"^\S+\s|\s\[.*$", "", b["titel"]), b["th"]) for b in AB]
mi = lambda s: int(s.split(":")[0]) * 60 + int(s.split(":")[1])

FI = {"evo": "🐒", "arbeit": "🔨", "hirn": "⚡", "verf": "🍌", "ki": "🤖", "stirn": "🧠", "frage": "💬"}
SATZ = {
 "evo": ("Nacktheit durch Partnerwahl und Arbeit nach Engels – zwei frühere Sprünge vom Affen zum Menschen [seine Sicht].", [
    "„Der nackte Affe“ als Ausgangspunkt.",
    "Haut und Gehirn aus dem Ektoderm: langsamere Reifung, komplexeres Hirn.",
    "Engels: Tätigsein und Werkzeuge formen den Menschen."]),
 "arbeit": ("Was Maschinen abnehmen, verlernen wir – im Kopf und im Körper [seine Sicht].", [
    "500 Meter zum Bäcker mit dem Auto.",
    "Rückbildung als Grund für Rückenbeschwerden.",
    "Bewusst verzichten: „wo der Affe aufhört“."]),
 "hirn": ("Das Gehirn sucht den sparsamsten Zustand – und belohnt jede schnelle Lösung [seine Sicht].", [
    "Inkohärenz kostet Energie, Lösung bringt Begeisterung.",
    "Botenstoffe „wie Dünger“ verankern das Muster.",
    "Ob die Lösung langfristig gut ist, ist dem Gehirn egal."]),
 "verf": ("Wir alle sind verführbar – vom Köder in der Affenfalle bis zu VR, Drogen und Karriere [seine Sicht].", [
    "Die Affenfalle als Bild.",
    "VR-Brillen und Japan als Sackgasse.",
    "Ersatz für Verbundenheit und Freiheit: Kaufen, Macht, Ruhm."]),
 "ki": ("KI kann fast alles – wer ihr alles überlässt, verliert das Denken [seine Sicht].", [
    "Drei Fähigkeiten in Gefahr: Partnerwahl, Gestalten, Verstehen.",
    "Nutzen ja, aber wie der Affe, der loslassen kann.",
    "Mit der KI endet der Vorteil verführbarer Massen."]),
 "stirn": ("Gegen Verführung hilft ein durch Erfahrung gestärktes Stirnhirn – nicht Unterricht und Druck [seine Sicht].", [
    "Exekutive Funktionen: Impulse hemmen, planen, Folgen abschätzen.",
    "Erkenne dich selbst – seit Delphi.",
    "Selbstdisziplin entsteht durch Erfahrung, Druck erzeugt Gehorsam."]),
 "frage": ("In der Fragerunde: KI als Lektor, Wettbewerb und was den Menschen von der Maschine unterscheidet.", [
    "Der KI-verbesserte Text „lebt nicht mehr“.",
    "„Überholen ohne einzuholen“ als Strategie.",
    "Maschinen haben keine Bedürfnisse und keine Absicht."])}
felder = []
for th in _RF:
    ab = [t for t in T if t[3] == th]
    felder.append({"k": th, "n": next(x["n"] for x in TH if x["k"] == th), "i": FI[th], "von": ab[0][0], "bis": ab[-1][1],
                   "min": sum(mi(b) - mi(a) for a, b, _, _ in ab), "satz": SATZ[th][0], "kern": SATZ[th][1], "st": zaehl(th)})
GES = sum(f["min"] for f in felder)
themen = {"typ": "themenfelder", "k": K, "titel": "🧭 Worum es geht – sieben Themen",
    "text": "Der Balken zeigt die Anteile an %d Minuten (Vortrag und Fragerunde). Karte antippen: Kernaussagen und Sprung ins Video." % GES,
    "felder": felder}

BT_TEXT = "Hier steht nur, ob Gesagtes und Daten übereinstimmen – kein Urteil darüber, wer Recht hat. Punkt antippen: Daten und Quelle."
bilanz = {"typ": "bilanz", "k": K, "titel": "⚖️ Abgleich auf einen Blick", "text": BT_TEXT, "punkte": P, "zeige": 8, "mehr": "Alle %d Punkte mit Quellen" % len(P)}

faden = abs_("Drei Leitgedanken", [
    "[seine Sicht] Die Menschwerdung ist ein Prozess der Selbstentfaltung in Sprüngen – Nacktheit, Arbeit, jetzt KI. Jeder Sprung öffnet neue Möglichkeiten und zugleich eine bequeme Sackgasse.",
    "[seine Sicht] Weil das Gehirn Energie spart, greifen Menschen zur schnellen Lösung und werden verführbar; Gesellschaften haben davon bisher profitiert.",
    "[seine Sicht] Der eigentliche Schritt zum Menschen ist, unverführbar zu werden: sich selbst erkennen und das Stirnhirn durch eigene Erfahrung stärken – auch und gerade im Umgang mit KI. Was Daten dazu sagen, steht im Abgleich."])

hinweis = hin("**Gesundheit:** Wo es im Vortrag um Gehirn, Drogen oder Beschwerden geht, ist das als „[seine Sicht]“ gekennzeichnet; daneben steht, was Studien und Daten sagen. Das ist keine Empfehlung. Die Bewertung bleibt bei dir.")

steck = tab(["🗂 Steckbrief", ""],
    ["Titel", "Gerald Hüther – KI und die Menschwerdung des Affen | Summit 2026"],
    ["Kanal", "EntrepreneurshipTV (YouTube) – " + L("Video ansehen", URL)],
    ["Form", "Vortrag vor Publikum (rund 42 Min.), danach drei Fragen einer Moderatorin (rund 8 Min.); ihr Name fällt im Transkript nicht ❓"],
    ["Anlass", "Entrepreneurship Summit 2026, 16.–18.10.2026, Henry-Ford-Bau Berlin – " + L("Veranstalter", SUMMIT) + "; laut Hüther an einem Sonntagmorgen [0:00], also wohl am 18.10.2026 ❓"],
    ["Gast", "Gerald Hüther, geboren 1951 in Emleben – " + L("Deutsche Biographie", DBIO) + "; Neurobiologe, Autor, Vorstand der Akademie für Potentialentfaltung"],
    ["Länge", "51 Min."],
    ["Datum", "2026 ❓ – Veröffentlichungsdatum nicht gefunden (Transkript abgerufen am 03.12.2026)"],
    ["Grundlage", "automatisch erzeugte Untertitel; Hörfehler berichtigt („Verfügbarkeit“ → Verführbarkeit, „Hüter“ → Hüther); Unklares mit ❓"],
    ["Umschrieben", "Eine veraltete Bezeichnung für Menschen in Afrika [0:16–0:17] ist neutral wiedergegeben (Jäger in Teilen Afrikas)."],
    ["Auch bei Hüther", UNG + " · " + SCH])

diagramme = {"typ": "diagramme", "titel": "📊 Die Zahlen auf einen Blick", "text": "Dunkelgrau: im Vortrag genannt. Farbig: Studien und amtliche Daten.",
    "tafeln": [{"n": "Gehirn und Energie", "b": hirnenergie}, {"n": "Zeitspannen", "b": zeiten}, {"n": "Japan", "b": japan}]}
baum = {"typ": "baum", "titel": "🌳 Themenbaum des Vortrags", "wurzel": "Vom Affen zum Menschen",
  "unter": "Gerald Hüther · Summit 2026 · 51 Min.",
  "knoten": [
   {"t": "🐒 Vom Affen zum Menschen", "k": [{"t": "Der nackte Affe [0:01]"}, {"t": "Haut und Hirn [0:04]"}, {"t": "Engels und die Arbeit [0:11]"}]},
   {"t": "🔨 Arbeit und Maschinen", "k": [{"t": "Auto zum Bäcker [0:14]"}, {"t": "Verlernen, Rücken [0:15]"}]},
   {"t": "⚡ Gehirn und Energie", "k": [{"t": "Sparsamster Zustand [0:19]"}, {"t": "Begeisterung, Dünger [0:21]"}]},
   {"t": "🍌 Verführbarkeit", "k": [{"t": "VR-Brillen [0:06]"}, {"t": "Affenfalle [0:17]"}, {"t": "Japan [0:22]"}, {"t": "Drogen, Karriere [0:27]"}]},
   {"t": "🤖 Künstliche Intelligenz", "k": [{"t": "Alles kann der Avatar [0:24]"}, {"t": "Loslassen lernen [0:39]"}, {"t": "Ende der Verführbarkeit [0:41]"}]},
   {"t": "🧠 Stirnhirn und Erziehung", "k": [{"t": "Exekutive Funktionen [0:31]"}, {"t": "Erkenne dich selbst [0:35]"}, {"t": "Disziplin, Gehorsam [0:37]"}]},
   {"t": "💬 Fragerunde", "k": [{"t": "KI als Lektor [0:43]"}, {"t": "Ulbricht [0:46]"}, {"t": "Bedürfnisse [0:49]"}]}]}
klapp = lambda t, u, *b: {"typ": "klapp", "titel": t, "unter": u, "bloecke": list(b)}
r1 = R(K, G + ": Überblick", kopf, kurz, themen, diagramme, bilanz, hinweis,
       klapp("🔦 Aus Hüthers Sicht – der rote Faden", "sein Standpunkt in drei Sätzen", faden),
       klapp("🌳 Themenbaum und Skizzen", "Gliederung des Vortrags, zwei Zeichnungen", baum,
             {"typ": "illu", "id": "summit_stufen", "titel": "Skizze: Drei Sprünge, drei Sackgassen (Darstellung laut Hüther, schematisch)"},
             {"typ": "illu", "id": "summit_ektoderm", "titel": "Skizze: Was aus dem Ektoderm wird (belegter Ablauf der Embryonalentwicklung)"}),
       klapp("🗂 Steckbrief", "Kanal, Anlass, Länge, Grundlage", steck))

# ---------- Reiter 2: Vortrag ----------
r2 = R(K + "ab", G + ": Vortrag",
       txt("Das Band zeigt die Themen im Zeitverlauf. Abschnitt antippen: Kernaussagen 📌, kurze Zitate 💬, Ergänzungen 📚 und Offenes ❓; Fragen der Moderatorin in der Fragerunde sind fett markiert. Wo es passt, steht das Diagramm im Abschnitt. Zeitangaben springen ins Video."),
       {"typ": "gespraech", "dauer": "0:51", "themen": TH, "teile": [{"von": a, "bis": b, "t": t, "th": th} for a, b, t, th in T]},
       *AB)

# ---------- Reiter 3: Zeitachse und Verzeichnisse ----------
def Z(z, j, t, f="", e=False): return {"z": z, "j": j, "t": t, "f": ("[%s]" % f) if f else "", "e": e}
zeit = {"typ": "zeitachse", "titel": "🗓 Zeitachse – Ereignisse, die im Vortrag vorkommen", "eintraege": [
    Z("📚 vor rund 300.000 Jahren", -298000, "Älteste bekannte Funde des Homo sapiens (Jebel Irhoud, Marokko).", "0:01", True),
    Z("„100.000 Jahre“", -98000, "So lange läuft laut Hüther die Menschheitsentwicklung („oder wie lange“).", "0:01"),
    Z("„seit 3000 Jahren“", -1000, "„Erkenne dich selbst“ in Delphi – so Hüthers Zeitangabe.", "0:35"),
    Z("📚 spätestens 5. Jh. v. Chr.", -450, "Der Spruch ist am Apollon-Tempel in Delphi belegt; das genaue Datum ist unbekannt.", "0:35", True),
    Z("📚 30.09.1784", 1784, "Kant datiert seinen Aufsatz zur Aufklärung: „Ausgang … aus seiner selbst verschuldeten Unmündigkeit“.", "0:40", True),
    Z("📚 viktorianische Zeit", 1860, "Englische Berichte über die „Affenfalle“ mit Köder in Kokosnuss oder Gefäß (genaue Jahre ❓).", "0:17", True),
    Z("📚 Frühjahr 1876", 1876, "Engels schreibt „Anteil der Arbeit an der Menschwerdung des Affen“; die Schrift bleibt unvollendet.", "0:11", True),
    Z("📚 1896", 1896, "Engels’ Schrift erscheint nach seinem Tod.", "0:11", True),
    Z("20. Jahrhundert", 1950, "Maschinenzeitalter – „bis auf den Mond“ (laut Hüther).", "0:13"),
    Z("📚 1951", 1951, "Gerald Hüther wird in Emleben (Thüringen) geboren.", "", True),
    Z("📚 1967", 1967, "Desmond Morris veröffentlicht „The Naked Ape“ („Der nackte Affe“).", "0:01", True),
    Z("„als ich so 20 war“", 1971, "Laut Hüther war „Der nackte Affe“ damals ein berühmtes Buch.", "0:01"),
    Z("📚 um 1970", 1970, "Ulbricht hält in der Wirtschaftskrise an der Losung „überholen ohne einzuholen“ fest.", "0:46", True),
    Z("📚 30.07.1970", 1970, "Die „Welt“ berichtet über das Scheitern der Losung.", "0:46", True),
    Z("📚 1987", 1987, "Japan: 43,1 % der unverheirateten Männer und 65,3 % der Frauen (18–34) ohne sexuelle Erfahrung.", "0:22", True),
    Z("📚 2001", 2001, "Attwell und Laughlin: Energiebudget des Gehirns (rund 20 % des Ruheumsatzes).", "0:19", True),
    Z("📚 2003", 2003, "Pagel und Bodmer: Nacktheit als Schutz vor Parasiten, verstärkt durch sexuelle Selektion.", "0:02", True),
    Z("„vor 20 Jahren“", 2006, "Hüther probiert in Frankfurt eine VR-Brille aus.", "0:06"),
    Z("📚 10.09.2009", 2009, "Max-Planck-Gesellschaft: Nervenimpulse sind sparsamer als gedacht.", "0:19", True),
    Z("📚 2010", 2010, "Japan: 36,2 % der unverheirateten Männer und 38,7 % der Frauen (18–34) ohne sexuelle Erfahrung.", "0:22", True),
    Z("📚 2012", 2012, "Übersicht von Sutou: Keine Erklärung der menschlichen Nacktheit ist schlüssig belegt.", "0:02", True),
    Z("📚 2013", 2013, "Diamond: Fachübersicht zu exekutiven Funktionen.", "0:31", True),
    Z("📚 07.06.2017", 2017, "Max-Planck-Institut: Homo sapiens rund 100.000 Jahre älter als gedacht.", "0:01", True),
    Z("📚 2019", 2019, "Ghaznavi u. a.: Anteil Unerfahrener unter Erwachsenen von 18 bis 39 in Japan stieg 1992–2015.", "0:22", True),
    Z("📚 10.03.2021", 2021, "RKI veröffentlicht BURDEN 2020: 61,3 % mit Rückenschmerzen in 12 Monaten.", "0:15", True),
    Z("📚 03.01.2025", 2025, "Gerlich: Befragung zu KI-Nutzung, Auslagern von Denkarbeit und kritischem Denken.", "0:25", True),
    Z("📚 16.–18.10.2026", 2026, "Entrepreneurship Summit 2026 in Berlin.", "", True),
    Z("Sonntagmorgen (wohl 18.10.2026 ❓)", 2026, "Hüthers Vortrag beim Summit.", "0:00"),
    Z("heute", 2026, "Japan: neue Angebote, die jungen Menschen Körperkontakt beibringen (laut Hüther).", "0:23"),
    Z("heute", 2026, "KI kann „fast alles“ lernen, was Menschen lernen können – der dritte Sprung.", "0:23"),
    Z("📚 03.12.2026", 2026, "Transkript abgerufen; Veröffentlichungsdatum des Videos nicht gefunden.", "", True)]}
zeit["eintraege"].sort(key=lambda e: e["j"])
personen = tab(["👤 Person", "Wer", "Im Vortrag", "Fundstelle"],
    ["Gerald Hüther", "Neurobiologe, Autor, Vorstand der Akademie für Potentialentfaltung", "Redner", "–"],
    ["Moderatorin (Name ❓)", "Moderation beim Summit", "drei Fragen aus dem Publikum", "[0:42]"],
    ["Desmond Morris", "Zoologe, Verhaltensforscher; „Der nackte Affe“ (1967)", "Ausgangspunkt der ersten Stufe", "[0:01]"],
    ["Friedrich Engels", "Philosoph und Ökonom (1820–1895 📚)", "„Anteil der Arbeit an der Menschwerdung des Affen“", "[0:11]"],
    ["VR-Entwickler in Frankfurt", "ungenannt", "„Pornoindustrie“ als Geldgeber", "[0:06]"],
    ["Immanuel Kant", "Philosoph", "selbstverschuldete Unmündigkeit", "[0:40]"],
    ["Walter Ulbricht", "SED-Chef der DDR", "„überholen ohne einzuholen“", "[0:46]"],
    ["Attwell, Laughlin 📚", "Neurowissenschaftler", "Energiebudget des Gehirns", "–"],
    ["Mark Pagel, Walter Bodmer 📚", "Evolutionsbiologe, Genetiker", "Nacktheit und Parasiten", "–"],
    ["Adele Diamond 📚", "Entwicklungsneurowissenschaftlerin", "Übersicht exekutive Funktionen", "–"],
    ["Peter Ueda, Cyrus Ghaznavi u. a. 📚", "Forschende (Universität Tokio)", "Studie zu Japan", "–"],
    ["Michael Gerlich 📚", "SBS Swiss Business School", "Studie zu KI und Denken", "–"])
studien = tab(["📚 Studie oder Schrift", "Worum es geht", "Fundstelle", "Link"],
    ["Morris 1967", "„The Naked Ape“", "[0:01]", L("Wikipedia", MORRIS)],
    ["Engels 1876 (erschienen 1896)", "„Anteil der Arbeit an der Menschwerdung des Affen“", "[0:11]", L("Volltext", ENGT)],
    ["Kant 1784", "„Beantwortung der Frage: Was ist Aufklärung?“", "[0:40]", L("Volltext beim GHI", KANT)],
    ["Pagel und Bodmer 2003 📚", "Nacktheit und Parasiten", "[0:02]", L("Universität Oxford", PAGEL)],
    ["Sutou 2012 📚", "Übersicht der Nacktheits-Hypothesen", "[0:02]", L("PMC", SUTOU)],
    ["Clay und Zuberbühler 2012 📚", "Genitalkontakte bei Bonobo-Weibchen", "[0:02]", L("Scientific Reports", BONO)],
    ["UNSW Embryology 📚", "Abkömmlinge des Ektoderms", "[0:04]", L("UNSW", EKTO)],
    ["Attwell und Laughlin 2001 📚", "Energiebedarf des Gehirns", "[0:19]", L("BioNumbers", BION)],
    ["IPSS 2010 📚", "Japans Erhebung zu Ehe und Geburten", "[0:22]", L("IPSS", IPSS)],
    ["Ghaznavi u. a. 2019 📚", "Unerfahrene Erwachsene in Japan 1987–2015", "[0:22]", L("BMC Public Health", GHAZ)],
    ["Gerlich 2025 📚", "KI-Nutzung und kritisches Denken", "[0:25]", L("Societies", GERL)],
    ["Diamond 2013 📚", "Exekutive Funktionen", "[0:31]", L("Annual Review", DIAM)],
    ["RKI BURDEN 2020 📚", "Rücken- und Nackenschmerzen", "[0:15]", L("RKI", RKI)],
    ["Hublin u. a. 2017 📚", "Älteste Homo-sapiens-Funde", "[0:01]", L("MPI EVA", EVA)])
begriffe = tab(["📖 Begriff", "Bedeutung", "Fundstelle"],
    ["Sexuelle Selektion", "Auslese über die Partnerwahl", "[0:03]"],
    ["Ektoderm", "äußeres Keimblatt des Embryos; daraus Oberhaut, Haarfollikel-Teile und Nervensystem 📚", "[0:04]"],
    ["Neuroektoderm", "Teil des Ektoderms, aus dem Neuralplatte, Gehirn und Rückenmark entstehen 📚", "[0:04]"],
    ["Breakthrough Innovation", "bei Hüther: ein evolutionärer Durchbruch", "[0:05]"],
    ["Selbstorganisation", "Ordnung entsteht ohne äußeren Plan – bei Hüther Grundprinzip des Gehirns", "[0:07]"],
    ["Plastizität", "Formbarkeit des Gehirns zeitlebens", "[0:09]"],
    ["Möglichkeitsraum", "bei Hüther: das Potenzial, das ein Mensch entfalten kann", "[0:09]"],
    ["Sackgasse", "bei Hüther: bequeme Lösung, die die Entfaltung beendet", "[0:07]"],
    ["Verführbarkeit", "Neigung, die schnelle Lösung zu nehmen (in den Untertiteln oft „Verfügbarkeit“)", "[0:18]"],
    ["Kohärenz / Inkohärenz", "bei Hüther: Zustand, in dem alles zusammenpasst / Durcheinander mit hohem Energiebedarf", "[0:19]"],
    ["Endogene Opiate", "körpereigene opiatähnliche Stoffe", "[0:27]"],
    ["Ersatzbefriedigung", "Ersatz für ein unerfülltes Bedürfnis", "[0:29]"],
    ["Exekutive Funktionen", "Steuerungsfähigkeiten wie Hemmung, Arbeitsgedächtnis, geistige Flexibilität 📚", "[0:31]"],
    ["Frontallappen", "Stirnlappen des Großhirns; bei Hüther Sitz der exekutiven Funktionen", "[0:35]"],
    ["Erkenne dich selbst", "griechisch „gnothi seauton“, Spruch am Apollon-Tempel in Delphi", "[0:35]"],
    ["Selbstverschuldete Unmündigkeit", "Kant: Unvermögen, sich des eigenen Verstandes ohne Anleitung zu bedienen", "[0:40]"],
    ["Kognitives Auslagern", "Denkarbeit an Werkzeuge abgeben („cognitive offloading“) 📚", "[0:25]"],
    ["Intentionalität", "Absicht, Gerichtetsein auf ein Ziel", "[0:50]"])
_ST = {"g": "deckt sich", "t": "teils", "u": "Unterschied", "o": "offen ❓", "": "nicht geprüft"}
zahlen = tab(["📊 Zahl im Vortrag", "Angabe", "Stand im Abgleich", "Fundstelle"],
    *[[n, w, _ST[s], "[%s]" % f] for n, w, s, f in [
    ("Schritte vom Affen zum Menschen", "drei", "", "0:00"),
    ("Hüthers Alter bei „Der nackte Affe“", "„so 20“", "t", "0:01"),
    ("Menschheitsentwicklung", "100.000 Jahre", "t", "0:01"),
    ("VR-Brille in Frankfurt", "vor 20 Jahren", "o", "0:06"),
    ("Werkzeug-Entwicklung", "„was weiß ich, 100.000 Jahre“", "t", "0:13"),
    ("Weg zum Bäcker", "500 m", "", "0:14"),
    ("Fehler merken nach", "20 Jahren", "", "0:31"),
    ("Fähigkeit, sich zu befreien", "„hundertprozentig“", "", "0:32"),
    ("„Erkenne dich selbst“ in Delphi", "seit 3000 Jahren", "t", "0:35"),
    ("Dauer bis zur Einsicht", "2000 Jahre", "", "0:40"),
    ("Fragen der Moderatorin", "„zwei, drei“", "", "0:43"),
    ("andere überholt, ohne einzuholen", "„tausendmal“", "", "0:47")]])
r3 = R(K + "zeit", G + ": Zeitachse",
       txt("Oben die Ereignisse in zeitlicher Folge; Einträge mit 📚 sind Ergänzungen, die im Vortrag nicht oder ohne Datum vorkommen. Darunter vier Verzeichnisse zum Aufklappen."),
       zeit,
       klapp("👤 Personen", "%d Einträge" % len(personen["zeilen"]), personen),
       klapp("📚 Studien und Schriften", "mit Fundstelle und Link", studien),
       klapp("📖 Begriffe", "von sexueller Selektion bis Intentionalität", begriffe),
       klapp("📊 Zahlen-Verzeichnis", "jede genannte Zahl mit dem Stand des Abgleichs", zahlen))

# ---------- Reiter 4: Abgleich ----------
diagr4 = {"typ": "diagramme", "titel": "📊 Diagramme zum Abgleich", "text": "Dunkelgrau: im Vortrag genannt. Farbig: Studien und amtliche Daten.",
    "tafeln": [{"n": "Gehirn und Energie", "b": hirnenergie}, {"n": "Zeitspannen", "b": zeiten}, {"n": "Japan", "b": japan},
               {"n": "Rücken und Nacken", "b": ruecken}]}
PS = dict(pruefstand=True)
ps_text = dict(txt("**Gleicher Maßstab für beide Seiten.** Oben steht, was Daten und Studien zu den Aussagen sagen. Hier steht, was auf Seiten von Staat und Institutionen belegt ist. Der Vortrag berührt den Staat nur am Rand (Ulbrichts Losung, Schule, „kriegstüchtig“); deshalb ist dieser Teil kurz. Nur Punkte mit Quelle; die Bewertung bleibt bei dir."), **PS)
ps_staat = dict(tab(["🏛️ Staat und Institutionen im Prüfstand", "Was belegt ist 📚", "Quelle"],
    ["DDR-Losung „überholen ohne einzuholen“", "Laut Bundeszentrale für politische Bildung trieb Ulbricht mit dieser Formel Ingenieure, Betriebsleiter und Arbeiter zu Höchstleistungen an und hielt in der Wirtschaftskrise 1970 an diesem Kurs fest. Die „Welt“ beschrieb am 30.07.1970 das Scheitern der Losung.", L("bpb", BPB) + " · " + L("Die Welt bei GHDI", WELT)]), **PS)
ps_daten = dict(tab(["📉 Daten, die nicht erhoben wurden", "Was dazu belegt ist 📚", "Quelle"],
    ["Langzeitdaten zu KI-Nutzung und Denkfähigkeit", "Die geprüfte Studie beruht auf einer einmaligen Befragung mit Selbstauskünften; der Autor selbst fordert Längsschnitt- und Experimentalstudien. Eine amtliche Erhebung dazu wurde nicht gefunden.", L("Gerlich 2025", GERL)],
    ["Ursachen von Rückenschmerzen über die Zeit", "BURDEN 2020 misst die Häufigkeit in einer Telefonbefragung (2019/2020); nach Ursachen wie Bewegungsmangel durch Technik fragt sie nicht.", L("RKI, BURDEN 2020", RKI)]), **PS)
ps_fragen = dict(abs_("Fragen", [
    "Gibt es in Deutschland eine Erhebung, die KI-Nutzung und Denk- oder Lernfähigkeiten über mehrere Jahre verfolgt?",
    "Wird die Befragung BURDEN 2020 wiederholt, sodass sich Veränderungen bei Rückenschmerzen über die Zeit erkennen lassen?"]), **PS)
ps_stand = dict(abs_("⚖️ Stand der Belege", [
    "Belegt ist, worauf sich mehrere Aussagen Hüthers stützen: Engels’ Schrift über die Arbeit, Kants Satz von der selbstverschuldeten Unmündigkeit, Ulbrichts Losung, die Herkunft von Haut und Gehirn aus dem Ektoderm, der hohe Energiebedarf des Gehirns und ein Zusammenhang zwischen KI-Nutzung und schwächerem kritischem Denken in einer Befragung.",
    "Ebenso belegt ist, wo die Daten anders oder vorsichtiger aussehen: Für die Nacktheit gibt es mehrere Erklärungen, keine ist gesichert; Homo sapiens ist rund 300.000 Jahre alt; „Erkenne dich selbst“ ist seit spätestens dem 5. Jh. v. Chr. belegt; in Japan lag der Anteil Unerfahrener 1987 höher als 2010.",
    "Offen bleiben die Kopplung von Haut- und Hirnreifung, die Botenstoffe „wie Dünger“, die Affenfalle als Jagdweise, die Finanzierung der VR-Entwicklung, VR als Ursache in Japan und die Japan-Werte nach 2010.",
    "Ein Urteil, wer Recht hat, steht hier nicht. Die Bewertung bleibt bei dir."]), **PS)
offen = abs_("❓ Offen geblieben", [
    "Veröffentlichungsdatum des Videos; Name der Moderatorin; genauer Tag des Vortrags (wohl 18.10.2026).",
    "Kopplung von Haut- und Hirnreifung über das Ektoderm: keine Quelle gefunden.",
    "Bonobos „vorn nackt“: nicht geprüft.",
    "Ausschüttung der Botenstoffe gerade beim Finden einer Lösung: in den Übersichtsarbeiten nicht eigens untersucht.",
    "Affenfalle als tatsächliche Jagdweise: nicht belegt.",
    "VR-Entwicklung durch die Pornoindustrie bezahlt: nicht geprüft.",
    "Japan: Werte für 2015 und 2021 der amtlichen Erhebung konnten nicht geöffnet werden; VR-Brillen als Ursache untersucht keine Quelle.",
    "„In Regensburg“ [0:15] in den Untertiteln: unklar.",
    "Inhalt der Korrektur zur Studie von Gerlich (September 2025): nicht eingesehen."])
def _links(*objs):
    aus, seh = [], set()
    def lauf(o):
        if isinstance(o, str):
            for t, u in re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", o):
                if u not in seh and u != URL: seh.add(u); aus.append([t, u])
        elif isinstance(o, dict): [lauf(v) for v in o.values()]
        elif isinstance(o, (list, tuple)): [lauf(v) for v in o]
    lauf(objs); return aus
quellen4 = {"typ": "quellen", "eintraege": [[VT, URL]] + _links(P, diagr4, jkurs, ps_staat, ps_daten, studien, steck)}
r4 = R(K + "abgleich", G + ": Abgleich",
       txt("Zuerst die Diagramme, dann alle %d Punkte nach Themen, dann der Prüfstand für Staat und Institutionen. Oben steht jeweils die Aussage aus dem Vortrag, darunter Daten und Quelle. **Keine Empfehlung.**" % len(P)),
       diagr4, jkurs,
       {"typ": "bilanz", "k": K, "titel": "⚖️ Alle Punkte", "text": BT_TEXT, "punkte": P, "filter": True, "zu": True, "gruppen": True},
       ps_text,
       dict(klapp("🏛️ Staat und Institutionen im Prüfstand", "1 belegter Punkt mit Quelle", ps_staat), **PS),
       dict(klapp("📉 Daten, die nicht erhoben wurden", "2 Lücken: KI und Denken, Ursachen von Rückenschmerz", ps_daten), **PS),
       dict(klapp("❓ Offene Fragen an die Institutionen", "2 Fragen, aus den Punkten abgeleitet", ps_fragen), **PS),
       ps_stand,
       klapp("❓ Offen geblieben", "was nicht belegt oder nicht geprüft werden konnte", offen),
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
