"""R-26 Grünkernbratlinge – nach Toms Stichworten vom 20.12.2026 (200 g Grünkernschrot, 300 ml Gemüsebrühe, kalt werden lassen, 1 Ei, 1 EL Quark), Rest recherchiert und als [Ergänzung] markiert.
Aufruf aus dem Repo-Hauptordner: python3 werkzeug/zeichnung_einbauen.py werkzeug/z_gruenkernbratlinge.js (einmal), dann python3 werkzeug/gen/rezepte/gen_gruenkernbratlinge.py && python3 werkzeug/einbauen.py rezepte /home/claude/scratch/gk/gruenkernbratlinge.json"""
import json, sys
sys.path.insert(0, 'werkzeug')
from bausteine import *
L = lambda t, u: "[%s](%s)" % (t, u)
REWE = "https://www.rewe.de/rezepte/gruenkern-wirsing-bratlinge/"
KG = "https://www.kuechengoetter.de/rezepte/download/Schnelle-Grunkernpuffer-mit-Dip-45442.pdf"
SDS = "https://www.schmeck-den-sueden.de/rezept/badische-grunkernbratlinge/?pdf=1"
KG2 = "https://www.kuechengoetter.de/rezepte/download/Grundrezept-Getreide-Puffer-7198.pdf"
LECKER = "https://www.lecker.de/gruenkernbratlinge-das-beste-rezept-76724.html"

rezept = R("rezept", "Rezept",
    illu("gruenkernbratlinge_bild", "Pfanne mit vier goldbraunen Grünkernbratlingen, daneben ein Schälchen Kräuterquark"),
    dict(tab(["Zutat", "Menge", "Herkunft"],
        ["Grünkernschrot", "200 g", "Toms Notiz"],
        ["Gemüsebrühe", "300 ml", "Toms Notiz"],
        ["Ei", "1", "Toms Notiz"],
        ["Quark", "1 EL", "Toms Notiz"],
        ["Zwiebel, fein gewürfelt", "1 kleine", "[Ergänzung]"],
        ["Petersilie, gehackt", "2 EL", "[Ergänzung]"],
        ["Senf", "1 TL", "[Ergänzung]"],
        ["Majoran, getrocknet", "½ TL", "[Ergänzung]"],
        ["Salz, Pfeffer", "nach Geschmack", "[Ergänzung] – Brühe ist schon salzig"],
        ["Semmelbrösel oder Haferflocken", "1–3 EL, nur bei Bedarf", "[Ergänzung] – falls die Masse zu weich ist"],
        ["Öl zum Braten", "3–4 EL", "[Ergänzung]"]), schmal=True),
    illu("gruenkernbratlinge_leiste", "Brühe aufkochen, Grünkernschrot einrühren und quellen lassen, ganz abkühlen, Ei, Quark und Gewürze unterkneten, Bratlinge formen, braten"),
    tab(["#", "Schritt", "Zeit", "Hinweis [Ergänzung]"],
        ["1", "Gemüsebrühe in einem Topf aufkochen.", "", "Topf mit Deckel nehmen."],
        ["2", "Grünkernschrot einrühren, einmal aufkochen, Hitze ganz herunterschalten und zugedeckt quellen lassen, bis die Brühe aufgesogen ist.", "10–15 Min.", "Zwischendurch einmal umrühren, damit nichts ansetzt. Die Masse ist danach dick und körnig."],
        ["3", "Die Masse ganz kalt werden lassen.", "ca. 30 Min.", "In eine Schüssel umfüllen und flach verteilen, dann geht es schneller. Warm würde das Ei stocken und die Masse klebrig bleiben."],
        ["4", "Ei, Quark, Zwiebel, Petersilie, Senf und Majoran untermischen, mit Salz und Pfeffer abschmecken.", "", "Mit den Händen kneten. Hält die Masse beim Formen nicht, 1–2 EL Semmelbrösel oder Haferflocken dazugeben und 10 Min. ziehen lassen."],
        ["5", "Mit feuchten Händen etwa 8 flache Bratlinge formen.", "", "Etwa 1,5 cm dick – dünner werden sie knuspriger und garen gleichmäßiger."],
        ["6", "Öl in einer Pfanne erhitzen und die Bratlinge bei mittlerer Hitze goldbraun braten.", "3–4 Min. je Seite", "Erst wenden, wenn die Unterseite eine feste Kruste hat – sonst zerfallen sie. Auf Küchenpapier abtropfen lassen."]),
    hin("**Aus Toms Notiz:** 200 g Grünkernschrot · 300 ml Gemüsebrühe · kalt werden lassen · 1 Ei und 1 EL Quark. Alles andere ist ergänzt – nach üblichen Rezepten für Grünkernbratlinge (siehe Reiter „Quellen“)."))

