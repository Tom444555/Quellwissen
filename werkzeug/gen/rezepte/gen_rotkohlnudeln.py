import json, sys
sys.path.insert(0, '/home/claude/quellwissen/werkzeug')
from bausteine import *
DGE = "https://www.dge.de/fileadmin/dok/gesunde-ernaehrung/faq/DGE-FAQ-Ballaststoffe-2021.pdf"
BLS = "https://www.blsdb.de/"

rezept = R("rezept", "Rezept",
    illu("rotkohlnudeln_bild", "Auflaufform im Schnitt: unten Apfel-Rotkohl, darauf Bandnudeln in Frischkäse-Soße, oben geschmolzener Käse"),
    tab(["Zutat", "Menge"],
        ["**Für den Rotkohl**", ""],
        ["Rotkohl", "300 g"],
        ["Äpfel", "150 g"],
        ["Zwiebel", "½"],
        ["Öl", "10 g"],
        ["Zucker", "20 g"],
        ["Salz", "¼ TL"],
        ["Wasser", "100 g"],
        ["Rotwein", "60 g"],
        ["Rotweinessig (oder Apfelessig oder Weißweinessig)", "15 g"],
        ["Kirschmarmelade", "1 EL"],
        ["**Für die Nudeln**", ""],
        ["Linguine, Fettuccine oder Tagliatelle", "250 g"],
        ["Nudelwasser (vom Kochen)", "4 Suppenkellen"],
        ["Frischkäse – oder Creme Vega", "90 g – oder 75 g"],
        ["Thymian", "½ TL"],
        ["Salz", "¼ TL"],
        ["**Zum Überbacken**", ""],
        ["Geriebener Käse", "50 g"]),
    illu("rotkohlnudeln_leiste", "Schneiden, Zwiebel anschwitzen, Rotkohl schmoren, Nudeln kochen, Frischkäse-Soße, schichten und überbacken"),
    tab(["#", "Schritt", "Zeit", "Hinweis [Ergänzung]"],
        ["1", "Äpfel entkernen und klein würfeln oder grob raspeln.", "", "Die Schale kann dranbleiben. Säuerliche Sorten wie Boskoop oder Elstar passen gut."],
        ["2", "Rotkohl fein hobeln oder in feine Streifen schneiden.", "", "Strunk vorher keilförmig herausschneiden. Je feiner die Streifen, desto sicherer wird der Kohl in der angegebenen Zeit weich. Rotkohl färbt – Brett und Hände gleich abspülen."],
        ["3", "Die halbe Zwiebel fein würfeln.", "", ""],
        ["4", "Öl in einem großen Topf erhitzen und die Zwiebel darin anschwitzen.", "", "Mittlere Hitze, bis die Würfel glasig sind – nicht bräunen."],
        ["5", "Rotkohl, Äpfel, Zucker, ¼ TL Salz, Wasser, Rotwein und Essig zugeben und alles gut vermischen. Aufkochen und bei niedriger Hitze schmoren.", "ca. 45–50 Min.", "Mit Deckel, zwischendurch umrühren. Setzt der Kohl an, einen Schluck Wasser nachgießen. Am Ende soll kaum noch Flüssigkeit im Topf stehen, sonst wird der Auflauf unten nass."],
        ["6", "Kirschmarmelade unter den Rotkohl rühren. ❓ [unklar: Dieser Schritt fehlt auf den Bildschirmfotos; die Marmelade steht nur in der Zutatenliste.]", "", "Üblich ist, sie am Ende der Garzeit einzurühren und noch einmal abzuschmecken."],
        ["7", "Nudeln in Salzwasser gar kochen. Vor dem Abgießen 4 Suppenkellen Nudelwasser in eine Schüssel geben.", "nach Packung", "Etwa 10 Min. vor Ende der Rotkohl-Garzeit beginnen und den Ofen auf 220 °C Ober-/Unterhitze vorheizen. Eine Suppenkelle fasst je nach Größe rund 100–150 ml."],
        ["8", "Frischkäse (oder Creme Vega), Thymian und ¼ TL Salz zum Nudelwasser in die Schüssel geben und verrühren. Nudeln abgießen und mit der Soße mischen, mit Salz und Thymian abschmecken.", "", "Mit dem Schneebesen wird die Soße glatt."],
        ["9", "Nudeln in der Soße ruhen lassen und zwischendurch einmal durchmischen.", "5–10 Min.", "Laut Vorlage wirkt die Soße zuerst sehr flüssig und zieht dann an – die Stärke aus Nudeln und Kochwasser bindet sie."],
        ["10", "Rotkohl in eine Auflaufform geben, die Nudeln daraufsetzen und den Käse darüberstreuen.", "", "Dass der Rotkohl zuerst in die Form kommt, ergibt sich aus dem Text („Nudeln auf den Rotkohl“). Formgröße etwa 20 × 30 cm."],
        ["11", "Im vorgeheizten Ofen bei 220 °C Ober-/Unterhitze überbacken, bis der Käse geschmolzen ist.", "ca. 10–15 Min.", "Mittlere Schiene. Für mehr Farbe die letzten 2–3 Min. auf eine höhere Schiene stellen."]),
    hin("Hinweis aus der Vorlage zum Käse: Neben den 50 g steht in Klammern „100–150 g, je …“ – der Rest ist auf dem Bildschirmfoto abgeschnitten ❓. Gemeint ist offenbar, dass je nach Geschmack auch deutlich mehr Käse geht."))

