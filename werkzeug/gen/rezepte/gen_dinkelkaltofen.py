import json, sys
sys.path.insert(0, '/home/claude/quellwissen/werkzeug')
from bausteine import *
DGE = "https://www.dge.de/fileadmin/dok/gesunde-ernaehrung/faq/DGE-FAQ-Ballaststoffe-2021.pdf"
BLS = "https://www.blsdb.de/"

rezept = R("rezept", "Rezept",
    illu("dinkelkaltofen_bild", "Dinkel-Vollkornbrot aus der Kastenform mit Kernen obenauf und aufgerissenem Längsschnitt, daneben eine Scheibe im Anschnitt"),
    tab(["Zutat", "Menge", "Angabe der Vorlage"],
        ["Dinkel-Vollkornmehl", "300 g", ""],
        ["Dinkelmehl", "200 g", "Type 630"],
        ["Wasser", "500 ml", "lauwarm"],
        ["Frische Hefe", "1 Würfel", "[Ergänzung: handelsüblich 42 g]"],
        ["Körner oder Nüsse", "150 g", "z. B. 125 g Sonnenblumenkerne und 25 g Leinsamen"],
        ["Zitronensaft", "2 EL", "frisch gepresst, von ca. ½ Zitrone"],
        ["Salz", "2 TL", "gestrichen"],
        ["Öl", "etwas", "zum Auspinseln der Form (steht nur im Text der Zubereitung)"]),
    hin("**Vorab – so steht es in der Vorlage: Ofen NICHT vorheizen.** Der Teig geht nicht extra, er kommt direkt in den kalten Ofen."),
    illu("dinkelkaltofen_leiste", "Hefe auflösen, helles Mehl mit Salz, Zitrone und Kernen mischen, Vollkornmehl einkneten, in die Form, kalt in den Ofen, auskühlen"),
    tab(["#", "Schritt", "Zeit", "Hinweis [Ergänzung]"],
        ["1", "Lauwarmes Wasser in eine Schüssel geben, die Hefe hineinbröseln und rühren, bis sie sich ganz aufgelöst hat.", "", "Lauwarm heißt handwarm, etwa 30–35 °C. Über 45 °C leidet die Hefe."],
        ["2", "Helles Dinkelmehl, Salz, Zitronensaft und fast alle Körner dazugeben und mit Küchenmaschine oder Handrührgerät gut mischen. Einen Teil der Körner zum Bestreuen zurückbehalten.", "", "Knethaken nehmen. Etwa 2 EL Körner reichen für die Oberfläche."],
        ["3", "Dinkel-Vollkornmehl dazugeben und alles zu einem einheitlichen Teig kneten. Er soll klebrig und nicht zu fest sein.", "", "Nur kneten, bis kein trockenes Mehl mehr zu sehen ist (2–3 Min.). Der Teig ist sehr weich – eher ein zäher Rührteig. Kein Mehl nachgeben."],
        ["4", "Die Form mit Öl auspinseln, den Teig einfüllen und glatt streichen. Die übrigen Körner darauf verteilen.", "", "Kastenform mit etwa 30 cm Länge; die Vorlage nennt im sichtbaren Teil keine Größe. Mit nassem Teigschaber oder Löffel glätten und die Körner leicht andrücken."],
        ["5", "Die Form in den kalten Ofen stellen und 180 °C Umluft (200 °C Ober-/Unterhitze) einschalten. Nach 10 Minuten die Oberfläche mittig der Länge nach einschneiden.", "1 Std. ab Einschalten", "Mittlere oder untere Schiene. Ein scharfes, nasses Messer nehmen und etwa 1 cm tief schneiden – die Form ist dann schon warm."],
        ["6", "Das Brot gut abkühlen lassen, bevor es angeschnitten wird – so lässt es sich besser schneiden.", "", "Nach 5–10 Min. aus der Form nehmen und auf einem Gitter auskühlen lassen, sonst wird der Boden feucht."]),
    hin("**Hinweis der Vorlage zur Form:** Damit sich das Brot gut löst, soll die Form beschichtet sein – sonst mit Backpapier auskleiden."),
    hin("Der Absatz unter dem Rezept beginnt mit „Falls ihr euch nicht sicher seid, ob euer Brot …“ und ist auf dem Bildschirmfoto abgeschnitten ❓. Übliche Garprobe [Ergänzung]: Das Brot klingt hohl, wenn man auf die Unterseite klopft; mit Thermometer gemessen liegt die Kerntemperatur bei etwa 96–98 °C."))