vergleich = tab(["Rezept [Ergänzung]", "Schrot : Brühe", "Bindung"],
    ["Toms Notiz", "200 g : 300 ml", "1 Ei, 1 EL Quark"],
    ["„Schnelle Grünkernpuffer“ (Küchengötter)", "200 g : 300 ml, 5 Min. quellen", "2 Eier, 2 EL Semmelbrösel"],
    ["Grünkern-Wirsing-Bratlinge (REWE)", "200 g : 400 ml, ca. 20 Min.", "Eier, Paniermehl, Parmesan"],
    ["Badische Grünkernbratlinge (Schmeck den Süden)", "200 g : 200 ml, 1 Std. quellen", "laut Rezeptauszug nicht sichtbar ❓"],
    ["Grundrezept Getreide-Puffer (Küchengötter)", "100 g : 300 ml", "1 Ei, Käse, Haferflocken"])
tipps = R("tipps", "Tipps & Varianten",
    abs_("Das Verhältnis passt [Ergänzung]", [
        "Mit 300 ml auf 200 g liegt Toms Notiz in der Mitte üblicher Rezepte (200 bis 400 ml Brühe auf 200 g Schrot). Wenig Brühe gibt eine festere Masse, die sich gut formen lässt; mehr Brühe macht saftiger, braucht dann aber oft Semmelbrösel zum Binden.",
        "Fein geschroteter Grünkern nimmt mehr Flüssigkeit auf als grober. Bleibt nach dem Quellen Brühe übrig, offen ein paar Minuten weiterköcheln."]),
    dict(vergleich, stapel=True),
    abs_("Abwandeln [Ergänzung]", [
        "**Gemüse:** 1 fein geriebene Möhre oder ein Stück Zucchini (gut ausgedrückt) untermischen.",
        "**Käse:** 30–50 g geriebener Bergkäse oder Parmesan macht würziger und bindet mit.",
        "**Vegan:** Ei durch 1 EL Leinsamen (geschrotet) mit 3 EL Wasser ersetzen, Quark durch Sojajoghurt; dann eher 2–3 EL Semmelbrösel dazu.",
        "**Dazu:** Kräuterquark, Joghurt-Dip, Kartoffelsalat (Rezept R-18) oder Salat; kalt auch aufs Brot."]),
    abs_("Vorbereiten und Aufbewahren [Ergänzung]", [
        "Die gequollene Masse hält zugedeckt im Kühlschrank 1–2 Tage – praktisch, weil sie ohnehin kalt sein muss.",
        "Gebratene Bratlinge halten im Kühlschrank 2–3 Tage und lassen sich einfrieren; in der Pfanne oder im Ofen aufwärmen."]),
    tab(["Problem [Ergänzung]", "Ursache", "Abhilfe"],
        ["Bratlinge zerfallen", "Masse zu warm oder zu feucht, zu früh gewendet", "ganz abkühlen lassen, 1–2 EL Semmelbrösel dazu, erst bei fester Kruste wenden"],
        ["Masse klebt an den Händen", "Hände trocken", "Hände anfeuchten"],
        ["Außen dunkel, innen weich", "Hitze zu hoch", "mittlere Hitze, Bratlinge flacher formen"],
        ["Fad im Geschmack", "Schrot nimmt viel Würze auf", "kräftiger abschmecken, Senf, Majoran oder geröstete Zwiebeln dazu"]))