tipps = R("tipps", "Tipps & Varianten",
    abs_("Zeit sparen [Ergänzung]", [
        "**Rotkohl vorkochen:** Der Kohl braucht die längste Zeit. Am Vortag geschmort schmeckt er durchgezogen noch runder; dann dauert der Auflauf nur so lange wie das Nudelkochen plus Überbacken.",
        "**Reste verwerten:** Übriger Rotkohl vom Sonntagsessen (etwa 400–450 g fertig) ersetzt die Schritte 1–6 – zum Beispiel „Rotkohl wie von Oma“ (R-20).",
        "**Aus dem Glas:** Geht auch; Glas-Rotkohl ist schon gesüßt und gesäuert, dann Zucker, Essig und Marmelade erst nach dem Probieren zugeben."]),
    abs_("Ohne Alkohol [Ergänzung]", [
        "Den Rotwein 1:1 durch roten Traubensaft, Apfelsaft oder Wasser ersetzen; bei Saft den Zucker halbieren.",
        "Beim Schmoren verfliegt nur ein Teil des Alkohols. Essen Kinder mit, ist die Variante ohne Wein die einfache Lösung."]),
    abs_("Abwandeln [Ergänzung]", [
        "**Vegan:** Die Vorlage nennt Creme Vega (75 g) statt Frischkäse; dazu einen pflanzlichen Reibekäse nehmen.",
        "**Marmelade:** Statt Kirschmarmelade passen Johannisbeergelee oder Preiselbeeren.",
        "**Gewürze:** Wer es klassisch mag, gibt 1 Lorbeerblatt und 2 Nelken mit in den Topf (vor dem Schichten herausnehmen).",
        "**Biss:** Eine Handvoll gehackte Walnüsse mit dem Käse aufstreuen.",
        "**Nudeln:** Bandnudeln halten die Soße gut; kurze Nudeln wie Penne lassen sich leichter portionieren."]),
    abs_("Aufbewahren [Ergänzung]", [
        "Abgedeckt im Kühlschrank 2 Tage. Zum Aufwärmen einen Schluck Wasser oder Milch zugeben, die Nudeln saugen nach.",
        "Der geschmorte Rotkohl allein lässt sich gut einfrieren, der fertige Auflauf weniger (Nudeln werden weich). Mehr: {{s:einfrieren|Einfrieren}}."]),
    tab(["Problem [Ergänzung]", "Ursache", "Abhilfe"],
        ["Rotkohl noch bissfest", "Streifen zu dick oder Hitze zu niedrig", "10–15 Min. länger schmoren, bei Bedarf Wasser nachgießen"],
        ["Rotkohl wird blau-violett", "zu wenig Säure", "einen Spritzer Essig einrühren – die Farbe kippt zurück ins Rote"],
        ["Auflauf steht im Saft", "Rotkohl zu nass eingefüllt", "die letzten Minuten ohne Deckel einkochen"],
        ["Soße bleibt dünn", "zu viel oder zu wenig stärkehaltiges Nudelwasser", "länger ruhen lassen; beim nächsten Mal mit 3 Kellen beginnen"],
        ["Nudeln oben trocken", "zu lange überbacken", "nur backen, bis der Käse geschmolzen ist; Nudeln vorher gut in Soße wenden"]))

