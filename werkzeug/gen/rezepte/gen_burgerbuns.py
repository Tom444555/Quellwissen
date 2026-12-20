"""R-27 Burger Buns und Burgersoße – nach Bildschirmfotos von Tom (20.12.2026): Buns von brigitte.de, Soße von emmasrezeptbuch.de.
Aufruf: python3 werkzeug/zeichnung_einbauen.py werkzeug/z_burgerbuns.js (einmal), dann python3 werkzeug/gen/rezepte/gen_burgerbuns.py && python3 werkzeug/einbauen.py rezepte /home/claude/scratch/bb/burgerbuns.json"""
import json, sys
sys.path.insert(0, 'werkzeug')
from bausteine import *

buns = R("rezept", "Burger Buns",
    illu("burgerbuns_bild", "Drei goldbraune Burger-Brötchen mit Sesam auf einem Brett, daneben ein Schälchen Burgersoße"),
    dict(tab(["Zutat", "Menge", "Hinweis"],
        ["Milch", "280 ml", ""], ["Butter", "60 g", ""], ["Hefe", "20 g", "frisch [Ergänzung: ½ Würfel; oder 7 g Trockenhefe]"],
        ["Zucker", "1 TL", ""], ["Mehl Type 550", "500 g", ""], ["Ei", "1", "Bio-Ei"], ["Salz", "1 TL", ""],
        ["Öl", "zum Bearbeiten", "für die Schüssel"], ["Mehl", "zum Bearbeiten", ""], ["Milch", "3 EL", "zum Bestreichen"], ["Sesam", "zum Bestreuen", ""]), schmal=True),
    illu("burgerbuns_leiste", "Milch und Butter erwärmen, Hefe lösen und mit Mehl kneten, Ei und Salz dazu, gehen lassen, acht Kugeln formen, bestreichen und backen, auskühlen"),
    tab(["#", "Schritt", "Zeit", "Hinweis [Ergänzung]"],
        ["1", "Milch und Butter in einem kleinen Topf auf kleinster Stufe erwärmen, bis die Butter eben geschmolzen ist; vom Herd ziehen.", "", "Nur lauwarm, etwa Körpertemperatur – über ca. 45 °C leidet die Hefe."],
        ["2", "Hefe und Zucker in der warmen Milch auflösen. Mehl in eine Rührschüssel geben, die Hefemilch dazugießen und mit den Knethaken kneten.", "ca. 2 Min.", ""],
        ["3", "Ei und Salz zugeben und zu einem glatten Teig verkneten. Zur Kugel formen, in eine geölte Schüssel legen, mit etwas Mehl bestäuben, abdecken (Folie oder feuchtes Tuch) und warm gehen lassen.", "2 Min. + 30 Min.", "Der Teig sollte sichtbar größer werden; in kühler Küche eher 45–60 Min."],
        ["4", "Teig auf wenig Mehl nochmals durchkneten, in 8 Portionen teilen und zu Kugeln formen. Mit Abstand auf ein Blech mit Backpapier setzen, etwas flach drücken und zugedeckt noch einmal gehen lassen.", "30 Min.", "Je Kugel rund 115 g. Glatt formen: Teig unter der hohlen Hand auf der Arbeitsfläche kreisen lassen."],
        ["5", "Backofen vorheizen: 200 °C Ober-/Unterhitze, 180 °C Umluft oder Gas Stufe 4.", "", "Während der zweiten Gehzeit vorheizen."],
        ["6", "Brötchen dünn mit Milch bestreichen, mit Sesam bestreuen und auf mittlerer Schiene goldbraun backen. Auf einem Kuchengitter abkühlen lassen.", "ca. 25 Min.", "Für glänzendere Buns Eigelb mit etwas Milch verquirlen statt nur Milch."]),
    hin("**Laut Vorlage:** fertig in 1 Stunde, einfach, gut vorzubereiten; je Brötchen 315 kcal, 47 g Kohlenhydrate, 9 g Eiweiß, 10 g Fett. Der Tipp der Vorlage beginnt mit „problemlos einfrieren“ und ist danach abgeschnitten ❓. [Ergänzung] Mit beiden Gehzeiten und dem Backen sind es eher 1½ Stunden."))

sosse = R("sosse", "Burgersoße",
    txt("„Secret Burger Sauce“ nach einer Rezeptseite (emmasrezeptbuch.de). Auf dem Bildschirmfoto stehen nur die Zutaten; die Zubereitung ist ergänzt."),
    dict(tab(["Zutat", "Menge", "Hinweis"],
        ["Mayonnaise", "250 ml", "hochwertig"], ["Ketchup", "60 ml", ""], ["Dijon-Senf", "30 ml", "[Ergänzung: etwa 2 EL]"],
        ["Essiggurken (Dill)", "2 EL", "fein gehackt"], ["Apfelessig", "1 EL", ""], ["Paprikapulver, geräuchert", "1 TL", ""],
        ["Knoblauchpulver", "½ TL", ""], ["Cayennepfeffer", "¼ TL", "optional"], ["Zucker", "1 Prise", "oder Agavendicksaft"],
        ["Worcestershire-Sauce", "1 Spritzer", "vegan"]), schmal=True),
    illu("burgersosse_leiste", "Mayonnaise, Ketchup und Senf verrühren, Gurken, Essig und Gewürze dazugeben, abgedeckt ziehen lassen"),
    tab(["#", "Schritt [Ergänzung]", "Zeit"],
        ["1", "Mayonnaise, Ketchup und Senf in einer Schüssel glatt rühren.", ""],
        ["2", "Gurken, Essig, Paprika, Knoblauch, nach Belieben Cayenne, Zucker und Worcestershire-Sauce unterrühren; abschmecken.", ""],
        ["3", "Abgedeckt im Kühlschrank ziehen lassen, damit sich die Gewürze verbinden.", "mind. 30 Min."]),
    abs_("Gut zu wissen [Ergänzung]", [
        "Ergibt gut 350 ml – reichlich für 8 Burger; der Rest hält im verschlossenen Glas im Kühlschrank einige Tage (Haltbarkeit der Mayonnaise beachten).",
        "**Vegan?** Die Worcestershire-Sauce ist vegan angegeben (die klassische enthält Sardellen), die Mayonnaise aber nicht – für eine vegane Soße vegane Mayonnaise nehmen.",
        "Weniger Kalorien: die Hälfte der Mayonnaise durch Joghurt ersetzen."]))