tipps = R("tipps", "Tipps & Varianten",
    abs_("Kerne und Nüsse [Ergänzung]", [
        "Die Vorlage lässt die 150 g offen („Körner oder Nüsse“). Es passen Kürbiskerne, Sesam, Haferflocken, gehackte Walnüsse oder Haselnüsse – einzeln oder gemischt.",
        "Leinsamen und Chiasamen binden viel Wasser. Wer davon deutlich mehr als 25 g nimmt, gibt 1–2 EL Wasser dazu.",
        "Kerne vorher ohne Fett anrösten bringt mehr Aroma."]),
    abs_("Hefe [Ergänzung]", [
        "**Trockenhefe:** 1 Würfel Frischhefe entspricht etwa 2 Päckchen Trockenhefe (je 7 g). Sie wird genauso im lauwarmen Wasser aufgelöst.",
        "**Weniger Hefe:** Ein ganzer Würfel auf 500 g Mehl ist viel; man schmeckt die Hefe leicht heraus. Mit einem halben Würfel braucht der Teig Zeit: in der Form 30–45 Min. an einem warmen Ort gehen lassen, dann wie beschrieben kalt in den Ofen. Das ist eine Abwandlung, nicht die Vorlage."]),
    abs_("Abwandeln [Ergänzung]", [
        "**Säure:** Statt Zitronensaft gehen 2 EL Apfelessig.",
        "**Gewürze:** 1–2 TL Brotgewürz (Kümmel, Fenchel, Koriander) in Schritt 2 zugeben.",
        "**Mehl:** Mit Weizenmehl Type 550 und Weizenvollkornmehl funktioniert das Rezept ebenso; Weizen nimmt etwas weniger Wasser auf, dann mit 450 ml beginnen.",
        "**Kruste:** Eine ofenfeste Schale Wasser auf dem Ofenboden hält die Oberfläche länger elastisch."]),
    abs_("Aufbewahren [Ergänzung]", [
        "Im Brotkasten oder in einem Leinentuch 3–4 Tage. Nicht in den Kühlschrank – dort wird Brot schneller altbacken.",
        "In Scheiben geschnitten einfrieren und einzeln im Toaster auftauen. Mehr: {{s:einfrieren|Einfrieren}}."]),
    tab(["Problem [Ergänzung]", "Ursache", "Abhilfe"],
        ["Brot klebt in der Form", "Form nicht beschichtet oder zu wenig geölt", "Backpapier einlegen, wie die Vorlage empfiehlt"],
        ["Krume feucht und klitschig", "zu früh angeschnitten oder zu kurz gebacken", "ganz auskühlen lassen; beim nächsten Mal 5–10 Min. länger backen"],
        ["Brot fällt in der Mitte ein", "Teig zu weich oder Ofen heizt sehr langsam auf", "20–30 ml weniger Wasser nehmen"],
        ["Oberfläche reißt wild auf", "Einschneiden vergessen oder zu spät", "nach 10 Min. einschneiden, solange die Haut noch weich ist"],
        ["Deutlicher Hefegeschmack", "ganzer Würfel ohne lange Gare", "Variante mit halbem Würfel und Gehzeit probieren"],
        ["Kerne fallen ab", "nur lose aufgestreut", "Oberfläche anfeuchten und Kerne leicht andrücken"]))

chemie = R("chemie", "Warum es klappt",
    abs_("Der kalte Ofen ersetzt die Gehzeit [Ergänzung]", [
        "Üblich ist: Teig gehen lassen, dann in den heißen Ofen. Hier übernimmt das Aufheizen die Gare. Während der Ofen warm wird, durchläuft der Teig den Bereich um 30–40 °C, in dem {{s:hefe|Hefe}} am schnellsten Gas bildet.",
        "Ab etwa 45 °C lässt die Hefe nach, bei rund 60 °C stirbt sie ab. Kurz darauf verkleistert die {{b:staerke|Stärke}} und die Krume wird fest.",
        "Das Zeitfenster ist kurz. Deshalb steht ein ganzer Würfel Hefe im Rezept – mehr Hefezellen schaffen in wenig Zeit genug Gas.",
        "Wie lange das Fenster offen ist, hängt vom Ofen ab: Ein schnell heizender Ofen lässt weniger Zeit zum Aufgehen als ein träger. ❓ Die Stunde Backzeit kann darum je nach Gerät um einige Minuten abweichen."]),
    abs_("Viel Wasser, kaum kneten [Ergänzung]", [
        "500 ml Wasser auf 500 g Mehl sind sehr viel; ein frei geformtes Brot würde zerlaufen. Die Kastenform hält den Teig.",
        "Vollkornmehl und Kerne binden einen Teil des Wassers erst im Ofen. Das Ergebnis ist eine saftige Krume, die lange frisch bleibt.",
        "Dinkel bildet wie Weizen ein Klebernetz aus {{b:gluten|Gluten}}, es gilt in der Backpraxis aber als weicher und empfindlicher gegen langes Kneten. Kurzes Mischen reicht; mehr zu den Getreidearten unter {{g:brot|Getreide & Brot}}."]),
    abs_("Wozu der Zitronensaft? [Ergänzung]", [
        "Die Vorlage begründet den Zitronensaft im sichtbaren Teil nicht.",
        "Aus der Backlehre bekannt: Ascorbinsäure (Vitamin C) wird als Mehlbehandlungsmittel eingesetzt, weil sie den Kleber festigt und Teige standfester macht. Zitronensaft enthält Ascorbinsäure und senkt außerdem den pH-Wert leicht.",
        "❓ Wie groß der Effekt von 2 EL Saft in diesem Teig tatsächlich ist, ist nicht belegt. Im fertigen Brot schmeckt man die Zitrone nicht."]),
    abs_("Einschneiden und Auskühlen [Ergänzung]", [
        "Nach 10 Min. ist die Oberfläche angetrocknet, der Teig dehnt sich aber noch aus. Der Schnitt gibt ihm eine Sollbruchstelle, sonst reißt die Kruste unkontrolliert an der Seite.",
        "Frisch aus dem Ofen ist die Krume noch weich und feucht. Beim Abkühlen verfestigt sich die Stärke und überschüssiger Dampf entweicht – erst dann lassen sich saubere Scheiben schneiden."]))

