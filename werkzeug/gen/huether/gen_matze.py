"""Hüther-Video „Hirnforscher erklärt, was mit uns los ist“ (Kanal Hotel Matze, Kürzel matze).
Stand 03.12.2026: neuer Folgen-Aufbau (Überblick mit Themenfeldern, Diagramm-Reitern, Abgleich-Bilanz; Diagramme in den Abschnitten).
Aufruf aus dem Repo-Hauptordner:  python3 werkzeug/gen/huether/gen_matze.py  → schreibt die vier Reiter bei A-13 vor „web“.
Testlauf:  QW_Q=<ordner>/test.html python3 <ordner>/gen_matze.py"""
import json, os, re, sys
sys.path.insert(0, 'werkzeug')
from bausteine import *

K = "matze"; G = "Hotel Matze"; AUTOR = "huether"
URL = "https://www.youtube.com/watch?v=of4WNxLg_6w"
SCHULTZ = "https://doi.org/10.31887/DCNS.2016.18.1/wschultz"
CHARB = "https://doi.org/10.1016/j.neuropharm.2013.08.028"
GHITZA = "https://doi.org/10.1016/j.neubiorev.2009.11.009"
SPEKA = "https://www.spektrum.de/news/viele-ursprungsgebiete-fuer-den-ackerbau/1200404"
FAZK = "https://hrk.de/hrk-at-a-glance/library/online-catalogue/export/ich-sah-vor-mir-die-anfaenge-einer-grammatik-der-biologie-dies-ist-die-letzte-sequenz-des-menschlic"
WISSD = "https://wissenschaft.de/artikel/biotechnologische-aera-in-der-frankfurter-allgemeinen"
TITEL = "Hirnforscher erklärt, was mit uns los ist - Gerald Hüther"
L = lambda t, u: "[%s](%s)" % (t, u)
ABG = "{{a:huether-" + K + "abgleich|Abgleich}}"
UNG = "{{a:huether-ungeskriptet|{ungeskriptet}-Gespräch}}"
# ---------- geprüfte Quellen (alle am 03.12.2026 geöffnet) ----------
DRAG = "https://www.nature.com/articles/427311a"
DRIEM = "https://pmc.ncbi.nlm.nih.gov/articles/PMC2447176/"
CEL = "https://www.genome.gov/10000570/1998-release-complete-animals-genome-sequence"
HGP = "https://www.genome.gov/12513430/2004-release-ihgsc-describes-finished-human-sequence"
DECI = "https://depts.washington.edu/techdocs/papers/deciExtrinsicRewardsAndIntrinsicMotivation99.pdf"
SDT = "https://selfdeterminationtheory.org/SDT/documents/2000_RyanDeci_SDT.pdf"
RKI = "https://infodienst.bioeg.de/gesundheitsfoerderung/fachinformationen/depressive-und-angstsymptomatik-bei-erwachsenen-in-deutschland-ergebnisse-aus-dem-panel-gesundheit-in-deutschland-2024/"
FB = "https://www.nature.com/articles/s41586-023-06297-w"
BPB77 = "https://www.bpb.de/kurz-knapp/hintergrund-aktuell/576893/1976-bundestag-reformiert-das-ehe-und-familienrecht/"
VAETER = "https://www.statistikportal.de/de/nachhaltigkeit/ergebnisse/ziel-5-geschlechtergleichheit/vaeterbeteiligung-beim-elterngeld"
AAS = "https://pmc.ncbi.nlm.nih.gov/articles/PMC10620455/"
GALLUP = "https://gallup.com/file/de/657716/Engagement-Index-Deutschland-Report-2024.pdf"
KRANK = "https://www.destatis.de/DE/Themen/Arbeit/Arbeitsmarkt/Indikatoren-Qualitaet-Arbeit/Dimension-2/krankenstand.html"
HEXE = "https://www.dhm.de/archiv/ausstellungen/hexenwahn/aufsaetze/01.htm"
ZUK = "https://www.bundesregierung.de/resource/blob/2065474/412978/69fdcaf2e96f095b3d2afb4c9abca97d/2012-08-28-expertendialog-bericht-kurzf-data.pdf?download=1"
RASF = "https://www.bpb.de/lernen/digitale-bildung/werkstatt/259281/ein-schulfach-das-verantwortung-heisst/"
NABU = "https://www.nabu.de/tiere-und-pflanzen/voegel/portraets/neuntoeter/"
PODN = "https://podnews.net/podcast/iafb"

# ---------- Abgleich-Punkte (g deckt sich · t teils · u Unterschied · o offen) ----------
P = [
 dict(th="hirn", f="0:07", st="t", top=1, a="Ein Mann lernte, mit fünf Bällen zu jonglieren; ein halbes Jahr später zeigte sein Gehirn eine neue Verschaltung.",
      s="Die bekannte Studie dazu (Nature, Januar 2004) ließ Freiwillige drei Bälle jonglieren und maß nach drei Monaten: Die graue Substanz in Bereichen für das Sehen von Bewegung nahm vorübergehend zu. Eine Folgestudie von 2008 fand das schon nach sieben Tagen Übung; nach dem Ende der Übung ging die Zunahme zurück. Fünf Bälle und ein halbes Jahr finden sich in den geprüften Arbeiten nicht.",
      q=L("Draganski u. a. 2004, Nature", DRAG) + " · " + L("Folgestudie 2008, PMC", DRIEM)),
 dict(th="hirn", f="0:05", st="t", a="Bis in die 1990er galt: Ein ausgereiftes Gehirn ändert sich nicht mehr; dann zeigte sich, dass es lebenslang formbar ist.",
      s="Dass sich auch das erwachsene Gehirn durch Lernen sichtbar verändert, zeigen die Jonglier-Studien von 2004 und 2008 an Erwachsenen (in der Folgestudie im Mittel 26,5 Jahre alt). Wie verbreitet die ältere Lehrmeinung war und wann sie genau kippte, ist hier nicht an einer Quelle geprüft ❓.",
      q=L("Draganski u. a. 2004", DRAG) + " · " + L("Folgestudie 2008", DRIEM)),
 dict(th="hirn", f="0:09", st="g", top=1, a="Nach dem Menschen wurde der Fadenwurm entschlüsselt – er hat genauso viele aktive Gene wie der Mensch.",
      s="Die Größenordnung stimmt: Für den Fadenwurm C. elegans wurden 1998 rund 19.100 Gene für Eiweiße gemeldet, für den Menschen 2004 rund 19.600 bestätigte. Die Reihenfolge war umgekehrt: Der Wurm war 1998 entschlüsselt, die fertige Sequenz des Menschen erschien 2004.",
      q=L("NHGRI 1998, C. elegans", CEL) + " · " + L("NHGRI 2004, Humangenom", HGP)),
 dict(th="hirn", f="0:09", st="t", a="Um 2000 druckte die FAZ eine ganze Seite mit den Buchstaben des genetischen Codes ab.",
      s="Ein Bibliothekskatalog verzeichnet in der FAZ vom 27.06.2000 den Beitrag „Ich sah vor mir die Anfänge einer Grammatik der Biologie“: einen dokumentierten Datensatz des menschlichen Genoms, entschlüsselt von Craig Venter, Umfang 6 Seiten. wissenschaft.de (2001) nennt die „seitenlange Veröffentlichung der chemischen Buchstaben eines Genabschnitts“, als der US-Präsident die Entschlüsselung bekannt gab. Der Abdruck umfasste also mehrere Seiten, nicht eine.",
      q=L("HRK-Bibliothekskatalog: FAZ vom 27.06.2000", FAZK) + " · " + L("wissenschaft.de, 2001", WISSD)),
 dict(th="hirn", f="0:06", st="o", a="Der Glaube an genetisch festgelegte Begabung diente als Begründung für das dreigliedrige Schulsystem [seine Sicht].",
      s="❓ Eine Quelle zur Begründung der Schulstruktur wurde nicht geprüft. Hier steht nur die Aussage des Gesprächs.",
      q="–"),
 dict(th="hirn", f="0:12", st="o", a="Im Amazonas-Regenwald könnten Menschen 120 Grüntöne unterscheiden und benennen.",
      s="❓ Eine Studie zu dieser Zahl wurde nicht gefunden.",
      q="–"),
 dict(th="unruhe", f="0:14", st="t", top=1, a="Seit Corona gibt es eine Verunsicherung in breiten Schichten, wie es sie noch nie gab.",
      s="Telefonbefragungen des RKI zeigen eine Verschlechterung der seelischen Gesundheit von 2020 bis 2023. 2024 hatten rund 22 % der Erwachsenen depressive und rund 14 % Angst-Symptome; junge Frauen waren mit 47 % am stärksten betroffen. Der Sprung 2024 geht laut Fachstelle großenteils auf eine geänderte Befragungsmethode zurück. „Noch nie“ lässt sich mit diesen Daten nicht prüfen, weil sie keine langen Zeiträume abdecken.",
      q=L("BIÖG-Infodienst nach RKI-Panel 2024", RKI)),
 dict(th="unruhe", f="0:23", st="t", top=1, a="Neu ist, dass man sich im Netz von Hunderten oder Tausenden Gleichgesinnten bestätigen lassen kann – das treibt die Polarisierung.",
      s="Ein großes Experiment auf Facebook (23.377 Nutzer in den USA, Herbst 2020) bestätigt den ersten Teil: Im Mittel stammte rund die Hälfte der Inhalte (50,4 %) aus gleichgesinnten Quellen, nur 14,7 % aus der Gegenseite. Den zweiten Teil stützt es nicht: Wer drei Monate lang ein Drittel weniger Gleichgesinntes sah, war danach nicht messbar weniger polarisiert. Für Deutschland wurde keine vergleichbare Messung geprüft.",
      q=L("Nature 2023, „Like-minded sources on Facebook…“", FB)),
 dict(th="unruhe", f="0:19", st="t", a="Eine gefundene Lösung schüttet Endorphine und Katecholamine aus; sie wirken wie Wachstumshormone und festigen die Nervenbahn.",
      s="Dopamin gehört zu den Katecholaminen: Laut Übersichtsarbeit (Schultz 2016) melden Dopamin-Nervenzellen im Mittelhirn eine Belohnung, die besser ausfällt als erwartet; das ist grundlegend für Lernen und wirkt auf die Plastizität der Nervenzellen. Endorphine gehören zum körpereigenen Opioid-System, das an der Verarbeitung von Belohnung beteiligt ist (Charbogne u. a. 2014). Als Wachstumsfaktor für synaptische Plastizität beschreibt die Forschung vor allem BDNF, einen eigenen Stoff (Ghitza u. a. 2010); dass Endorphine und Katecholamine selbst „wie Wachstumshormone“ wirken, belegen die geprüften Arbeiten nicht ❓.",
      q=L("Schultz, Dialogues in Clinical Neuroscience 2016", SCHULTZ) + " · " + L("Charbogne u. a., Neuropharmacology 2014", CHARB) + " · " + L("Ghitza u. a., Neurosci Biobehav Rev 2010", GHITZA)),
 dict(th="lernen", f="0:29", st="t", top=1, a="Belohnung und Bestrafung ändern nur das Verhalten, solange sie wirken – nicht die innere Einstellung.",
      s="Eine Auswertung von 128 Experimenten (1999) fand: Greifbare Belohnungen senkten die Lust, eine Aufgabe danach freiwillig weiterzumachen, deutlich. Lob und positive Rückmeldung steigerten sie dagegen. Das stützt die Aussage für materielle Belohnung, nicht für jede Form von Anerkennung; Strafe war nicht Gegenstand dieser Auswertung.",
      q=L("Deci, Koestner, Ryan 1999", DECI)),
 dict(th="lernen", f="0:44", st="t", a="Jeder Mensch bringt zwei Grundbedürfnisse mit: Verbundenheit und Autonomie (eigene Gestaltung).",
      s="Die Selbstbestimmungstheorie der Psychologen Ryan und Deci nennt drei angeborene psychologische Bedürfnisse: Verbundenheit, Autonomie und Kompetenz. Hüthers zwei sind darin enthalten; Kompetenz nennt er nicht eigens. Dass die Bedürfnisse schon im Mutterleib angelegt sind, ist dort nicht Thema ❓.",
      q=L("Ryan & Deci 2000, American Psychologist", SDT)),
 dict(th="lernen", f="2:20", st="t", a="Hüther war mit Margret Rasfeld im Zukunftsdialog bei Angela Merkel; dort habe man gelernt, dass sich Schule über die Politik nicht ändern lässt.",
      s="Den Zukunftsdialog gab es: Die Kanzlerin startete ihn im Frühjahr 2011, 134 Fachleute erarbeiteten bis August 2012 Vorschläge, eine Gruppe zum Thema „Wie wollen wir lernen?“. Rasfeld leitete bis 2016 die Evangelische Schule Berlin Zentrum. Ob Hüther und Rasfeld zu den Fachleuten gehörten, steht im gelesenen Teil des Berichts nicht ❓.",
      q=L("Bundesregierung, Bericht 2012", ZUK) + " · " + L("bpb, Schulfach Verantwortung", RASF)),
 dict(th="bez", f="1:13", st="g", top=1, a="[Gastgeber] Seine Schwiegermutter musste noch ihren Mann fragen, ob sie arbeiten gehen darf.",
      s="Das passt zur damaligen Rechtslage in der Bundesrepublik: Nach dem Gesetz von 1958 durfte eine Ehefrau nur erwerbstätig sein, wenn sie ihre Pflichten in Ehe und Familie nicht vernachlässigte. Erst die Reform des Ehe- und Familienrechts (beschlossen 1976, in Kraft 1. Juli 1977) strich das; danach brauchten Frauen keine Einwilligung des Mannes mehr.",
      q=L("bpb, Reform des Ehe- und Familienrechts", BPB77)),
 dict(th="bez", f="2:24", st="g", a="[Gastgeber] Väter sind heute viel stärker beteiligt, nehmen Elternzeit und verzichten auf Karrieresprünge.",
      s="Die amtliche Statistik zeigt das für das Elterngeld: Für Kinder des Jahrgangs 2008 bezogen 21,2 % der Väter Elterngeld, für 2015 36,9 %, für 2023 46,4 %. Wie lange und mit welchen Folgen für die Karriere, steht in diesem Wert nicht.",
      q=L("Statistikportal, Elterngeldstatistik", VAETER)),
 dict(th="bez", f="1:03", st="g", a="Wenn Bodybuilder Testosteron nehmen, schrumpfen die Hoden.",
      s="Belegt: Missbrauch von Anabolika kann einen Hormonmangel auslösen; eine Übersichtsarbeit von 2023 beschreibt verkleinerte Hoden und gestörte Samenbildung, die sich nach dem Absetzen oft nur langsam und nicht vollständig erholen. Die Datenlage beruht laut den Autoren auf kleinen Studien. Hüthers Satz über die „männliche Potenz“ von Muskelpaketen schränkt er selbst ein („weiß ich nicht“).",
      q=L("Solanki u. a. 2023, Endocrine Connections", AAS)),
 dict(th="arbeit", f="1:35", st="g", top=1, a="Soziologen messen: Die Loyalität der Mitarbeiter zu ihrer Firma hat dramatisch abgenommen.",
      s="Der Gallup Engagement Index zeigt das: 2018 wollten 78 % der Beschäftigten „voll und ganz“ in einem Jahr noch beim selben Arbeitgeber sein, 2024 nur noch 50 %. Eine hohe emotionale Bindung hatten 2024 nur 9 %. Gallup ist ein Beratungsunternehmen, keine amtliche Stelle; befragt wurden 2024 rund 1.700 Beschäftigte am Telefon.",
      q=L("Gallup, Engagement Index Deutschland 2024", GALLUP)),
 dict(th="arbeit", f="1:35", st="t", a="Darum gibt es auch so viele Krankschreibungen.",
      s="Die Fehltage sind gestiegen: 2025 laut Arbeitszeitrechnung des IAB 14,6 Tage je Beschäftigtem, 2007 waren es 8,1, 1991 12,7. Destatis schreibt aber, der Anstieg seit 2021 gehe vermutlich teils auf die elektronische Krankmeldung (seit 2022) zurück, die kurze Fälle vollständiger erfasst. Ein Zusammenhang mit fehlender Teamarbeit ist nicht untersucht ❓.",
      q=L("Destatis, Krankenstand", KRANK)),
 dict(th="gem", f="1:02", st="t", a="Die Kirche versprach im Mittelalter das Himmelreich; dafür nahm man sogar in Kauf, dass Hexen verbrannt wurden.",
      s="Die großen Hexenverfolgungen fallen in die frühe Neuzeit, nicht ins Mittelalter: Höhepunkt 1580 bis 1650, in Europa vorsichtig geschätzt rund 60.000 Hinrichtungen. Die meisten Prozesse führten weltliche Gerichte; Geistliche beider Konfessionen trieben sie als Prediger und Schriftsteller mit an.",
      q=L("Rita Voltmer, Deutsches Historisches Museum", HEXE)),
 dict(th="gem", f="1:15", st="t", a="Seit rund 10.000 Jahren leben Menschen in hierarchischen Ordnungssystemen, die sich jetzt auflösen [seine Sicht].",
      s="Laut Spektrum der Wissenschaft (2013) begannen Menschen vor gut 10.000 Jahren in Südwestasien, sich dauerhaft an einem Ort niederzulassen. Dass damit hierarchische Ordnungen entstanden, die sich jetzt auflösen, ist seine Deutung [seine Sicht].",
      q=L("Spektrum der Wissenschaft, 2013", SPEKA)),
 dict(th="gem", f="1:28", st="o", a="Die meisten rechnen damit, dass es demnächst wieder „knallt“.",
      s="❓ Eine Umfrage dazu wurde nicht geprüft.",
      q="–"),
 dict(th="selbst", f="2:15", st="o", a="Wegen seiner Kritik an der ADHS-Behandlung habe die Pharmaindustrie eine Webseite gegen ihn gemacht und Detektive und Anwälte beauftragt [seine Darstellung].",
      s="❓ Nicht geprüft; es wurde keine Quelle dazu gefunden. Hier steht nur seine Darstellung.",
      q="–"),
 dict(th="selbst", f="2:17", st="o", a="Im Netz kursieren viele KI-gefälschte Videos von ihm; juristisch könne man nichts dagegen tun.",
      s="❓ Die Suche fand keinen Bericht über gefälschte Hüther-Videos. Die Rechtslage wurde nicht geprüft.",
      q="–"),
 dict(th="selbst", f="2:48", st="g", a="Der Neuntöter ist ein fröhlicher Vogel: Er spießt Würmer und Raupen auf die Dornen der Schlehenbüsche.",
      s="Das Aufspießen stimmt: Laut NABU spießen Neuntöter übrig gebliebene Beute auf Dornen, um sie aufzubewahren. Sie fressen vor allem Insekten und Raupen, auch kleine Säugetiere und Eidechsen. Die Art gilt in Deutschland nicht als gefährdet. Ob ein Vogel „fröhlich“ ist, kann keine Quelle prüfen.",
      q=L("NABU, Vogelporträt Neuntöter", NABU)),
 dict(th="selbst", f="2:32", st="o", a="Karl Valentin: „Wir brauchen unsere Kinder nicht erziehen, sie machen uns eh alles nach.“",
      s="❓ Das Zitat wird Karl Valentin oft zugeschrieben; ein Beleg in seinen Werken wurde nicht geprüft. Ebenso das Einstein zugeschriebene Wort zum Vorbild.",
      q="–"),
]
_RF = ["hirn", "unruhe", "lernen", "bez", "arbeit", "gem", "selbst"]
P.sort(key=lambda p: (_RF.index(p["th"]), [int(x) for x in p["f"].split(":")]))
zaehl = lambda th: {k: sum(1 for p in P if p["th"] == th and p["st"] == k) for k in "gtuo"}
STN = {k: sum(1 for p in P if p["st"] == k) for k in "gtuo"}