tipps = R("tipps", "Tipps & Chemie",
    abs_("Burger zusammenbauen [Ergänzung]", [
        "Buns aufschneiden und die Schnittflächen kurz in der Pfanne oder auf dem Rost anrösten – so weichen sie nicht durch.",
        "Soße auf beide Hälften, unten Salat als Sperre gegen Fleischsaft."]),
    abs_("Warum die Buns so weich werden [Ergänzung]", [
        "Milch, Butter und Ei machen einen „angereicherten“ Teig: Fett legt sich um das Klebernetz aus {{b:gluten|Gluten}} und hält die Krume zart und weich, der Milchzucker bräunt die Kruste.",
        "Die {{s:hefe|Hefe}} arbeitet am besten bei 30–35 °C; deshalb Milch nur lauwarm, und warm gehen lassen.",
        "Das Bestreichen mit Milch lässt die Oberfläche gleichmäßig bräunen (Maillard-Reaktion) und den Sesam haften."]),
    abs_("Aufbewahren [Ergänzung]", [
        "Am Backtag am besten; in einem Beutel 1–2 Tage. Laut Vorlage lassen sie sich problemlos einfrieren – aufgetaut kurz im Ofen aufbacken."]))

quellen = R("quellen", "Quellen",
    q(["BRIGITTE.de: „Burger Buns selber machen“ (Bildschirmfotos des Nutzers vom 20.12.2026: Zutaten für 8 Stück, Zubereitung, Nährwerte; Foto der Seite: Ekaterina Smirnova/Shutterstock, hier nicht übernommen)", "https://www.brigitte.de/"],
      ["emmasrezeptbuch.de: „Secret Burger Sauce Rezept“ (Bildschirmfoto des Nutzers vom 20.12.2026: nur Zutaten)", "https://emmasrezeptbuch.de/"]),
    txt("Zutaten, Mengen, Zeiten und Temperaturen stammen aus den Bildschirmfotos; die Schritte sind neu formuliert. Ergänzungen sind markiert; genaue Adressen der Rezeptseiten nicht sichtbar ❓."))

e = {"id": "burgerbuns", "nr": "R-27", "titel": "Burger Buns und Burgersoße",
    "illu": "burgerbuns_bild", "fotos": [],
    "text": "Weiche Hamburgerbrötchen aus Hefeteig mit Milch, Butter und Ei, mit Sesam bestreut – dazu eine würzige Burgersoße aus Mayonnaise, Ketchup, Senf und Gurken.",
    "stichworte": ["Burger", "Burger Buns", "Hamburgerbrötchen", "Brötchen", "Hefeteig", "Sesam", "Burgersoße", "Burgersauce", "Secret Sauce", "Mayonnaise", "Ketchup", "Dijon-Senf", "Essiggurken", "geräuchertes Paprikapulver"],
    "pflanzen": [],
    "kurz": "Buns: 280 ml Milch mit 60 g Butter lauwarm erwärmen, 20 g Hefe und 1 TL Zucker darin lösen, mit 500 g Mehl (550) 2 Min. kneten, Ei und 1 TL Salz 2 Min. unterkneten. 30 Min. gehen lassen, 8 Kugeln formen, flach drücken, nochmals 30 Min. gehen lassen. Mit Milch bestreichen, Sesam drauf, bei 180 °C Umluft ca. 25 Min. backen. Soße: 250 ml Mayonnaise, 60 ml Ketchup, 30 ml Dijon-Senf, 2 EL gehackte Gurken, 1 EL Apfelessig, Paprika, Knoblauch, Cayenne, Zucker, Worcestershire verrühren und kalt ziehen lassen.",
    "steckbrief": [
        ["Menge", "8 Burger Buns; Soße für etwa 8 Burger [Ergänzung]"],
        ["Zeit", "laut Vorlage 1 Std.; [Ergänzung] mit beiden Gehzeiten eher 1½ Std."],
        ["Backen", "200 °C Ober-/Unterhitze, 180 °C Umluft, Gas Stufe 4; ca. 25 Min., vorgeheizt"],
        ["Nährwert je Bun", "315 kcal, 47 g Kohlenhydrate, 9 g Eiweiß, 10 g Fett (laut Vorlage)"],
        ["Art", "Hefeteig, vegetarisch"],
        ["Quelle", "BRIGITTE.de und emmasrezeptbuch.de (Bildschirmfotos des Nutzers)"]],
    "reiter": [buns, sosse, tipps, quellen]}
json.dump(e, open('/home/claude/scratch/bb/burgerbuns.json', 'w'), ensure_ascii=False)
print('ok')