einordnung = R("einordnung", "Was drin steckt",
    txt("Die Bildschirmfotos enthalten keine Nährwert- oder Gesundheitsangaben. Die Werte hier sind ein eigener Überschlag aus den Zutaten [Ergänzung] mit Daten des Bundeslebensmittelschlüssels (BLS 4.0) – keine Laboranalyse. Gerechnet mit 125 g Sonnenblumenkernen und 25 g Leinsamen wie im Beispiel der Vorlage und einem Würfel Hefe von 42 g. Annahme fürs fertige Brot: rund 1.075 g (Teig etwa 1.220 g, abzüglich etwa 12 % Backverlust), das sind gut 20 Scheiben zu je 50 g."),
    {"typ": "balken", "titel": "📊 Woher die Energie kommt – ganzes Brot, in kcal", "einheit": "kcal", "dez": 0,
     "zeilen": [["Dinkel-Vollkornmehl, 300 g", 1005], ["Sonnenblumenkerne, 125 g", 705], ["Dinkelmehl Type 630, 200 g", 704],
                ["Leinsamen, 25 g", 118], ["Frischhefe, 42 g", 54], ["Zitronensaft, 2 EL", 6]],
     "quelle": "Eigener Überschlag nach [Max Rubner-Institut: Bundeslebensmittelschlüssel (BLS) 4.0](" + BLS + "), CC BY 4.0, Werte ausgewählt und gerundet",
     "hinweis": "Zusammen rund 2.590 kcal. Die 150 g Kerne liefern fast ein Drittel der Energie und den größten Teil des Fetts."},
    tab(["Überschlag", "je 100 g Brot", "je Scheibe (50 g)"],
        ["Energie", "ca. 240 kcal", "ca. 120 kcal"],
        ["Eiweiß", "ca. 10 g", "ca. 5 g"],
        ["Fett", "ca. 7 g", "ca. 3,5 g"],
        ["Kohlenhydrate", "ca. 31 g", "ca. 15 g"],
        ["Ballaststoffe", "ca. 5,5 g", "ca. 2,7 g"],
        ["Magnesium", "ca. 83 mg", "ca. 42 mg"],
        ["Eisen", "ca. 2,1 mg", "ca. 1,1 mg"]),
    abs_("Einordnung [Ergänzung]", [
        "**Ballaststoffe:** Die DGE nennt für Erwachsene mindestens 30 g am Tag ([DGE, Fragen und Antworten zu Ballaststoffen](" + DGE + ")). Vier Scheiben liefern rund 11 g, also gut ein Drittel.",
        "**Vollkornanteil:** 300 von 500 g Mehl sind Vollkorn. Von den knapp 59 g Ballaststoffen im ganzen Brot stammen rund 30 g aus dem Vollkornmehl und 13 g aus den Kernen.",
        "**Magnesium und Eisen:** Fast die Hälfte des Magnesiums kommt aus den Sonnenblumenkernen. Vollkorn und Samen enthalten zugleich {{b:phytinsaeure|Phytinsäure}}, die einen Teil der Mineralstoffe bindet; bei der kurzen Teigführung ohne Gehzeit wird davon wenig abgebaut. ❓ Wie viel der Körper aus diesem Brot tatsächlich aufnimmt, lässt sich aus den Zutaten nicht ablesen.",
        "**Fett:** Es stammt fast ganz aus den Kernen und ist überwiegend ungesättigt; Leinsamen bringen {{b:omega3|Omega-3-Fettsäuren}} mit.",
        "**Salz:** 2 gestrichene TL sind etwa 10–12 g, also rund 1 g je 100 g Brot."]),
    hin("**Gut zu wissen:** Dinkel ist eine Weizenart und enthält Gluten – das Brot ist bei Zöliakie nicht geeignet. Bei Verdacht auf Unverträglichkeit ärztlich abklären lassen, bevor man Getreide weglässt."))