# ---------- Diagramme ----------
jongl = {"typ": "groessen", "titel": "🤹 Jonglieren lernen: Wie schnell ändert sich das Gehirn?", "einheit": "Monate",
    "zeilen": [
     {"n": "Hüther: ein halbes Jahr, fünf Bälle", "w": 6, "wt": "6 Monate", "art": "a"},
     {"n": "Studie 2004: drei Bälle, Messung nach drei Monaten", "w": 3, "wt": "3 Monate", "art": "b", "u": "Zunahme der grauen Substanz, nach Ende der Übung wieder geringer"},
     {"n": "Folgestudie 2008: Messung nach sieben Tagen", "w": 0.23, "wt": "7 Tage", "art": "b", "u": "Zunahme schon nach einer Woche messbar"}],
    "quelle": L("Draganski u. a. 2004, Nature", DRAG) + " · " + L("Folgestudie 2008, PMC", DRIEM),
    "hinweis": "Bezug zum Gespräch [0:07]. Die Studien zeigen eine Zunahme grauer Substanz in Bereichen für das Sehen von Bewegung; „neue Verschaltung“ ist Hüthers Wort dafür."}
gene = {"typ": "groessen", "titel": "🧬 Gene für Eiweiße: Fadenwurm und Mensch", "einheit": "Gene",
    "zeilen": [
     {"n": "Fadenwurm C. elegans (1998)", "w": 19099, "wt": "19.099", "art": "b", "u": "dazu rund 800 Gene mit anderen Aufgaben"},
     {"n": "Mensch, bestätigt (2004)", "w": 19599, "wt": "19.599", "art": "b", "u": "dazu 2.188 weitere vermutete"}],
    "quelle": L("NHGRI 1998", CEL) + " · " + L("NHGRI 2004", HGP),
    "hinweis": "Bezug zum Gespräch [0:09]: „genauso viele aktive Gene wie der Mensch“. Die Zahl der Gene sagt wenig über die Komplexität eines Lebewesens."}
lohn = {"typ": "balken", "titel": "🎁 Belohnung und Lust an der Aufgabe", "einheit": "d", "dez": 2,
    "zeilen": [["Belohnung fürs Mitmachen", -0.40], ["Belohnung fürs Fertigwerden", -0.36], ["Belohnung für Leistung", -0.28], ["Lob, positive Rückmeldung", 0.33]],
    "quelle": L("Deci, Koestner, Ryan 1999 (128 Experimente)", DECI),
    "hinweis": "Bezug zum Gespräch [0:29]. d = Effektstärke für freiwilliges Weitermachen: unter null weniger, über null mehr Lust als ohne Belohnung."}
psyche = {"typ": "balken", "titel": "🌪️ Seelische Belastung der Erwachsenen 2024", "einheit": "%", "dez": 0,
    "zeilen": [["depressive Symptome", 22], ["Angst-Symptome", 14], ["mittel bis schwer", 8], ["junge Frauen: depressiv oder ängstlich", 47]],
    "quelle": L("BIÖG-Infodienst nach RKI-Panel „Gesundheit in Deutschland“ 2024", RKI),
    "hinweis": "Bezug zum Gespräch [0:14]: Verunsicherung seit Corona. Von 2020 bis 2023 zeigten Befragungen eine Verschlechterung; der höhere Wert 2024 geht großenteils auf eine neue Befragungsmethode zurück."}
netz = {"typ": "balken", "titel": "📱 Was Facebook-Nutzer sahen (USA, 2020)", "einheit": "%", "dez": 1,
    "zeilen": [["aus gleichgesinnten Quellen", 50.4], ["aus Quellen der Gegenseite", 14.7]],
    "quelle": L("Nature 2023, Experiment mit 23.377 Nutzern", FB),
    "hinweis": "Bezug zum Gespräch [0:23]. Mittlerer Nutzer; den Rest bildeten neutrale Quellen. Weniger Gleichgesinntes verringerte die Polarisierung im Versuch nicht messbar."}
vaeter = {"typ": "balken", "titel": "👶 Väter mit Elterngeld (Anteil je Geburtsjahrgang)", "einheit": "%", "dez": 1,
    "zeilen": [["Kinder geboren 2008", 21.2], ["2015", 36.9], ["2022", 46.3], ["2023", 46.4]],
    "quelle": L("Statistikportal der Statistischen Ämter, Elterngeldstatistik", VAETER) + ", abgerufen 03.12.2026",
    "hinweis": "Bezug zum Gespräch [2:24]: mehr Väter in Elternzeit. Die Seite nennt nur diese vier Jahrgänge."}
krank = {"typ": "balken", "titel": "🤒 Krankheitstage je Beschäftigtem", "einheit": "Tage", "dez": 1,
    "zeilen": [["1991", 12.7], ["2007 (Tiefstand)", 8.1], ["2025", 14.6]],
    "quelle": L("Destatis, Indikator Krankenstand (IAB-Arbeitszeitrechnung), Stand 23.07.2026", KRANK),
    "hinweis": "Bezug zum Gespräch [1:35]. Der Anstieg seit 2021 geht laut Destatis vermutlich teils auf die elektronische Krankmeldung seit 2022 zurück."}
bleiben = {"typ": "kurs", "id": "huether-" + K + "-bleiben", "titel": "📈 Bleibeabsicht: in einem Jahr noch beim selben Arbeitgeber",
    "reihen": [{"name": "Beschäftigte, die „voll und ganz“ zustimmen", "kurz": "Bleiben", "einheit": "%", "dez": 0, "hoeherGut": None,
                "punkte": [[2018, 78], [2019, 73], [2020, 61], [2021, 60], [2022, 55], [2023, 53], [2024, 50]]}],
    "hoeherGut": None, "vergleich": False,
    "quelle": L("Gallup, Engagement Index Deutschland, Report 2024", GALLUP) + " – Befragung 18.11.–20.12.2024, abgerufen 03.12.2026",
    "hinweis": "Bezug zum Gespräch [1:35]: Die Loyalität der Mitarbeiter habe „dramatisch abgenommen“. Gallup ist ein Beratungsunternehmen; die Reihe stammt aus seiner jährlichen Telefonbefragung."}