chemie = R("chemie", "Warum es klappt",
    abs_("Rot oder blau – der Farbstoff reagiert auf Säure [Ergänzung]", [
        "Die Farbe des Rotkohls stammt von {{b:anthocyane|Anthocyanen}}. Diese Farbstoffe ändern ihren Ton mit dem Säuregrad: in saurer Umgebung rot, im neutralen Bereich violett, im Basischen blau bis grün.",
        "Darum heißt dasselbe Gemüse je nach Gegend und Zubereitung Rotkohl oder Blaukraut. Essig, Wein und Apfel halten den Kohl im Topf rot.",
        "Die Säure kommt hier gleich zu Beginn dazu. Das hält die Farbe, macht den Kohl aber etwas langsamer weich – ein Grund für die 45–50 Min. Garzeit."]),
    abs_("Süß und sauer im Gleichgewicht [Ergänzung]", [
        "Zucker, Apfel und Kirschmarmelade stehen gegen Essig und Wein. Die leichte Schärfe und Bitterkeit des Kohls tritt dahinter zurück.",
        "Apfel und Marmelade bringen außerdem Pektin mit, das den Schmorsaft leicht bindet."]),
    abs_("Nudelwasser als Soßenbinder [Ergänzung]", [
        "Beim Kochen geben die Nudeln {{b:staerke|Stärke}} ans Wasser ab. Dieses trübe Kochwasser bindet die Soße, ganz ohne Mehl oder Sahne.",
        "Zusammen mit dem Frischkäse entsteht eine cremige Emulsion. In der Ruhezeit nehmen die Nudeln Flüssigkeit auf und die Stärke dickt nach – deshalb wirkt die Soße erst zu dünn und passt nach 5–10 Min.",
        "Der Trick funktioniert nur mit heißem Nudelwasser direkt aus dem Topf."]),
    abs_("Kurz und heiß überbacken [Ergänzung]", [
        "Alle Zutaten sind schon gar. Die 220 °C sollen nur den Käse schmelzen und leicht bräunen; längeres Backen trocknet die Nudeln aus."]))

einordnung = R("einordnung", "Was drin steckt",
    txt("Die Bildschirmfotos enthalten keine Nährwert- oder Gesundheitsangaben. Die Werte hier sind ein eigener Überschlag aus den Zutaten [Ergänzung] mit Daten des Bundeslebensmittelschlüssels (BLS 4.0) – keine Laboranalyse. Gerechnet mit rohen Zutaten, Rapsöl, trockenem Rotwein, Frischkäse der Doppelrahmstufe und Gouda. Eine Portionszahl nennt der sichtbare Teil der Vorlage nicht; 250 g Nudeln reichen üblicherweise für 3 Portionen."),
    {"typ": "balken", "titel": "📊 Woher die Energie kommt – ganzer Auflauf, in kcal", "einheit": "kcal", "dez": 0,
     "zeilen": [["Nudeln, 250 g", 865], ["Frischkäse, 90 g", 227], ["Käse, 50 g", 190], ["Öl, 10 g", 90],
                ["Äpfel, 150 g", 87], ["Rotkohl, 300 g", 84], ["Zucker, 20 g", 80],
                ["Kirschmarmelade, 20 g", 47], ["Rotwein, 60 g", 42], ["Zwiebel und Essig", 17]],
     "quelle": "Eigener Überschlag nach [Max Rubner-Institut: Bundeslebensmittelschlüssel (BLS) 4.0](" + BLS + "), CC BY 4.0, Werte ausgewählt und gerundet",
     "hinweis": "Zusammen rund 1.730 kcal. Die Hälfte davon liefern die Nudeln; die 300 g Rotkohl tragen nur etwa 5 % bei."},
    tab(["Je Portion (Überschlag)", "bei 3 Portionen", "bei 4 Portionen"],
        ["Energie", "ca. 575 kcal", "ca. 430 kcal"],
        ["Eiweiß", "ca. 18 g", "ca. 14 g"],
        ["Fett", "ca. 17 g", "ca. 13 g"],
        ["Kohlenhydrate", "ca. 79 g", "ca. 60 g"],
        ["Ballaststoffe", "ca. 7 g", "ca. 5 g"],
        ["Calcium", "ca. 240 mg", "ca. 180 mg"]),
    abs_("Einordnung [Ergänzung]", [
        "**Ballaststoffe:** Die DGE nennt für Erwachsene mindestens 30 g am Tag ([DGE, Fragen und Antworten zu Ballaststoffen](" + DGE + ")). Eine von drei Portionen liefert davon etwa ein Viertel; mit Vollkornnudeln wird es mehr.",
        "**Vitamin C:** Roher Rotkohl enthält laut BLS rund 67 mg je 100 g. Vitamin C ist hitze- und wasserempfindlich; nach 45–50 Min. Schmoren und dem Überbacken bleibt davon nur ein Teil. ❓ Wie viel genau, hängt von Zeit, Temperatur und Flüssigkeit ab – einen Wert für dieses Gericht gibt es nicht.",
        "**Farbstoffe:** Die {{b:anthocyane|Anthocyane}} des Rotkohls gehören zu den sekundären Pflanzenstoffen; mehr dazu im Biochemie-Eintrag.",
        "**Calcium:** Der größte Teil stammt aus dem Reibekäse (rund 430 mg in 50 g).",
        "**Zucker:** 20 g Zucker und 1 EL Marmelade sind zusammen etwa 30 g zugesetzter Zucker im ganzen Auflauf, also rund 10 g je Portion bei dreien."]),
    hin("**Gut zu wissen:** Enthält Gluten (Nudeln) und Milch (Frischkäse, Käse) sowie Rotwein – Varianten ohne Alkohol und ohne Milch stehen unter „Tipps & Varianten“."))