quellen = R("quellen", "Quellen",
    q(["cuisini-blog.de: Rezept nach drei Bildschirmfotos des Nutzers vom 02.12.2026 (Zutaten und fünf Zubereitungsschritte); Titel und Adresse der Rezeptseite sind auf den Fotos nicht zu sehen, die Originalseite wurde nicht aufgerufen", "https://www.cuisini-blog.de/"],
      ["Max Rubner-Institut (2025): Bundeslebensmittelschlüssel (BLS) 4.0, CC BY 4.0 – Nährwerte der Zutaten, ausgewählt und gerundet", BLS],
      ["DGE: Ausgewählte Fragen und Antworten zu Ballaststoffen (2021)", DGE]),
    txt("Zutaten, Mengen, Temperaturen und Zeiten stammen aus den Bildschirmfotos des Nutzers; die Arbeitsschritte sind neu formuliert. Der Titel „Dinkelbrot mit Kernen aus dem kalten Ofen“ ist ein eigener Arbeitstitel [Ergänzung] – die Vorlage spricht im Text von „Dinkelbrot“ und „Vollkornbrot“. Mit [Ergänzung] Markiertes – Hinweise zu den Schritten, Varianten, Problemtabelle, Backchemie und der Nährwert-Überschlag – stammt aus allgemeinem Backwissen und den genannten Quellen. Verwandte Rezepte: „Gesundes Dinkel-Vollkornbrot mit Saaten“ (R-05, ebenfalls aus dem kalten Ofen, aber nur mit Vollkornmehl, Trockenhefe und Apfelessig) und „Roggen-Vollkornbrot mit Kernen“ (R-22)."))

e = {"id": "dinkelkaltofen", "nr": "R-24", "titel": "Dinkelbrot mit Kernen aus dem kalten Ofen",
    "illu": "dinkelkaltofen_bild", "fotos": [],
    "text": "Schnelles Kastenbrot aus Dinkel-Vollkornmehl und hellem Dinkelmehl mit Sonnenblumenkernen und Leinsamen. Ohne Gehzeit: Der Teig kommt direkt in den kalten Ofen und geht beim Aufheizen.",
    "stichworte": ["Dinkelbrot", "Dinkel", "Vollkornbrot", "Dinkel-Vollkornmehl", "Dinkelmehl 630", "Brot", "Kastenbrot", "Hefebrot", "Hefe", "ohne Gehzeit", "ohne Vorheizen", "kalter Ofen", "Sonnenblumenkerne", "Leinsamen", "Körnerbrot", "Zitronensaft", "schnelles Brot", "Cuisini", "vegan", "backen"],
    "pflanzen": [],
    "kurz": "Ofen nicht vorheizen. 1 Würfel Hefe in 500 ml lauwarmem Wasser auflösen. 200 g Dinkelmehl Type 630, 2 TL Salz, 2 EL Zitronensaft und fast alle der 150 g Kerne untermischen, dann 300 g Dinkel-Vollkornmehl einkneten – der Teig bleibt klebrig. In die geölte Kastenform füllen, glatt streichen, restliche Kerne darauf. In den kalten Ofen, 180 °C Umluft (200 °C Ober-/Unterhitze), 1 Stunde; nach 10 Min. längs einschneiden. Gut auskühlen lassen.",
    "steckbrief": [
        ["Menge", "1 Kastenbrot [Ergänzung: rund 1,1 kg, gut 20 Scheiben]"],
        ["Gesamtzeit", "[Ergänzung] rund 1¼ Std.: ca. 10–15 Min. Teig + 1 Std. Backen, dazu Auskühlen"],
        ["Backen", "180 °C Umluft oder 200 °C Ober-/Unterhitze, 1 Std., OHNE Vorheizen"],
        ["Gehzeit", "keine – der Teig geht beim Aufheizen des Ofens"],
        ["Art", "Hefebrot, vegan"],
        ["Geräte", "Schüssel, Küchenmaschine oder Handrührgerät mit Knethaken, Kastenform (beschichtet oder mit Backpapier), Pinsel, scharfes Messer"],
        ["Aufbewahrung", "[Ergänzung] im Brotkasten 3–4 Tage, in Scheiben einfrierbar"],
        ["Quelle", "cuisini-blog.de (Bildschirmfotos des Nutzers)"]],
    "reiter": [rezept, tipps, chemie, einordnung, quellen]}
json.dump(e, open('/home/claude/scratch/dvk/dinkelkaltofen.json', 'w'), ensure_ascii=False)
print('ok')