# ---------- Abschnitte ----------
def A(titel, von, bis, th, liste, dazu=None):
    liste = [re.sub(r"\s*\[\d:\d\d(?:–\d:\d\d)?\](?=[.!?]?$)", "", liste[0])] + liste[1:]
    b = {"typ": "abschnitt", "titel": "%s [%s–%s]" % (titel, von, bis), "th": th, "liste": liste}
    if dazu: b["dazu"] = dazu
    return b

AB = [
 A("🎬 Vorschau und Begrüßung", "0:00", "0:01", "r", [
    "Das Video beginnt mit Ausschnitten aus dem späteren Gespräch: Liebe als bedingungsloses Interesse an der Entfaltung des anderen, Hierarchie als „hirntechnisch der Unsinn“. Matze Hielscher beschreibt das Gefühl vieler: erschöpft, aber unruhig, schlecht schlafend.",
    "📌 Er stellt Gerald Hüther als Hirnforscher und Autor vor [0:01].",
    "📚 [Ergänzung] Der Kanal ist der Interview-Podcast „Hotel Matze“ von Matze Hielscher (" + L("Podnews", PODN) + ")."]),
 A("🔎 „Ich bin jemand, der sucht“", "0:01", "0:05", "hirn", [
    "Matze fragt, was Hüther einem Fremden an der Hotelbar über sich sagen würde. Hüther: Er sei ein Suchender, der verstehen will, wie Leben und Zusammenleben gehen – und ein Erklärer, der Gefundenes weitergibt. Ankommen wolle er nicht; dann wäre er kein Suchender mehr.",
    "💬 „Mensch sein ist eine schwierige Geschichte und Mensch werden erst recht.“ (Hüther) [0:02]",
    "📌 Einer, der sich für andere aufopfert oder will, dass alle nach seiner Pfeife tanzen, sei er nicht [0:03].",
    "📌 Was er verstanden habe: Wir alle seien Suchende, die unterwegs „tausendmal in die Irre“ laufen [0:04]."]),
 A("🧠 Das Dogma vom fertigen Gehirn", "0:05", "0:09", "hirn", [
    "Hüther blickt auf rund zwei bis drei Jahrzehnte experimenteller Hirnforschung zurück. Als er anfing, habe gegolten: Ein ausgereiftes Gehirn ändert sich nicht mehr, die Gene legen fest, was daraus wird. Daraus sei auch das dreigliedrige Schulsystem begründet worden [seine Sicht].",
    "📌 In den 1990ern sei das gekippt: Ein Mann lernte, mit fünf Bällen zu jonglieren, und hatte ein halbes Jahr später eine neue Verschaltung im Gehirn [0:07]. 🔗 Die Studien sagen: drei Bälle, drei Monate – " + ABG + ".",
    "📌 Bei der Deutschen Forschungsgemeinschaft sei ein Antrag ohne molekulargenetisches Kapitel nicht durchgekommen [seine Erfahrung] [0:08]. ❓ nicht geprüft",
    "📌 Folgerung: Wenn sich das Gehirn ständig umbaut, kann niemand von Geburt an wissen, wie Leben geht – wir müssen es unterwegs herausfinden [0:08]."],
    dazu=[jongl]),
 A("🧬 Genom, Fadenwurm, 120 Grüntöne", "0:09", "0:12", "hirn", [
    "Um 2000 habe man geglaubt, mit dem entschlüsselten Genom wisse man, was der Mensch ist; die FAZ druckte die Buchstaben des Codes ab. Dann zeigte sich: Der Fadenwurm hat ungefähr so viele Gene wie der Mensch – die Erklärung reichte nicht mehr.",
    "📌 Wer als Erster zeigte, dass das Gehirn formbar ist, sei von Kollegen „rausgeboxt“ worden; die Folgen seien revolutionär [0:10].",
    "📌 Seit etwa 1995 schreibe er populärwissenschaftlich darüber [0:11].",
    "📌 „Erfahrungsabhängige Neuroplastizität“: Im Amazonas könnte man 120 Grüntöne unterscheiden; jeder Mensch hat ein anderes Gehirn, weil niemand dieselben Erfahrungen macht [0:12].",
    "🔗 Genzahlen: " + ABG + "."],
    dazu=[gene]),
 A("📣 Ankündigung: zehn Jahre Hotel Matze", "0:12", "0:14", "r", [
    "Einspieler des Gastgebers: Im Herbst 2026 wird der Podcast zehn Jahre alt; dazu gibt es Live-Abende in acht Städten (Zürich, Bonn, Dresden, München, Köln, Wien, Hamburg, Berlin) mit Überraschungsgästen."]),
 A("🌪️ Verunsicherung seit Corona", "0:14", "0:18", "unruhe", [
    "Matze berichtet von Zuschriften: Viele seien unruhig, überfordert, schliefen schlecht – er selbst auch. Hüther: Seit Corona sehe man eine Verunsicherung in breiten Schichten, wie es sie noch nie gegeben habe. Überall bröckle es, aber es gebe kein Muster, nach dem man handeln könne (Gaza und Israel, USA, Russland, Ukraine).",
    "📌 Besseres Wort sei Hilflosigkeit; daraus entstehe die Verunsicherung [0:15].",
    "📌 Im Gehirn: Erwartung und Nachrichten passen nicht zusammen – die Nervenzellen feuern durcheinander („Inkohärenz“), das kostet viel Energie und erreicht die Körperregulation: Schweiß, Herzrasen, weiche Knie [0:16–0:17].",
    "🔗 Was Daten zur seelischen Belastung sagen: " + ABG + ". Das Kohärenz-Modell kommt auch im " + UNG + " vor."],
    dazu=[psyche]),
 A("⚡ Lösungen: Kontrolle, Gewalt, Rückzug", "0:18", "0:21", "unruhe", [
    "Menschen finden fast immer eine Lösung, um wieder Ordnung im Kopf zu schaffen – auch eine brutale: dem anderen „eine auf die Nuss hauen“. Jede Lösung, die Inkohärenz in Kohärenz verwandelt, aktiviere das früher so genannte Belohnungszentrum.",
    "📌 Dort würden Endorphine und Katecholamine frei, die wie Wachstumshormone wirkten und die genutzte Nervenbahn festigten [seine Erklärung] [0:19]. ❓ nicht geprüft",
    "📌 Typische Lösungen: Ordnung schaffen, sich klein machen, sich anpassen, sich bedeutsam aufspielen, sich als Opfer sehen [0:20].",
    "📌 Früher hätten Präsident, Kanzler oder ein klarer Feind die Richtung vorgegeben; das sei „alles aufgeflogen“ – daraus folge Unzufriedenheit und Polarisierung [0:21]."]),
 A("📱 Was neu ist: Bestätigung aus dem Netz", "0:21", "0:24", "unruhe", [
    "Matze fragt, was an der Lage neu ist. Hüther: Andere zu zwingen oder das eigene Los zu erdulden sei uralt. Neu sei, dass man sich über digitale Medien von 20, 100 oder Tausenden bestärken lassen kann.",
    "💬 „Es gab noch nie so viele Möglichkeiten, die eigene Meinung durch eine große Gruppe zu bestätigen.“ (Hüther) [0:24]",
    "📌 Beispiel Klima: Beide Seiten holten sich Rezepte, wie man den anderen überzeugt [0:24].",
    "🔗 Ein großes Facebook-Experiment bestätigt die Blasen, aber nicht die Folge für die Polarisierung: " + ABG + "."],
    dazu=[netz]),
 A("🌍 Nicht Menschen bekämpfen sich, sondern Vorstellungen", "0:24", "0:28", "unruhe", [
    "Im Dorf seiner Kindheit habe man Sonderlinge belächelt; heute finde jeder im Netz Zustimmung, etwa für eine flache Erde. Je mehr Anhänger, desto sicherer fühle man sich – mit Richtigkeit habe das nichts zu tun.",
    "📌 Matze erzählt von einem Sänger, der Absurdes über Chips behauptete, und vielen zustimmenden Kommentaren [0:26]. (Name hier weggelassen.)",
    "📌 Hüther: Am Ende bekämpften sich Vorstellungen, nicht Menschen [0:26].",
    "📌 Das Schlimmste, was noch nicht in den Köpfen angekommen sei: Man kann keinen anderen Menschen ändern [0:27]."]),
 A("🎯 Verhalten und Einstellung", "0:28", "0:32", "lernen", [
    "Was man vom anderen sieht, ist Verhalten. Ändern wolle man es ständig – in Partnerschaften, bei Kindern, im Büro. Das funktioniere nicht, weil die Einstellung darüber liege. Die alte Pädagogik der Konditionierung mit Belohnung und Strafe werde noch an pädagogischen Hochschulen gelehrt [seine Sicht].",
    "📌 Mit 500 Leuten im Rücken erzwinge man nur eine vorübergehende Verhaltensänderung, die so lange hält wie Lohn oder Strafe [0:29].",
    "📌 Die Einstellung sei eine Metaebene – ein Netzwerk über dem Netzwerk der Verhaltensweisen [0:30].",
    "📌 Bild: Ein Kleinkind lernt mühsam, die Tasse zum Mund zu führen; ist das übergeordnete Muster gebildet, geht es energiesparend. So lenkten Menschen- und Weltbilder das Zusammenleben [0:31–0:32].",
    "🔗 Was Experimente zu Belohnung zeigen: " + ABG + "."],
    dazu=[lohn]),
 A("🎤 Erfahrung, Einstellung, Verhalten: das Vorsingen", "0:32", "0:36", "lernen", [
    "Hüther zeichnet einen Dreiklang: Unten die Erfahrung, daraus die Einstellung, daraus das Verhalten. Seine Lieblingserfahrung: Vorsingen im Musikunterricht der zehnten Klasse. Matze kennt das auch.",
    "📌 Jede Erfahrung sei kognitiv und emotional gekoppelt: Man weiß noch den Namen des Lehrers – und spürt den Schweißausbruch [0:33].",
    "📌 Daraus werde die Einstellung „Ich kann nicht singen“, und man singt nicht mehr [0:34].",
    "📌 100 € fürs Singen oder Prügel fürs Schweigen wirkten nur auf der Verhaltensebene [0:34–0:35]."]),
 A("🎶 Einladen statt abrichten: der Gospelchor", "0:36", "0:41", "lernen", [
    "Matze singt zu Hause vor Frau und Sohn, aber nicht öffentlich. Hüther: Abrichten und Dressieren mache den anderen zum Objekt – bei Zensuren, beim Tischabräumen, bei der Arbeit. Ändern könne die Einstellung nur der, der sie selbst gebaut hat, und nur, wenn er will.",
    "📌 Als weiteres Beispiel für „Objektmachung“ nennt er das Volk, „das sich nicht impfen lassen will“ [seine Sicht] [0:38].",
    "📌 Was funktioniert: einladen, ermutigen, inspirieren – etwa in einen Gospelchor, „du musst gar nicht mitsingen“ [0:38–0:39].",
    "📌 Eltern, die gern lernen, steckten ihre Kinder an [0:39].",
    "📌 Hüther hat nach eigenen Worten vieles „umgeschrieben“ und singt heute gern mit [0:40–0:41]."]),
 A("📋 Partner nach Katalog – zwei Grundbedürfnisse", "0:41", "0:46", "bez", [
    "Matze bringt Beispiele: Er möchte es zu Hause geselliger, seine Frau ruhiger; auf Dating-Profilen stehen Listen von „Red Flags“ wie eine Bestellung. Hüther: Wer so beurteilt wird, ist Objekt von Erwartungen, Ratschlägen und Bewertungen.",
    "📌 Zwei Grundbedürfnisse brächten alle mit auf die Welt: Verbundenheit (dazugehören, angenommen sein) und Autonomie, eigene Gestaltung – am Ende Freiheit [0:43–0:44]. 🔗 Die Psychologie nennt drei: " + ABG + ".",
    "📌 Zum Objekt gemacht, verletze man beide; die Lösung des Kindes: „Blöde Mama“ – dann sei es „in unserer Kultur angekommen“ [0:45].",
    "🔗 Die Grundbedürfnisse sind auch Thema im " + UNG + "."]),
 A("🥕 Das Gemüsebeet: sich selbst ändern", "0:46", "0:52", "bez", [
    "Hüthers eigenes Beispiel: Als Kind lernte er, dass die Mutter ihn besonders mag, wenn er aufräumt – so wurde er ordentlich, vielleicht auch deshalb Naturwissenschaftler. Er zieht für seine Frau schnurgerade Saatreihen; sie sät breitwürfig.",
    "📌 Geändert habe er nicht sie, sondern sich: Etwas anderes an ihr sei ihm wichtiger [0:50].",
    "📌 Mit Fragebögen hätten sie sich nie gefunden; wo alles gleich ist, fehle die Spannung [0:49].",
    "📌 Matze: Solcher Streit passiere in „90 %“ der Fälle zu Hause – Hüther: „100 %“ [0:50].",
    "📌 Bei Kollegen oder in neuen Beziehungen könne man gemeinsam Lösungen suchen; alte Paare hätten sich „eingeschossen“ [0:51–0:52]."]),
 A("💤 Liebe, Schnarchen und ansteckende Lösungen", "0:52", "0:58", "bez", [
    "Was einem alten Ehepaar helfen könnte: sich fragen, ob man sich mag und was man miteinander will. Hüther zitiert seine Liebesdefinition; Wunschlisten nennt er „narzisstische Selbstbefriedigung“.",
    "💬 „Liebe ist das bedingungslose Interesse an der Entfaltung des Geliebten.“ (Hüther) [0:53]",
    "📌 Beispiel Schnarchen: Die Frau hört beim Kaffeekränzchen, dass andere ein eigenes Schlafzimmer haben, und übernimmt diese Lösung [0:56–0:57].",
    "📌 Matze: Kollegen reden über die Arbeit schlecht, Frauen über Männer – ausdrücklich „nicht wissenschaftlich belegt“, nur Erfahrung [0:55].",
    "📌 Kernsatz: Das Gehirn speichert nicht das Problem, sondern die Lösung [0:58]."]),
 A("🩹 Trauma, Verdrängen, Integrieren", "0:58", "1:01", "hirn", [
    "Auch Albträume nach einem Trauma seien Suche nach einer Lösung. Verdrängen sei eine Lösung – wie bei vielen, die den Zweiten Weltkrieg überlebten und in den 1950ern Wiederaufbau machten. Kurzfristig helfe sie, langfristig schade sie.",
    "📌 Verdrängtes komme anderswo wieder heraus, etwa als Depression [seine Sicht] [0:59].",
    "📌 Eine gute Traumatherapie helfe, das Erlebte als Teil des eigenen Lebens zu integrieren [1:00].",
    "📚 Bei seelischen Krisen: Telefonseelsorge 0800 111 0 111, kostenlos und rund um die Uhr."]),
 A("🏋️ Langfristige Bilder und Verirrungen", "1:01", "1:06", "hirn", [
    "Matze fragt, ob das Gehirn immer den Weg der meisten Energie geht. Hüther: Man neige zur schnellen Lösung – außer man hat ein langfristiges Bild, das noch stimmiger ist. So halte der Medizinstudent durch, mit dem Oberarzt im weißen Kittel vor Augen.",
    "📌 Ähnlich habe die Kirche „im Mittelalter“ mit dem Himmelreich vertröstet; man habe sogar Hexenverbrennungen in Kauf genommen [1:02–1:03]. 🔗 Zur Zeit der Hexenprozesse: " + ABG + ".",
    "📌 Junge Männer quälten sich im Fitnessstudio für ein Sixpack, manche mit Anabolika; Testosteron lasse die Hoden schrumpfen [1:03–1:04]. Seinen Satz über die Potenz schränkt er selbst ein („weiß ich nicht“).",
    "📌 „Ich bin zu doof für Mathe“ sei eine Verwicklung aus schlechten Erfahrungen; „jeder Mensch kann Mathe“ [seine Sicht] [1:05]."]),
 A("🔁 Toxische Beziehungen und Erwartungsbilder", "1:06", "1:11", "bez", [
    "Matze: Warum geraten Menschen immer wieder an den gleichen Typ, der ihnen nicht guttut? Hüther: Oft wirkten Vorstellungen aus dem Freundeskreis und der Wunsch nach Anerkennung; dazu Bequemlichkeit.",
    "📌 Wer nur nach einfachen Äußerlichkeiten auswählt, müsse scheitern – das sei kein ausreichend vielschichtiges Kriterium für ein Leben lang [1:09].",
    "📌 Wer das Erwartungsbild loslässt, wird frei und sieht plötzlich viele Menschen, die er vorher übersah [1:09–1:10].",
    "📌 Eine Objektbeziehung ende meist so: Der andere ist unterwürfig und langweilig – oder er geht [1:10].",
    "📌 Früher hätten Paare wegen Kindern und finanzieller Abhängigkeit zusammenbleiben müssen [1:11]."]),
 A("🌱 Bewusstwerdung: Teil des Lebendigen", "1:11", "1:15", "gem", [
    "Trotz Verunsicherung sei viel passiert. Menschheitsgeschichte sei ein Bewusstwerdungsprozess – „Erkenne dich selbst“. Eigentlich müssten wir fühlen, dass wir mit Grashüpfer und Marienkäfer Teil eines lebendigen Ganzen sind, statt andere Lebewesen als Objekte zu nutzen.",
    "📌 Matze: Vor zehn Jahren hätte man über vieles noch nicht reden können; seine Schwiegermutter musste noch ihren Mann fragen, ob sie arbeiten darf [1:13]. 🔗 Rechtslage bis 1977: " + ABG + ".",
    "📌 Krisen seien der Preis des schnellen Lernens; wir lebten in der spannendsten Zeit [1:14].",
    "💬 Volle Kohärenz gebe es nur in dem Moment, „wo du gerade gestorben bist“. (Hüther) [1:14]"]),
 A("🏛️ 10.000 Jahre Hierarchie – und ihr Ende", "1:15", "1:19", "gem", [
    "Wir befreiten uns aus einem rund 10.000 Jahre alten hierarchischen Ordnungssystem [seine Sicht]. Hierarchie stifte Ordnung und habe Großes ermöglicht – Pyramiden, Mondflug. Weil die Unteren durch Erfindungen aufsteigen wollten, sei die Welt so schnell, global und digital geworden, dass Hierarchie zu steif ist.",
    "💬 „Die vornehmste Aufgabe einer Führungskraft besteht darin, sich selbst unnötig zu machen.“ (Hüther) [1:17]",
    "📌 Mehr Geld bringe Mitarbeiter nicht in die Selbstverantwortung; das sei eine Einstellung [1:18].",
    "📌 Die Erneuerung von unten laufe schon – in Gemeinden, die sich selbst helfen; die Massenmedien erzählten davon wenig [seine Sicht] [1:19]."]),
 A("🗳️ Gegenfrage: Warum dann starke Männer?", "1:19", "1:23", "gem", [
    "Matze widerspricht: Er sehe zugleich Abneigung gegen Eliten und die Wahl von Männern mit alter Struktur – Trump, andere ❓ [unklar, im Transkript „Key“ und „in März“] – und von Parteien wie der AfD als Ordnungsversprechen.",
    "📌 Hüther: Verunsicherte Menschen wählen den, der Ordnung verspricht, „egal wie“ [1:21].",
    "📌 Hierarchie lasse sich nicht zurückholen, dafür müsste die Welt so einfach sein wie vor 300 Jahren; man laufe im Kreis von einem Versprechen zum nächsten [seine Sicht] [1:21–1:22].",
    "📌 Ausweg: sich um das kümmern, wo man Einfluss hat – Kommune, Familie, Nachbarschaft. Dafür gründete er die Akademie für Potentialentfaltung [1:22]."]),
 A("🎉 Gemeinschaft, Phönix aus der Asche, Feindbilder", "1:23", "1:30", "gem", [
    "Die wenigsten hätten echte Gemeinschaft erlebt – manchmal im Sportverein, bei der Feuerwehr, den Pfadfindern. Matze erinnert an das Public Viewing bei der WM, das durch Corona wieder „eingeklappt“ sei, und an den 1. Mai in Berlin-Kreuzberg: Hunderttausende tanzten auf der Straße.",
    "📌 Hüther hält wenig von der Idee, es müsse erst alles „volle Kanne gegen die Wand“ gehen: Wer so aufprallt, mache meist das Alte kräftiger weiter [1:25–1:26].",
    "📌 Nur wenige fänden in der Krise Kontakt zu frühem, tieferem Wissen und stiegen aus – etwa vom Unternehmer mit Burn-out zur Hütte im Bayerischen Wald; das sei aber keine Gemeinschaft [1:26–1:27].",
    "📌 Er habe gehofft, der Zweite Weltkrieg habe gereicht; nun rechneten die meisten damit, dass es bald „knallt“ [seine Sicht] [1:27–1:28]. Matze: Früher wurden Juden zum Objekt gemacht, heute Migranten, Linke oder Rechte.",
    "📌 Wettbewerb unter Erwachsenen sei „pervertiert“ zu Gewinnern und Verlierern; Kinder wetteiferten, um sich auszuprobieren [1:28–1:29]."]),
 A("🏥 Einwand: Anja in der Notaufnahme", "1:30", "1:35", "arbeit", [
    "Matze nennt das Leitbild seines Podcasts – den Ball hochwerfen und staunen, wie hoch er fliegt – und widerspricht: Hüther (aus der DDR geflohen) und er seien privilegiert. Was ist mit „Anja“, Pflegerin im Schichtdienst, geschieden, zwei Kinder, Angst um den Job?",
    "📌 Hüther: Anja könnte Teil eines Teams sein, das die Arbeit gemeinsam einteilt – so habe er es in den USA mit Ärzten und Pflegenden erlebt [1:32].",
    "📌 Und Teil einer Nachbarschaft, in der Ältere auf Kinder aufpassen [1:33].",
    "📌 Matze schildert eine überlastete Notaufnahme. Hüther: Im Notfall gebe es nur Notlösungen – „da würde ich mich einfach krankschreiben“ [seine Sicht] [1:34–1:35]."]),
 A("🧽 Krankschreibungen, Loyalität und das Klo", "1:35", "1:38", "arbeit", [
    "Daher kämen auch die vielen Krankschreibungen. Unternehmen klagten über sinkende Loyalität – Soziologen hätten gemessen, dass sie „dramatisch abgenommen“ habe. Wer nur kontrolliert und „ausgelutscht“ werde, könne keine Loyalität entwickeln.",
    "📌 Rat an Anja wie an unglückliche Lehrer: sich die Erlaubnis nehmen, nichts mehr zu tun, was einem nicht guttut [1:37].",
    "📌 Beispiel Kloputzen: unter Druck widerwillig – oder aus eigenem Entschluss, mit Freude danach; das Ergebnis sei dasselbe [1:38].",
    "🔗 Fehltage und Bleibeabsicht in Zahlen: " + ABG + "."],
    dazu=[krank]),
 A("🎭 Parteikarrieren", "1:38", "1:42", "gem", [
    "Matze fragt, wie viel systemisch und wie viel persönlich ist – am Beispiel von Robert Habeck und Kevin Kühnert, die einladend gewirkt hätten und später gingen. Hüther: Aufstieg in einer Partei funktioniere wie in KPdSU oder SED – man müsse die Erwartungen der Ortsgruppe erfüllen, um Delegierter zu werden.",
    "📌 Nach zehn Jahren sehe man manchen an, dass sie nur noch Macht, Einfluss und Bedeutung wollten [seine Sicht] [1:40–1:41].",
    "📌 Ausnahmen gebe es, wenn an der Spitze Durcheinander herrscht – wie bei Gorbatschow [1:41]."]),
 A("🧫 Potenzial und Kompetenz: vom Einzeller zum Vielzeller", "1:42", "1:47", "gem", [
    "Matze: Sind Ortsgruppe, Partei oder eine Fangemeinde nicht auch Gemeinschaften? Hüther meint Gemeinschaften, in denen sich das Potenzial jedes Einzelnen und des Ganzen entfaltet. Eine Fußballmannschaft entfalte eine Kompetenz, nicht ihr Potenzial.",
    "📌 Potenzial sei das, was aus einem werden könnte; das meiste habe man als Eizelle vor der Befruchtung gehabt [1:43–1:44].",
    "📌 Spezialisierung verhindere anderes: Ein Hürdenläufer wird nicht Schachspieler [1:45].",
    "📌 Bild aus der Biologie: Im Vielzeller geben Leberzellen ihr Potenzial auf und werden Teil eines größeren Ganzen [1:46]."]),
 A("🐝 Individualisierte Gemeinschaft", "1:47", "1:51", "gem", [
    "Im Team aus Verschiedenen müsse niemand selbst Geige spielen, um die Geige zu genießen; Lungenzellen konkurrierten nicht mit Leberzellen. Der Insektenstaat sei kein Vorbild, weil der Einzelne keine Freiheit hat; Herden und Schwärme ebenso wenig.",
    "💬 „Auf jeden kommt es an, aber vorwärts geht's nur gemeinsam.“ (Hüther) [1:49]",
    "📌 Die Bundesrepublik sei eine „Besitzstandswahrungsgemeinschaft“, noch keine Potenzialentfaltungsgemeinschaft [seine Sicht] [1:50].",
    "🔗 Gemeinschaft ist auch Thema im " + UNG + "."]),
 A("🔓 Entfaltung und die größte Unfreiheit", "1:51", "1:56", "selbst", [
    "Matze: Wir hätten das Modell schon – Handelswege wie Blutgefäße, das Netz wie ein Nervensystem. Hüther: Es klappe nicht, weil unsere Erfahrungen aus der hierarchischen Gesellschaft stammen: Verkäufer und Kunde, Arzt und Patient, Lehrer und Schüler.",
    "📌 Entfaltung sei das Grundmerkmal alles Lebendigen; was sich nicht mehr entfalten will, sei tot [1:53].",
    "📌 Die größte Unfreiheit seien die eigenen Vorstellungen – „selbstverschuldete Unmündigkeit“ [1:54]. 📚 [Ergänzung] Der Ausdruck geht auf Kants Aufsatz „Was ist Aufklärung?“ zurück.",
    "📌 Seine „Feststellung“: Es würde gehen, wenn mehr Menschen sich selbst mögen; dann hielte ein inneres Band – Liebe – die Gemeinschaft zusammen [1:55]."]),
 A("🐝 Einladen setzt Mögen voraus: Herr Müller, der Imker", "1:56", "2:01", "arbeit", [
    "Einladen könne man nur jemanden, den man mag; ein Friseur als bloßer Dienstleister könne es nicht. Die echte Einladung zu diesem Gespräch sei der erste Blick vor der Tür gewesen. An jedem Menschen finde man etwas, das man mögen kann.",
    "📌 Beispiel: Ein Chef entdeckt, dass Herr Müller, der Digitales ablehnt, Imker ist – und lädt diesen Teil von ihm ein [2:00].",
    "📌 Dass das selten gelingt, liege daran, dass die meisten Chefs sich selbst nicht mögen [seine Sicht] [2:01]."]),
 A("🧱 Stresstest: Mit wem reden?", "2:01", "2:06", "selbst", [
    "Matze testet die Idee: Er wolle nicht jeden an seinem Tisch – etwa Adolf Hitler, auch wenn sie das Interesse für Kunst teilten. Hüther nennt das Zuspitzen ins Absurde „gemein“: Man solle bei jemandem anfangen, mit dem es geht.",
    "📌 Er geht von Höcke über Weidel bis Gauland: Irgendwann komme einer, mit dem ein Gespräch möglich ist; dann lerne man, welche Lösungen er gefunden hat [2:03–2:04].",
    "📌 Verstehen statt „Brandmauer“; verstehen wolle er auch, warum Hitler so wurde – die Schule habe ihm nur gesagt, wie furchtbar er war [2:04–2:05].",
    "📌 Bild: Bei Fußpilz schneide man nicht den Fuß ab, sondern stärke das Immunsystem [2:05–2:06]."]),
 A("📚 Selbstliebe als Verstehen-Wollen", "2:06", "2:10", "selbst", [
    "Matze äußert eine „Verständnisirritation“ über die Verknüpfung mit Selbstliebe. Hüther: Selbstliebe heiße für ihn, sich nicht zu verzeihen, wenn er Unverständliches nicht zu verstehen versucht – auch im Gespräch mit Menschen, mit denen sonst keiner redet, ohne ihnen eine Bühne zu geben.",
    "📌 Bücher schreibe er nicht für Geld oder Anhänger, sondern um sich im Schreiben selbst Klarheit zu verschaffen [2:09].",
    "📌 Wer sich beim Nationalsozialismus mit „billigen Erklärungen“ zufriedengebe, falle auf Propaganda herein [2:10]."]),
 A("🎚️ Gestaltungsraum, Missbrauch, ADHS-Streit", "2:10", "2:19", "selbst", [
    "Jeder habe einen Gestaltungsspielraum und solle ihn nutzen; er würde sich selbst nicht mögen, wenn er nur in Witzenhausen ❓ [im Transkript „Witzenhausen“] erzählte, was er weiß. Matze fragt nach Missbrauch: Begriffe wie „Meinungsfreiheit“ würden vereinnahmt, auch Hüthers Gedanken könnten falsch gerahmt werden.",
    "📌 Hüther brauche keine Anerkennung und schenke Gegnern wenig Beachtung, weil sie dadurch mächtiger würden [2:14].",
    "📌 Wegen seiner Haltung zu ADHS habe ihn die Pharmaindustrie bekämpft – mit einer Webseite, Detektiven und Anwälten [seine Darstellung] [2:14–2:15]. ❓ nicht belegt",
    "📌 Beim Schreiben setze er ein „inneres Team“ um den Tisch – Pfarrer, Kinderarzt, Fachkollege – und schreibe weiter, wenn alle nicken [2:16].",
    "📌 In seiner Akademie für Potentialentfaltung kämen manche nur zur Kundenwerbung; im Netz kursierten KI-gefälschte Videos von ihm, juristisch gehe nichts [seine Sicht] [2:17–2:18]. ❓ nicht geprüft"]),
 A("🏫 Schule ändern? Zukunftsdialog und Schulpflicht", "2:19", "2:22", "lernen", [
    "Matze fragt, wo Hüther selbst noch gegen eine Tür läuft. Hüther: Wo kein Durchbruch möglich ist, laufe er nicht mehr dagegen – etwa bei der Schule. Mit Margret Rasfeld sei er im Zukunftsdialog bei Angela Merkel gewesen.",
    "📌 Gelernt habe er: Politiker können Schule nur ändern, wenn die Wähler es wollen [2:20–2:21].",
    "📌 Ein Kultusminister, der die Schulpflicht abschafft, wäre in 14 Tagen „abgeräumt“ – zu viele glaubten, ohne Zwang, Druck und Wettbewerb gehe es nicht [seine Sicht] [2:21].",
    "📌 Die Schule spiegle die Gesellschaft [2:22].",
    "🔗 Den Zukunftsdialog gab es 2011–2012 – " + ABG + "."]),
 A("👶 Von unten anfangen: Kinder, Väter, Trennungen", "2:22", "2:26", "lernen", [
    "Sein neuer Ansatz setzt vor der Schule an: Wenn Kinder mit einer Haltung wie Pippi Langstrumpf in die Grundschule kämen, würden sie die Schule „sprengen“. Dafür habe er eine Initiative „Kinderliebe“ ❓ gegründet; viele Förderprogramme dienten nur der Anpassung an die Schule [seine Sicht].",
    "📌 Matze (Jahrgang 1979): Väter seien heute viel präsenter, nähmen Elternzeit, verzichteten auf Karrieresprünge [2:24]. 🔗 Elterngeld-Daten: " + ABG + ".",
    "📌 Getrennte Eltern suchten heute gemeinsam Wege für das Kind, manche im „Nestmodell“; das sei in den 1960ern und 70ern undenkbar gewesen [2:25]."],
    dazu=[vaeter]),
 A("🗺️ Parcours der Selbstentwicklung", "2:26", "2:31", "selbst", [
    "Hüther beschreibt eine „Akademie für Entwicklungshilfe“ ❓ [Name im Transkript, nicht geprüft] mit einem Parcours im Netz: Von Zimmer zu Zimmer komme man sich selbst näher, bis man versteht, warum man sich verwickelt hat. Es koste „ein bisschen Geld“, es gebe auch Gruppen.",
    "📌 Beispiele: eine Ärztin, die den Beruf wechselt und ihr Wissen mitnimmt; Paare, die sich friedlich trennen – oder neu zueinanderfinden [2:28–2:29].",
    "📌 Das gehe auch schon mit 25 [2:30].",
    "📌 Die besten Entwicklungshelfer seien kleine Kinder bis etwa drei, die noch nicht verwickelt sind [2:31]."]),
 A("🎭 Spalierobst und Realitätstheater", "2:31", "2:35", "unruhe", [
    "Eltern sollten aufhören zu erziehen und ihre Kinder ins Leben begleiten – Erziehung sei wie das Festbinden von Spalierobst für mehr Ertrag. Matze zitiert Karl Valentin, Hüther ein Wort, das Einstein zugeschrieben wird.",
    "💬 „Du brauchst deine Kinder nicht erziehen, sie machen dir sowieso alles nach.“ (Matze, nach Karl Valentin) [2:32]",
    "📌 Tipp gegen Unruhe, der ihm in der Corona-Zeit half: Nachrichten wie eine Theateraufführung ansehen – aus der Beobachterposition rutscht man nicht emotional hinein [2:33].",
    "📌 Matze: „Realitätstheater“ – sich in die zehnte Reihe setzen [2:35]."]),
 A("🏃 Fluchtmodus: Unterdrückung und Verführung", "2:35", "2:39", "selbst", [
    "Matze fragt, was Hüther gewesen sein möchte: ein liebevoller Vater und Mensch. Manches aus der DDR-Zeit – Flucht, nach eigenen Worten auch Gefängnis ❓ – nage noch an ihm; ein Atemlehrer sehe ihn immer noch im „Fluchtmodus“.",
    "📌 Er fliehe vor Vereinnahmung, um seine Freiheit zu bewahren [2:37].",
    "📌 Zwei Formen von Herrschaft: Unterdrückung – dagegen bleibe man Subjekt – und Verführung, die er im Westen kennenlernte: Der Verführte verteidige seine Verführer [2:37–2:38].",
    "🔗 Die DDR-Flucht ist ausführlicher Thema im " + UNG + "."]),
 A("🤖 Verführt im Labor – KI und der Gärtner", "2:39", "2:43", "arbeit", [
    "Am Max-Planck-Institut sei er selbst zwei, drei Jahre lang verführt gewesen und habe Tag und Nacht gearbeitet. Matze verbindet das mit KI und sozialen Medien. Hüther: Dass KI uns bei kognitiven Fähigkeiten überlegen ist, sei eine „Schmach“ – und die Aufforderung zu klären, was den Menschen ausmacht.",
    "📌 Es könne mit wirtschaftlichem Niedergang einhergehen; ganze Berufe könnten verschwinden [2:41].",
    "📌 Bild: Der Gärtner mit dem Laubbläser ist ersetzbar, der Gärtner, der seine Rosen liebt, nicht [2:41–2:42]."]),
 A("🏡 Optimismus: Dorf, Feuerwehrfest, Quelle", "2:43", "2:48", "gem", [
    "Matze ist optimistisch: Seine eigenen „Kreise“ würden weniger. Hüther: Normale Menschen auf dem Dorf wüssten, worauf es ankommt; beim Feuerwehrfest überlegten sie, wie sie sich unterstützen. Matze sieht in Ostdeutschland wieder Tauschsysteme ohne Geld.",
    "📌 Matze: Bei seinen Live-Abenden bittet er das Publikum, 10–15 Minuten mit Unbekannten zu reden – der schönste Moment des Abends [2:45].",
    "📌 Hüther: Jedes Kind komme mit dem Guten zur Welt; die Gesellschaft verunreinige die klare Quelle – man könne helfen, dass das später geschieht [2:46–2:47]."]),
 A("🐦 Der Neuntöter und Abschied", "2:48", "2:52", "r", [
    "Matzes letzte Frage: Was stünde auf einem Plakat am Alexanderplatz? Hüther würde niemandem etwas vorschreiben und schriebe etwas Rätselhaftes: „Der Neuntöter ist ein fröhlicher Vogel.“ Der Name klinge furchtbar, der Vogel spieße aber nur Beute auf Dornen.",
    "📌 Das sei eine Einladung, den eigenen Kopf zu benutzen, statt sich von einem Hirnforscher sagen zu lassen, wie man glücklich wird [2:49].",
    "📌 Schluss: Matze fasst drei Erkenntnisse zusammen (das Gehirn merkt sich die Lösung; Einstellung statt Dressur; Einstellung nur selbst änderbar) und empfiehlt eine Folge mit Gunter Schmidt [2:51].",
    "🔗 Zum Neuntöter: " + ABG + "."])]