quellen = R("quellen", "Quellen",
    q(["mix-dich-gluecklich.de: Rezept nach neun Bildschirmfotos des Nutzers vom 02.12.2026 (Zutatenliste und Zubereitung „Klassisch“); Titel und Adresse der Rezeptseite sind auf den Fotos nicht zu sehen, die Originalseite wurde nicht aufgerufen", "https://www.mix-dich-gluecklich.de/"],
      ["Max Rubner-Institut (2025): Bundeslebensmittelschlüssel (BLS) 4.0, CC BY 4.0 – Nährwerte der Zutaten, ausgewählt und gerundet", BLS],
      ["DGE: Ausgewählte Fragen und Antworten zu Ballaststoffen (2021)", DGE]),
    txt("Zutaten, Mengen, Zeiten und Temperatur stammen aus den Bildschirmfotos des Nutzers; die Arbeitsschritte sind neu formuliert und durchnummeriert (die Vorlage zählt anders, ihre Schritte 1, 2 und 8 sind auf den Fotos nicht zu sehen). Die Thermomix-Variante der Vorlage war nicht abgebildet und fehlt deshalb. Der Titel „Rotkohl-Nudel-Auflauf“ ist ein eigener Arbeitstitel [Ergänzung]. Mit [Ergänzung] Markiertes – Hinweise zu den Schritten, Varianten, Problemtabelle, Küchenchemie und der Nährwert-Überschlag – stammt aus allgemeinem Küchenwissen und den genannten Quellen. Verwandtes Rezept: „Rotkohl wie von Oma“ (R-20)."))

e = {"id": "rotkohlnudeln", "nr": "R-23", "titel": "Rotkohl-Nudel-Auflauf mit Frischkäse-Soße",
    "illu": "rotkohlnudeln_bild", "fotos": [],
    "text": "Geschmorter Apfel-Rotkohl mit Rotwein und Kirschmarmelade, darauf Bandnudeln in einer schnellen Frischkäse-Soße aus Nudelwasser, mit Käse überbacken. Der Rotkohl schmort 45–50 Min., der Rest geht nebenher.",
    "stichworte": ["Rotkohl", "Blaukraut", "Rotkraut", "Nudelauflauf", "Auflauf", "Nudeln", "Linguine", "Fettuccine", "Tagliatelle", "Bandnudeln", "Frischkäse", "Creme Vega", "Kirschmarmelade", "Rotwein", "Thymian", "überbacken", "vegetarisch", "Wintergericht", "Resteverwertung", "Mix dich glücklich", "Anthocyane", "Nudelwasser"],
    "pflanzen": [],
    "kurz": "Äpfel würfeln, Rotkohl fein hobeln, Zwiebel in Öl anschwitzen. Kohl und Äpfel mit Zucker, Salz, Wasser, Rotwein und Essig 45–50 Min. bei niedriger Hitze schmoren, Kirschmarmelade einrühren. Bandnudeln kochen, 4 Kellen Nudelwasser mit Frischkäse, Thymian und Salz verrühren, Nudeln darin 5–10 Min. ziehen lassen. Rotkohl in die Form, Nudeln darauf, Käse darüber und 10–15 Min. bei 220 °C Ober-/Unterhitze überbacken.",
    "steckbrief": [
        ["Menge", "1 Auflaufform [Ergänzung: etwa 3 Portionen; die Vorlage nennt im sichtbaren Teil keine Zahl]"],
        ["Gesamtzeit", "[Ergänzung] rund 1¼ Std.: ca. 15 Min. Schneiden + 45–50 Min. Schmoren (dabei Nudeln und Soße) + 10–15 Min. Überbacken"],
        ["Backen", "220 °C Ober-/Unterhitze, ca. 10–15 Min., vorgeheizt"],
        ["Art", "vegetarischer Auflauf; vegan mit Creme Vega und pflanzlichem Reibekäse"],
        ["Geräte", "großer Topf mit Deckel, Nudeltopf, Schüssel, Suppenkelle, Auflaufform, Hobel oder Messer"],
        ["Aufbewahrung", "[Ergänzung] abgedeckt im Kühlschrank 2 Tage"],
        ["Quelle", "mix-dich-gluecklich.de (Bildschirmfotos des Nutzers)"]],
    "reiter": [rezept, tipps, chemie, einordnung, quellen]}
json.dump(e, open('/home/claude/scratch/rkn/rotkohlnudeln.json', 'w'), ensure_ascii=False)
print('ok')