chemie = R("chemie", "Warum es klappt",
    abs_("Was Grünkern ist [Ergänzung]", [
        "Grünkern ist {{g:brot|Dinkel}}, der halbreif („milchreif“) geerntet und anschließend gedarrt, also über Hitze getrocknet wird. Das Darren gibt ihm sein nussiges, leicht rauchiges Aroma.",
        "Traditionell kommt Grünkern aus Nordbaden und dem fränkischen Bauland – entstanden, als man in nassen Jahren das Getreide vor der Reife ernten musste."]),
    abs_("Quellen und Abkühlen [Ergänzung]", [
        "Beim Kochen nimmt die {{b:staerke|Stärke}} im Schrot Wasser auf und verkleistert – die körnige Masse wird bindig.",
        "Beim Abkühlen wird die Stärke fester (Fachwort: Retrogradation). Deshalb lässt sich kalte Masse viel besser formen als warme. Außerdem würde das Ei in warmer Masse schon vor dem Braten stocken."]),
    abs_("Ei und Quark binden [Ergänzung]", [
        "Das Eiweiß im Ei gerinnt beim Braten ab etwa 60–70 °C und hält die Körner zusammen wie ein Netz.",
        "Der Quark macht die Bratlinge saftiger und bringt eine leichte Säure, die den Grünkern-Geschmack hebt.",
        "Die braune Kruste entsteht durch die Maillard-Reaktion: Eiweiß und Zucker reagieren in der heißen Pfanne zu Röst- und Aromastoffen."]),
    hin("**Gut zu wissen:** Grünkern ist Dinkel und enthält {{b:gluten|Gluten}} – bei Zöliakie nicht geeignet."))

quellen = R("quellen", "Quellen",
    q(["Toms Notiz vom 20.12.2026: 200 g Grünkernschrot, 300 ml Gemüsebrühe, kalt werden lassen, 1 Ei, 1 EL Quark", ""],
      ["Küchengötter: Schnelle Grünkernpuffer mit Dip (gleiches Verhältnis 200 g : 300 ml)", KG],
      ["REWE: Grünkern-Wirsing-Bratlinge", REWE],
      ["Schmeck den Süden: Badische Grünkernbratlinge", SDS],
      ["Küchengötter: Grundrezept Getreide-Puffer", KG2],
      ["lecker.de: Grünkernbratlinge (Brühe köcheln, dann komplett abkühlen lassen)", LECKER]),
    txt("Mengen von Grünkernschrot, Brühe, Ei und Quark und der Schritt „kalt werden lassen“ stammen aus Toms Notiz. Gewürze, Zeiten und Tipps sind nach den verlinkten Rezepten ergänzt und als [Ergänzung] markiert; die Rezeptseiten wurden nur in Suchauszügen gelesen."))

e = {"id": "gruenkernbratlinge", "nr": "R-26", "titel": "Grünkernbratlinge",
    "illu": "gruenkernbratlinge_bild", "fotos": [],
    "text": "Vegetarische Bratlinge aus Grünkernschrot, in Gemüsebrühe gequollen, mit Ei und Quark gebunden und goldbraun gebraten.",
    "stichworte": ["Grünkern", "Grünkernschrot", "Grünkernbratlinge", "Grünkernfrikadellen", "Bratlinge", "Getreidebratlinge", "Puffer", "vegetarisch", "Dinkel", "Gemüsebrühe", "Quark", "Frikadellen ohne Fleisch"],
    "pflanzen": [],
    "kurz": "300 ml Gemüsebrühe aufkochen, 200 g Grünkernschrot einrühren und zugedeckt 10–15 Min. quellen lassen. Ganz kalt werden lassen. 1 Ei, 1 EL Quark, Zwiebel, Petersilie, Senf und Majoran unterkneten, abschmecken. 8 flache Bratlinge formen und in Öl bei mittlerer Hitze je Seite 3–4 Min. goldbraun braten.",
    "steckbrief": [
        ["Menge", "[Ergänzung] ca. 8 Bratlinge, 2–3 Portionen"],
        ["Gesamtzeit", "[Ergänzung] ca. 1 Std.: 15 Min. Quellen, 30 Min. Abkühlen, 15 Min. Formen und Braten"],
        ["Art", "vegetarisch"],
        ["Geräte", "Topf mit Deckel, Schüssel, Pfanne"],
        ["Quelle", "Toms Notiz, ergänzt nach üblichen Rezepten"]],
    "reiter": [rezept, tipps, chemie, quellen]}
json.dump(e, open('/home/claude/scratch/gk/gruenkernbratlinge.json', 'w'), ensure_ascii=False)
print('ok')