T = [(re.search(r"\[(\d:\d\d)–", b["titel"]).group(1), re.search(r"–(\d:\d\d)\]", b["titel"]).group(1), re.sub(r"^\S+\s|\s\[.*$", "", b["titel"]), b["th"]) for b in AB]
_m = lambda s: int(s.split(":")[0]) * 60 + int(s.split(":")[1])
MIN = {}
for a, b, t, th in T: MIN[th] = MIN.get(th, 0) + _m(b) - _m(a)

# ---------- Reiter 1: Überblick ----------
TH = [{"k": "hirn", "n": "Gehirn und Lernen"}, {"k": "unruhe", "n": "Unruhe und Polarisierung"}, {"k": "lernen", "n": "Einstellung statt Dressur"},
      {"k": "bez", "n": "Beziehung und Liebe"}, {"k": "arbeit", "n": "Arbeit und Führung"}, {"k": "gem", "n": "Hierarchie und Gemeinschaft"},
      {"k": "selbst", "n": "Selbstliebe und Verstehen"}, {"k": "r", "n": "Einstieg, Werbung, Schluss"}]
kopf = {"typ": "folge", "k": K, "kompakt": True, "art": "Gespräch", "kanal": "Hotel Matze",
    "titel": TITEL, "gast": "Gerald Hüther",
    "rolle": "Neurobiologe und Autor, Vorstand der Akademie für Potentialentfaltung; im Gespräch mit Matze Hielscher",
    "datum": "2026 ❓", "dauer": "2 Std. 53 Min.", "url": URL,
    "thema": "Warum wir so unruhig sind, warum man andere nicht ändern kann und wie Gemeinschaften entstehen, in denen sich Menschen entfalten – aus Sicht eines Hirnforschers.",
    "kacheln": [["7", "Themen"], [str(len(P)), "Abgleich-Punkte"], ["8", "Diagramme"], [str(len(AB)), "Abschnitte"]],
    "wege": [[K + "ab", "📖", "Gespräch", "%d Abschnitte zum Aufklappen" % len(AB)], [K + "zeit", "🗓", "Zeitachse", "Ereignisse, Personen, Studien, Begriffe, Zahlen"], [K + "abgleich", "⚖️", "Abgleich", "alle Punkte, Diagramme, Prüfstand"]]}

kurz = abs_("⚡ In 30 Sekunden", [
    "**Unruhe:** Seit Corona sieht Hüther eine Verunsicherung wie nie; im Gehirn sei das Inkohärenz, die nach einer Lösung sucht [seine Sicht].",
    "**Lösungen:** Das Gehirn merkt sich die Lösung, nicht das Problem – auch schlechte Lösungen wie Gewalt, Rückzug oder Opferrolle.",
    "**Einstellung:** Belohnung und Strafe ändern nur Verhalten; ändern kann man nur sich selbst, andere nur einladen.",
    "**Gemeinschaft:** Hierarchie sei zu steif für die heutige Welt; gesucht sei eine Gemeinschaft, die durch Mögen und Liebe zusammenhält [seine Sicht]."])

FELD = {
 "hirn": ("🧠", "Das Gehirn bleibt lebenslang formbar; es speichert gefundene Lösungen [seine Sicht].", [
    "Das Dogma vom fertigen, genetisch festgelegten Gehirn sei in den 1990ern gekippt.",
    "Jonglier-Beispiel: Lernen verändert das Gehirn sichtbar – die Studien sagen: drei Bälle, drei Monate.",
    "Der Fadenwurm hat ungefähr so viele Gene wie der Mensch.",
    "Verdrängen ist eine kurzfristige Lösung; gute Traumatherapie integriert."]),
 "unruhe": ("🌪️", "Seit Corona herrsche Hilflosigkeit; das Netz bestätige jede Vorstellung [seine Sicht].", [
    "Erwartung und Nachrichten kollidieren – das Gehirn gerät in einen energiezehrenden, ungeordneten Zustand.",
    "Neu sei, dass sich jeder im Netz von Tausenden bestätigen lassen kann.",
    "Gegen Unruhe: die Welt wie ein Theater aus der Beobachterposition ansehen."]),
 "lernen": ("🎵", "Einstellungen entstehen aus Erfahrung und ändern sich nur von innen [seine Sicht].", [
    "Erfahrung → Einstellung → Verhalten; Beispiel Vorsingen in der zehnten Klasse.",
    "Dressur mit Belohnung und Strafe wirkt nur, solange sie anhält.",
    "Zwei Grundbedürfnisse: Verbundenheit und Autonomie.",
    "Schule lasse sich nicht von oben ändern; er setzt bei den Kleinsten an."]),
 "bez": ("💞", "Wer den Partner nach Katalog bestellt, macht ihn zum Objekt [seine Sicht].", [
    "Liebe sei das bedingungslose Interesse an der Entfaltung des anderen.",
    "Sein Beispiel: gerade Saatreihen, breitwürfige Frau – er änderte sich, nicht sie.",
    "Lösungen wie das eigene Schlafzimmer verbreiten sich ansteckend.",
    "Matze: Väter sind heute viel präsenter."]),
 "arbeit": ("🏥", "Loyalität und Teamgeist entstehen nicht durch Kontrolle oder Geld [seine Sicht].", [
    "Einwand Matze: Eine Pflegerin im Schichtdienst kann sich das Entfalten kaum leisten.",
    "Hüther: Teams, die die Arbeit selbst verteilen; im Notfall gebe es nur Notlösungen.",
    "Einladen setzt voraus, den anderen zu mögen – Beispiel Herr Müller, der Imker.",
    "KI ersetzt den Gärtner mit Laubbläser, nicht den, der seine Rosen liebt."]),
 "gem": ("🏘️", "Nach 10.000 Jahren Hierarchie suche die Menschheit eine neue Form von Gemeinschaft [seine Sicht].", [
    "Hierarchie sei kohärenzstiftend, aber für eine schnelle, globale Welt zu steif.",
    "Matze fragt nach: Warum werden dann „starke Männer“ gewählt?",
    "Vorbild Vielzeller: Spezialisten, die nicht konkurrieren.",
    "„Auf jeden kommt es an, aber vorwärts geht's nur gemeinsam.“"]),
 "selbst": ("🪞", "Wer sich selbst mag, kann andere mögen, einladen und verstehen wollen [seine Sicht].", [
    "Die größte Unfreiheit seien die eigenen Vorstellungen.",
    "Verstehen statt Brandmauer – auch bei Menschen, mit denen keiner redet.",
    "Herrschaft durch Verführung sei sicherer als durch Unterdrückung.",
    "Der Neuntöter ist ein fröhlicher Vogel – eine Einladung zum Selberdenken."])}
def _spanne(th):
    t = [(a, b) for a, b, _, x in T if x == th]
    return t[0][0], t[-1][1]
themen = {"typ": "themenfelder", "k": K, "titel": "🧭 Worum es geht – sieben Themen",
    "text": "Der Balken zeigt die Anteile an %d Minuten Gespräch (ohne Einstieg, Werbung und Schluss); die Themen wechseln sich im Gespräch ab. Karte antippen: Kernaussagen und Sprung ins Video." % sum(v for k, v in MIN.items() if k != "r"),
    "felder": [dict(k=k, n=n["n"], i=FELD[k][0], von=_spanne(k)[0], bis=_spanne(k)[1], min=MIN[k], satz=FELD[k][1], kern=FELD[k][2], st=zaehl(k))
               for n in TH if (k := n["k"]) != "r"]}

BT_TEXT = "Hier steht nur, ob Gesagtes und Daten übereinstimmen – kein Urteil darüber, wer Recht hat. Punkt antippen: Daten und Quelle."
bilanz = {"typ": "bilanz", "k": K, "titel": "⚖️ Abgleich auf einen Blick", "text": BT_TEXT, "punkte": P, "zeige": 8, "mehr": "Alle %d Punkte mit Quellen" % len(P)}
diagramme = {"typ": "diagramme", "titel": "📊 Die Zahlen auf einen Blick", "text": "Dunkelgrau: im Gespräch genannt. Farbig: Studien und amtliche Daten.",
    "tafeln": [{"n": "Jonglieren", "b": jongl}, {"n": "Belohnung", "b": lohn}, {"n": "Seelische Belastung", "b": psyche}]}
faden = abs_("Drei Leitgedanken", [
    "[seine Sicht] Das Gehirn ist lebenslang formbar und speichert die Lösungen, die wir für Probleme finden – auch ungünstige. Daraus werden Einstellungen, die unser Verhalten lenken.",
    "[seine Sicht] Wer andere zum Objekt von Erwartungen, Belehrung und Bewertung macht, verletzt ihre Grundbedürfnisse nach Verbundenheit und Freiheit. Ändern kann sich jeder nur selbst; andere kann man einladen, ermutigen, inspirieren.",
    "[seine Sicht] Die alte Hierarchie passt nicht mehr zur Welt; Gemeinschaften, in denen sich alle entfalten, entstehen von unten – wenn Menschen sich selbst und einander mögen. Was Studien zu einzelnen Punkten sagen, steht im Abgleich."])
hinweis = hin("**Gesundheit und Seele:** Was zu Trauma, Depression und Unruhe gesagt wird, ist als „[seine Sicht]“ gekennzeichnet; daneben stehen Daten. Das ist keine Empfehlung. Hilfe in seelischen Krisen: Telefonseelsorge 0800 111 0 111, kostenlos und rund um die Uhr.")
steck = tab(["🗂 Steckbrief", ""],
    ["Thema", "Ein Hirnforscher über Unruhe, Einstellungen, Liebe und Gemeinschaft"],
    ["Titel", TITEL],
    ["Kanal", "Hotel Matze (YouTube), Interview-Podcast von Matze Hielscher – " + L("Video ansehen", URL)],
    ["Sprecher", "Gerald Hüther (Gast), Matze Hielscher (Gastgeber, Name laut " + L("Podnews", PODN) + "; im Video nur „Matze“)"],
    ["Format", "Gespräch an einem Tisch; ein Werbe-Einspieler für die Live-Tour zum zehnjährigen Bestehen [0:12–0:14]"],
    ["Länge", "2 Std. 53 Min."],
    ["Datum", "2026 ❓ – im Transkript kein Datum (abgerufen am 03.12.2026); die Ankündigung nennt den Herbst 2026 als Jubiläum; ein Abschrift-Dienst führt das Video seit 30.08.2026"],
    ["Grundton", "ruhig, persönlich, viele Bilder und Alltagsbeispiele; der Gastgeber fragt nach und widerspricht an mehreren Stellen"],
    ["Grundlage", "automatisch erzeugte Untertitel; Hörfehler berichtigt (z. B. „Hüter“, „Ehrenforscher“, „Katiholamine“, „Neuentöter“)"],
    ["Weggelassen", "der Name eines Sängers und seine Behauptung über Chips [0:26, 1:42]; die Namen des Produktionsteams [2:51]"])
baum = {"typ": "baum", "titel": "🌳 Themenbaum des Gesprächs", "wurzel": "Was mit uns los ist",
  "unter": "Gerald Hüther · Hotel Matze · 2026 ❓ · 2 Std. 53 Min.",
  "knoten": [
   {"t": "🧠 Gehirn und Lernen", "k": [{"t": "Ein Suchender [0:02]"}, {"t": "Dogma vom fertigen Gehirn [0:05]"}, {"t": "Jongleur-Beispiel [0:07]"}, {"t": "Fadenwurm und Genom [0:09]"}, {"t": "Trauma und Verdrängen [0:58]"}]},
   {"t": "🌪️ Unruhe", "k": [{"t": "Verunsicherung seit Corona [0:14]"}, {"t": "Inkohärenz im Kopf [0:16]"}, {"t": "Lösungen: Kontrolle, Rückzug [0:18]"}, {"t": "Bestätigung im Netz [0:23]"}, {"t": "Realitätstheater [2:33]"}]},
   {"t": "🎵 Einstellung statt Dressur", "k": [{"t": "Verhalten und Einstellung [0:28]"}, {"t": "Das Vorsingen [0:33]"}, {"t": "Gospelchor: einladen [0:38]"}, {"t": "Zu doof für Mathe? [1:05]"}, {"t": "Schule und Zukunftsdialog [2:19]"}]},
   {"t": "💞 Beziehung", "k": [{"t": "Partner nach Katalog [0:42]"}, {"t": "Zwei Grundbedürfnisse [0:43]"}, {"t": "Das Gemüsebeet [0:48]"}, {"t": "Liebe als Interesse [0:53]"}, {"t": "Toxische Muster [1:06]"}]},
   {"t": "🏥 Arbeit", "k": [{"t": "Anja in der Notaufnahme [1:31]"}, {"t": "Loyalität [1:35]"}, {"t": "Herr Müller, der Imker [2:00]"}, {"t": "KI und der Gärtner [2:41]"}]},
   {"t": "🏘️ Gemeinschaft", "k": [{"t": "10.000 Jahre Hierarchie [1:15]"}, {"t": "Warum starke Männer? [1:19]"}, {"t": "1. Mai in Kreuzberg [1:24]"}, {"t": "Vom Einzeller zum Vielzeller [1:45]"}, {"t": "Feuerwehrfest und Quelle [2:43]"}]},
   {"t": "🪞 Selbstliebe", "k": [{"t": "Die größte Unfreiheit [1:54]"}, {"t": "Mit wem reden? [2:01]"}, {"t": "Warum er Bücher schreibt [2:08]"}, {"t": "Fluchtmodus [2:36]"}, {"t": "Der Neuntöter [2:48]"}]}]}
klapp = lambda t, u, *b: {"typ": "klapp", "titel": t, "unter": u, "bloecke": list(b)}
r1 = R(K, G + ": Überblick", kopf, kurz, themen, diagramme, bilanz, hinweis,
       klapp("🔦 Aus Hüthers Sicht – der rote Faden", "sein Standpunkt in drei Sätzen", faden),
       klapp("🌳 Themenbaum und Skizzen", "Gliederung des Gesprächs, zwei Zeichnungen", baum,
             {"typ": "illu", "id": "matze_dreiklang", "titel": "Skizze: Erfahrung – Einstellung – Verhalten (Darstellung laut Hüther, schematisch)"},
             {"typ": "illu", "id": "matze_bleiben", "titel": "Skizze: Bleibeabsicht der Beschäftigten 2018–2024 (belegte Daten, Gallup)"}),
       klapp("🗂 Steckbrief", "Kanal, Länge, Datum, Grundlage", steck))

# ---------- Reiter 2: Gespräch ----------
r2 = R(K + "ab", G + ": Gespräch",
       txt("Das Band zeigt die Themen im Zeitverlauf. Abschnitt antippen: Kernaussagen 📌, kurze Zitate 💬, Verweise auf den Abgleich 🔗, Ergänzungen 📚 und Offenes ❓. Wo es passt, steht das Diagramm gleich im Abschnitt. Zeitangaben springen ins Video."),
       {"typ": "gespraech", "titel": "🧭 Gesprächsverlauf – wann worüber gesprochen wird", "dauer": "2:52", "themen": TH, "teile": [{"von": a, "bis": b, "t": t, "th": th} for a, b, t, th in T]},
       *AB)

# ---------- Reiter 3: Zeitachse und Verzeichnisse ----------
def Z(z, j, t, f="", e=False): return {"z": z, "j": j, "t": t, "f": ("[%s]" % f) if f else "", "e": e}
zeit = {"typ": "zeitachse", "titel": "🗓 Zeitachse – Ereignisse, die im Gespräch vorkommen", "eintraege": [
    Z("um 1430", 1430, "Erste Hexenprozesse am Genfer See.", "", True),
    Z("1580–1650", 1580, "Höhepunkt der Hexenverfolgung – in der frühen Neuzeit, nicht im Mittelalter; im Gespräch der Kirche „im Mittelalter“ zugeordnet.", "1:02", True),
    Z("1939–1945", 1939, "Zweiter Weltkrieg; danach Verdrängen und Wiederaufbau in den 1950ern.", "0:59"),
    Z("15. Februar 1951", 1951, "Gerald Hüther wird in Emleben (Thüringen) geboren.", "", True),
    Z("1. Juli 1958", 1958, "Gleichberechtigungsgesetz: Ehefrauen dürfen arbeiten, wenn sie Ehe und Familie nicht vernachlässigen.", "1:13", True),
    Z("1960er–1980er", 1960, "Neurobiologie mit dem Dogma vom genetisch festgelegten, ausgereiften Gehirn (laut Hüther).", "0:07"),
    Z("1. Juli 1977", 1977, "Reform des Ehe- und Familienrechts: Frauen brauchen keine Einwilligung des Mannes mehr für eine Arbeit.", "1:13", True),
    Z("Ende der 1970er", 1979, "Hüther flieht aus der DDR; ab 1979 forscht er am Max-Planck-Institut für experimentelle Medizin in Göttingen.", "1:30", True),
    Z("1979", 1979, "Matze Hielscher wird geboren (laut eigener Angabe).", "2:24"),
    Z("1990er", 1990, "Umschwung: Bildgebung zeigt, dass Lernen das Gehirn verändert (laut Hüther).", "0:07"),
    Z("um 1995", 1995, "Hüther beginnt, populärwissenschaftlich zu schreiben.", "0:11"),
    Z("11. Dezember 1998", 1998, "Das Erbgut des Fadenwurms C. elegans ist entschlüsselt: 19.099 Gene für Eiweiße.", "0:09", True),
    Z("1999", 1999, "Auswertung von 128 Experimenten: Greifbare Belohnungen senken die Lust an der Aufgabe.", "0:29", True),
    Z("um 2000", 2000, "Das menschliche Genom gilt als entschlüsselt; die FAZ druckt Buchstaben des Codes ab (laut Hüther).", "0:09"),
    Z("2000", 2000, "Ryan und Deci: Selbstbestimmungstheorie mit drei Grundbedürfnissen.", "0:44", True),
    Z("22. Januar 2004", 2004, "Jonglier-Studie in „Nature“: graue Substanz nimmt nach drei Monaten Übung zu.", "0:07", True),
    Z("20. Oktober 2004", 2004, "Fertiges Humangenom: 19.599 bestätigte Gene für Eiweiße.", "0:09", True),
    Z("2007", 2007, "Tiefstand der Krankheitstage: 8,1 je Beschäftigtem.", "1:35", True),
    Z("2008", 2008, "Folgestudie: Veränderung im Gehirn schon nach sieben Tagen Jonglieren; 21,2 % der Väter beziehen Elterngeld.", "0:07", True),
    Z("Frühjahr 2011 – August 2012", 2011, "Zukunftsdialog der Bundeskanzlerin mit 134 Fachleuten, auch zum Lernen.", "2:20", True),
    Z("2015", 2015, "Hüther wird Vorstand der Akademie für Potentialentfaltung.", "1:22", True),
    Z("2016", 2016, "Hotel Matze beginnt (Rechnung aus „zehn Jahre im Herbst 2026“); „seit 2016 oder so“ wachse die Verunsicherung.", "0:13"),
    Z("2018", 2018, "78 % der Beschäftigten wollen in einem Jahr noch beim selben Arbeitgeber sein (Gallup).", "1:35", True),
    Z("2020", 2020, "Corona-Pandemie; Facebook-Experiment mit 23.377 Nutzern in den USA.", "0:14"),
    Z("1. Januar 2022", 2022, "Elektronische Krankmeldung eingeführt.", "1:35", True),
    Z("2023", 2023, "46,4 % der Väter beziehen Elterngeld.", "2:24", True),
    Z("2024", 2024, "Nur noch 50 % wollen bleiben, 9 % haben hohe Bindung (Gallup); 22 % der Erwachsenen mit depressiven Symptomen (RKI).", "1:35", True),
    Z("2025", 2025, "14,6 Krankheitstage je Beschäftigtem.", "1:35", True),
    Z("Herbst 2026", 2026, "Zehn Jahre Hotel Matze, Live-Abende in acht Städten.", "0:13"),
    Z("30. August 2026", 2026, "Frühester gefundener Nachweis des Videos (Abschrift-Dienst).", "", True)]}
personen = tab(["👤 Person", "Wer / was", "Rolle im Gespräch", "Fundstelle"],
    ["Gerald Hüther", "Neurobiologe, Autor; Vorstand der Akademie für Potentialentfaltung", "Gast", "[0:01]"],
    ["Matze Hielscher", "Gastgeber von Hotel Matze, Jahrgang 1979 (eigene Angabe)", "fragt, bringt eigene Beispiele, widerspricht", "[0:01]"],
    ["Donald Trump", "US-Präsident", "Beispiel für Nachrichten und für „starke Männer“", "[0:16, 1:20]"],
    ["„Key“ ❓", "unklar im Transkript; vermutlich ein weiterer Politiker", "Beispiel für „starke Männer“", "[1:20]"],
    ["Robert Habeck, Kevin Kühnert", "Politiker von Grünen und SPD", "Beispiel: einladend, dann aus dem „Betrieb“ ausgestiegen [Gastgeber]", "[1:38–1:39]"],
    ["Michail Gorbatschow", "letzter Staatschef der Sowjetunion", "Ausnahme beim Aufstieg in der Partei", "[1:41]"],
    ["Adolf Hitler", "Diktator", "Matzes Grenzfall: Mit wem redet man nicht?", "[2:02]"],
    ["Björn Höcke, Alice Weidel, Alexander Gauland", "AfD-Politiker (im Transkript „Frau Weigel“)", "Hüthers Stufenleiter: mit wem ein Gespräch möglich wäre", "[2:03]"],
    ["Angela Merkel", "Bundeskanzlerin 2005–2021", "Zukunftsdialog", "[2:19]"],
    ["Margret Rasfeld", "leitete bis 2016 die Evangelische Schule Berlin Zentrum (im Transkript „Marke Drasfeld“)", "im Zukunftsdialog dabei (laut Hüther)", "[2:20]"],
    ["Karl Valentin", "Komiker", "Zitat zur Erziehung (zugeschrieben)", "[2:32]"],
    ["Albert Einstein", "Physiker", "Zitat zum Vorbild (zugeschrieben)", "[2:32]"],
    ["Pippi Langstrumpf", "Romanfigur von Astrid Lindgren", "Vorbild für eine freie Haltung von Kindern", "[2:22]"],
    ["Gunter Schmidt", "Gast einer anderen Folge", "Empfehlung am Schluss", "[2:51]"],
    ["Anja, Herr Müller", "ausgedachte Beispielfiguren", "Pflegerin; Mitarbeiter und Imker", "[1:31, 1:59]"])
studien = tab(["📚 Studie oder Schrift", "Worum es geht", "Fundstelle", "Link"],
    ["Draganski u. a., „Nature“ 2004", "Jonglieren lernen verändert die graue Substanz", "[0:07]", L("Nature", DRAG)],
    ["„Changes in Gray Matter Induced by Learning – Revisited“, 2008", "Veränderung schon nach sieben Tagen", "[0:07]", L("PMC", DRIEM)],
    ["NHGRI 1998, C. elegans", "erstes entschlüsseltes Tier-Erbgut", "[0:09]", L("genome.gov", CEL)],
    ["NHGRI 2004, Humangenom", "fertige Sequenz, 19.599 Gene", "[0:09]", L("genome.gov", HGP)],
    ["Deci, Koestner, Ryan 1999", "128 Experimente zu Belohnung und Motivation", "[0:29]", L("PDF", DECI)],
    ["Ryan & Deci 2000", "Selbstbestimmungstheorie, drei Grundbedürfnisse", "[0:44]", L("PDF", SDT)],
    ["Facebook-Experiment, „Nature“ 2023", "Gleichgesinnte Inhalte und Polarisierung", "[0:23]", L("Nature", FB)],
    ["Solanki u. a. 2023", "Hormonmangel nach Anabolika", "[1:03]", L("PMC", AAS)],
    ["RKI-Panel „Gesundheit in Deutschland“ 2024", "depressive und Angst-Symptome", "[0:14]", L("BIÖG-Infodienst", RKI)],
    ["Gallup Engagement Index 2024", "Bindung und Bleibeabsicht der Beschäftigten", "[1:35]", L("PDF", GALLUP)],
    ["Bericht zum Zukunftsdialog 2012", "Vorschläge von 134 Fachleuten", "[2:20]", L("Bundesregierung", ZUK)],
    ["Rita Voltmer, Hexenverfolgung", "Aufsatz zur Ausstellung „Hexenwahn“", "[1:02]", L("DHM", HEXE)],
    ["Hüthers Buch über die Angst", "sein erstes Buch für ein breites Publikum (Titel im Gespräch nicht genannt; im Steckbrief „Biologie der Angst“)", "[2:15]", "–"])
begriffe = tab(["📖 Begriff", "Erklärung", "Fundstelle"],
    ["Neuroplastizität", "Fähigkeit des Gehirns, sich durch Erfahrung umzubauen", "[0:05]"],
    ["Genetischer Determinismus", "Annahme, dass die Gene festlegen, was aus einem Menschen wird", "[0:05]"],
    ["Kohärenz / Inkohärenz", "bei Hüther: geordnetes, energiesparendes Zusammenspiel der Nervenzellen gegenüber Durcheinander", "[0:16]"],
    ["Arousal", "Erregungszustand (im Transkript „Errausel“)", "[0:16]"],
    ["Belohnungszentrum", "Hirnbereiche, die bei Erfolg Botenstoffe ausschütten", "[0:19]"],
    ["Katecholamine, Endorphine", "Botenstoffe des Körpers (im Transkript „Katiholamine“)", "[0:19]"],
    ["Konditionierung", "Lernen durch Belohnung und Strafe", "[0:28]"],
    ["Einstellung, Haltung", "bei Hüther: verdichtete Erfahrung, die das Verhalten lenkt", "[0:30]"],
    ["Objekt machen", "jemanden zum Gegenstand von Erwartungen, Belehrung, Bewertung machen", "[0:43]"],
    ["Grundbedürfnisse", "bei Hüther Verbundenheit und Autonomie; die Selbstbestimmungstheorie nennt dazu Kompetenz 📚", "[0:43]"],
    ["Intrinsische Motivation 📚", "Lust an einer Sache um ihrer selbst willen", "[0:29]"],
    ["Verwicklung", "bei Hüther: eine früh gefundene Notlösung, die später einengt", "[1:05]"],
    ["Potenzial / Kompetenz", "was aus einem werden könnte / was man schon kann", "[1:43]"],
    ["Individualisierte Gemeinschaft", "„Auf jeden kommt es an, aber vorwärts geht's nur gemeinsam“", "[1:49]"],
    ["Besitzstandswahrungsgemeinschaft", "Hüthers Wort für eine Gesellschaft, die vor allem Besitz sichern will", "[1:50]"],
    ["Selbstverschuldete Unmündigkeit", "Ausdruck aus Kants „Was ist Aufklärung?“ 📚", "[1:54]"],
    ["Potentialentfaltung", "Name seiner Akademie; Entfaltung der Möglichkeiten von Einzelnen und Gemeinschaften", "[1:22]"],
    ["Nestmodell", "nach einer Trennung bleiben die Kinder in der Wohnung, die Eltern wechseln", "[2:25]"],
    ["Spalierobst", "an Gerüsten festgebundene Obstbäume – Hüthers Bild für Erziehung", "[2:31]"],
    ["Elektronische Krankmeldung (eAU) 📚", "seit 2022 melden Praxen Krankschreibungen direkt an die Kasse", "[1:35]"],
    ["Hypogonadismus 📚", "Mangel an Geschlechtshormonen, etwa nach Anabolika", "[1:03]"],
    ["Neuntöter", "Singvogel, der Beute auf Dornen spießt", "[2:48]"])
_ST = {"g": "deckt sich", "t": "teils", "u": "Unterschied", "o": "offen ❓", "": "nicht geprüft"}
zahlen = tab(["📊 Zahl im Gespräch", "Angabe", "Stand im Abgleich", "Fundstelle"],
    *[[n, w, _ST[s], "[%s]" % f] for n, w, s, f in [
    ("Jahre als experimenteller Hirnforscher", "rund 20–30 (im Transkript unklar)", "", "0:05"),
    ("Jonglier-Beispiel", "fünf Bälle, ein halbes Jahr", "t", "0:07"),
    ("Jahrzehnte des Dogmas / des Umschwungs", "1960er–1980er / 1990er", "t", "0:07"),
    ("Genom-Abdruck in der FAZ", "um 2000", "o", "0:09"),
    ("Gene von Fadenwurm und Mensch", "„genauso viele“", "g", "0:09"),
    ("Populärwissenschaftliche Beiträge seit", "etwa 1995", "", "0:11"),
    ("Grüntöne im Amazonas", "120", "o", "0:12"),
    ("Hotel Matze: Jubiläum / Städte", "zehn Jahre im Herbst 2026 / acht", "", "0:13"),
    ("Verunsicherung seit", "Corona; „seit 2016 oder so“", "t", "0:14"),
    ("Bestätigung im Netz", "20, 100, Tausende", "t", "0:23"),
    ("Leute, die man mitbringt", "500", "", "0:29"),
    ("Vorsingen in der", "10. Klasse", "", "0:33"),
    ("Belohnung fürs Singen", "100 €", "", "0:34"),
    ("Streit zu Hause", "90 % (Matze) / 100 % (Hüther)", "", "0:50"),
    ("Studium hinwerfen wollen", "20-mal", "", "1:01"),
    ("Bodybuilder-Bild hält bis", "etwa 40", "", "1:04"),
    ("Hierarchisches Ordnungssystem seit", "rund 10.000 Jahren", "o", "1:15"),
    ("Welt so einfach wie vor", "300 Jahren", "", "1:21"),
    ("1. Mai in Kreuzberg", "Hunderttausende", "", "1:24"),
    ("Parteikarriere", "über 10 Jahre", "", "1:40"),
    ("Grundbedürfnisse", "zwei", "t", "0:44"),
    ("Englische Fachartikel geschrieben", "30 Jahre lang", "", "2:15"),
    ("Kultusminister abgesetzt in", "14 Tagen", "o", "2:21"),
    ("Matzes Geburtsjahr", "1979", "", "2:24"),
    ("Entwicklung schon möglich mit", "25 Jahren", "", "2:30"),
    ("Kinder unverwickelt bis", "etwa drei Jahre", "", "2:31"),
    ("Tag und Nacht gearbeitet", "zwei bis drei Jahre", "", "2:39"),
    ("Gespräch mit Nachbarn bei Live-Abenden", "10–15 Minuten", "", "2:45")]])
r3 = R(K + "zeit", G + ": Zeitachse",
       txt("Oben die Ereignisse in zeitlicher Folge; Einträge mit 📚 sind Ergänzungen, die im Gespräch nicht oder ohne Datum vorkommen. Darunter vier Verzeichnisse zum Aufklappen."),
       zeit,
       klapp("👤 Personen", "%d Einträge" % len(personen["zeilen"]), personen),
       klapp("📚 Studien und Schriften", "mit Fundstelle und Link", studien),
       klapp("📖 Begriffe", "von Neuroplastizität bis Neuntöter", begriffe),
       klapp("📊 Zahlen-Verzeichnis", "jede genannte Zahl mit dem Stand des Abgleichs", zahlen))

# ---------- Reiter 4: Abgleich ----------
diagr4 = {"typ": "diagramme", "titel": "📊 Diagramme zum Abgleich", "text": "Dunkelgrau: im Gespräch genannt. Farbig: Studien und amtliche Daten.",
    "tafeln": [{"n": "Jonglieren", "b": jongl}, {"n": "Gene", "b": gene}, {"n": "Belohnung", "b": lohn}, {"n": "Seelische Belastung", "b": psyche},
               {"n": "Facebook", "b": netz}, {"n": "Krankheitstage", "b": krank}, {"n": "Väter", "b": vaeter}]}
PS = dict(pruefstand=True)
ps_text = dict(txt("**Gleicher Maßstab für beide Seiten.** Oben steht, was Daten und Studien zu den Aussagen sagen. Hier steht, was auf Seiten von Staat und Institutionen belegt ist – Entscheidungen, Lücken, Grenzen der eigenen Daten. Nur Punkte mit Quelle; die Bewertung bleibt bei dir."), **PS)
ps_staat = dict(tab(["🏛️ Staat und Institutionen im Prüfstand", "Was belegt ist 📚", "Quelle"],
    ["Erwerbsarbeit von Ehefrauen", "Bis zum 30.06.1977 durfte eine Ehefrau in der Bundesrepublik nach dem Gesetz nur arbeiten, wenn sie ihre Pflichten in Ehe und Familie nicht vernachlässigte. Der Bundestag beschloss die Änderung am 08.04.1976; das Gleichberechtigungsgesetz von 1958 hatte zuvor schon erste Schritte gebracht.", L("bpb", BPB77)],
    ["Hexenprozesse", "Die meisten Hexenprozesse führten weltliche Gerichte, oft kleiner Herrschaften mit besonders vielen Verfahren; Geistliche beider Konfessionen trieben sie als Prediger und Autoren an. Die Inquisition in Spanien, Portugal und Italien verfuhr vergleichsweise gemäßigt.", L("Rita Voltmer, DHM", HEXE)]), **PS)
ps_daten = dict(tab(["📉 Daten, die nicht erhoben wurden", "Was dazu belegt ist 📚", "Quelle"],
    ["Vergleichbarkeit der Krankheitstage", "Destatis schreibt, der Anstieg seit 2021 gehe vermutlich teils auf die elektronische Krankmeldung zurück; wie groß dieser Anteil ist, beziffert die Seite nicht. Daten der Krankenkassen erfassen meist erst Fälle ab drei Tagen.", L("Destatis, Stand 23.07.2026", KRANK)],
    ["Seelische Gesundheit im Zeitverlauf", "Die Fachstelle schreibt, der höhere Wert 2024 gehe großenteils auf die neue Befragungsmethode zurück; ob sich die Verschlechterung von 2020 bis 2023 fortsetzt, lasse sich daher nicht abschließend beurteilen.", L("BIÖG-Infodienst nach RKI", RKI)]), **PS)
ps_fragen = dict(abs_("❓ Offene Fragen an die Institutionen", [
    "Wie groß ist der Anteil der elektronischen Krankmeldung am Anstieg der Krankheitstage seit 2022? Destatis nennt keinen Wert.",
    "Wann liegen vergleichbare Werte zur seelischen Gesundheit nach dem Methodenwechsel von 2024 vor?",
    "Gibt es für Deutschland Messungen, wie stark soziale Netzwerke Meinungen bestätigen und polarisieren, vergleichbar mit dem US-Experiment von 2020?"]), **PS)
ps_stand = dict(abs_("⚖️ Stand der Belege", [
    "Belegt ist vieles, worauf sich Gast und Gastgeber stützen: Lernen verändert das erwachsene Gehirn sichtbar, Fadenwurm und Mensch haben ähnlich viele Gene, greifbare Belohnungen senken in Experimenten die Lust an einer Aufgabe, die Bleibeabsicht der Beschäftigten ist seit 2018 deutlich gesunken, Väter beziehen heute mehr als doppelt so oft Elterngeld wie 2008, und bis 1977 schränkte das Gesetz die Arbeit von Ehefrauen ein.",
    "Ebenso belegt sind Abweichungen: Die Jonglier-Studie nutzte drei Bälle und drei Monate, die Hexenverfolgung fällt in die frühe Neuzeit und lag meist bei weltlichen Gerichten, und ein großes Experiment fand weniger Polarisierung durch Meinungsblasen als vermutet. Die Psychologie nennt drei Grundbedürfnisse statt zwei.",
    "Offen bleiben: der FAZ-Abdruck, die 120 Grüntöne, die Rolle der Botenstoffe, der Streit mit der Pharmaindustrie, die gefälschten Videos, Hüthers Teilnahme am Zukunftsdialog und das Valentin-Zitat.",
    "Ein Urteil, wer Recht hat, steht hier nicht. Die Bewertung bleibt bei dir."]), **PS)
offen = abs_("❓ Offen geblieben", [
    "Veröffentlichungsdatum des Videos: nicht gefunden; frühester Nachweis 30.08.2026 (Abschrift-Dienst), Jubiläum im Herbst 2026 angekündigt.",
    "FAZ-Abdruck vom 27.06.2000: nur über Katalog und Bericht belegt, nicht am Original.",
    "120 Grüntöne im Amazonas, „die meisten rechnen mit Krieg“: keine Quelle geprüft.",
    "Endorphine und Katecholamine als „Wachstumshormone“: in den geprüften Arbeiten nicht belegt (dort BDNF).",
    "Webseite der Pharmaindustrie gegen Hüther wegen ADHS: nicht gefunden.",
    "KI-gefälschte Videos von Hüther und die Rechtslage dazu: nicht gefunden bzw. nicht geprüft.",
    "Hüthers und Rasfelds Teilnahme am Zukunftsdialog: im gelesenen Teil des Berichts nicht gefunden.",
    "„Akademie für Entwicklungshilfe“ und Initiative „Kinderliebe“: Namen aus dem Transkript, nicht geprüft.",
    "Haft in der DDR, die Hüther am Ende erwähnt [2:36]: nicht geprüft.",
    "Herkunft der Zitate von Karl Valentin und Albert Einstein: nicht geprüft.",
    "Wohnort Witzenhausen und der Politiker „Key“ [1:20]: unklar im Transkript."])
def _links(*objs):
    aus, seh = [], set()
    def lauf(o):
        if isinstance(o, str):
            for t, u in re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", o):
                if u not in seh: seh.add(u); aus.append([t, u])
        elif isinstance(o, dict): [lauf(v) for v in o.values()]
        elif isinstance(o, (list, tuple)): [lauf(v) for v in o]
    lauf(objs); return aus
VIDEO_Q = ["Video: " + TITEL + " – Kanal Hotel Matze (YouTube)", URL]
quellen4 = {"typ": "quellen", "eintraege": [VIDEO_Q] + _links(P, diagr4, bleiben, ps_staat, ps_daten, studien, steck)}
r4 = R(K + "abgleich", G + ": Abgleich",
       txt("Zuerst die Diagramme, dann alle %d Punkte nach Themen, dann der Prüfstand für Staat und Institutionen. Oben steht jeweils die Aussage aus dem Gespräch, darunter Daten und Quelle. **Keine Empfehlung.**" % len(P)),
       diagr4, bleiben,
       {"typ": "bilanz", "k": K, "titel": "⚖️ Alle Punkte", "text": BT_TEXT, "punkte": P, "filter": True, "zu": True, "gruppen": True},
       ps_text,
       dict(klapp("🏛️ Staat und Institutionen im Prüfstand", "2 belegte Punkte mit Quelle", ps_staat), **PS),
       dict(klapp("📉 Daten, die nicht erhoben wurden", "2 Grenzen: Krankheitstage, seelische Gesundheit", ps_daten), **PS),
       dict(klapp("❓ Offene Fragen an die Institutionen", "3 Fragen, aus den Punkten abgeleitet", dict(ps_fragen, titel="Fragen")), **PS),
       ps_stand,
       klapp("❓ Offen geblieben", "was nicht belegt oder nicht geprüft werden konnte", offen),
       hin("Zu Trauma, Depression und Unruhe: Hilfe in seelischen Krisen gibt die Telefonseelsorge, 0800 111 0 111, kostenlos und rund um die Uhr."),
       klapp("🔗 Quellen", "alle Links dieses Abgleichs", quellen4))

# ---------- Einbau bei A-13 vor „web“ (wiederholbar) ----------
Q = os.environ.get('QW_Q', 'quelle/gruenwissen.html'); h = open(Q).read()
m = re.search(r'(<script type="application/json" id="daten">)(.*?)(</script>)', h, re.S); d = json.loads(m.group(2))
U = next(x for x in d['autoren'] if x['id'] == AUTOR); neu = [r1, r2, r3, r4]; ids = [r['id'] for r in neu]
U['reiter'] = [r for r in U['reiter'] if r['id'] not in ids]
i = next(n for n, r in enumerate(U['reiter']) if r['id'] == 'web'); U['reiter'][i:i] = neu
qr = next((r for r in U['reiter'] if r['id'] == 'quellen'), None)
if qr:
    qb = next((b for b in qr['bloecke'] if b.get('typ') == 'quellen'), None)
    if qb is not None and not any(e[1] == URL for e in qb['eintraege']): qb['eintraege'].insert(1, VIDEO_Q)
h = h[:m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + h[m.end(2):]
open(Q, 'w').write(h); print('eingebaut:', ids, '·', len(AB), 'Abschnitte ·', len(P), 'Punkte', STN)
