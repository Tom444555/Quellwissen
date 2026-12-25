"""R-28 Gurken-Kartoffel-Salat mit Ofenkartoffeln – Zutaten (24.12.2026) und Zubereitung (25.12.2026) nach zwei Bildschirmfotos von Tom; eigene Hinweise als [Ergänzung] markiert.
Aufruf aus dem Repo-Hauptordner: python3 werkzeug/zeichnung_einbauen.py werkzeug/z_ofengurkensalat.js (einmal), dann python3 werkzeug/gen/rezepte/gen_ofengurkensalat.py && python3 werkzeug/einbauen.py rezepte /home/claude/scratch/gks/ofengurkensalat.json"""
import json, sys
sys.path.insert(0, 'werkzeug')
from bausteine import *
MC = "https://www.madamecuisine.de/backkartoffel-salat-mit-gurke-feta/"
LE = "https://www.lecker.de/kartoffelsalat-aus-dem-ofen-74831.html"
RE = "https://www.rewe.de/rezepte/knusper-kartoffelsalat/"
SC = "https://www.lecker.de/cremiger-kartoffelsalat-mit-apfel-gurken-salsa-72998.html"
LI = "https://www.lidl-kochen.de/print/roestkartoffel-salat-mit-pfifferlingen-312062"
SS = "https://www.lecker.de/kartoffel-gurken-salat-mit-saure-sahne-sosse-69777.html"
SW = "https://www.lecker.de/schwedischer-kartoffelsalat-131428.html"
AG = "https://www.ages.at/themen/rueckstaende-kontaminanten/acrylamid/massnahmen/"
BF = "https://mobil.bfr.bund.de/cm/343/bfr-meal-studie-hohe-acrylamidgehalte-in-gemuesechips-nachgewiesen.pdf"

rezept = R("rezept", "Rezept",
    illu("ofengurkensalat_bild", "Schüssel mit goldbraunen Kartoffelwürfeln, Gurke, roter Zwiebel und Dill, daneben eine halbe Zitrone"),
    dict(tab(["Zutat", "Menge laut Bild"],
        ["Kartoffeln", "600 g"],
        ["Salatgurke", "1"],
        ["Rote Zwiebel", "½"],
        ["Knoblauch", "1 Zehe"],
        ["Saure Sahne", "200 g"],
        ["Mayo oder leichte Salatcreme", "100 g"],
        ["Zitronensaft", "30 ml ([Ergänzung] ca. 2 EL)"],
        ["Dill, frisch", "4–5 Zweige"],
        ["Weitere Kräuter, z. B. Petersilie und Schnittlauch (TK)", "je 1 EL, optional"],
        ["Salz und Pfeffer", "ohne Mengenangabe"],
        ["Öl", "1 EL"]), schmal=True),
    illu("ofengurkensalat_leiste", "Kartoffeln klein würfeln, bei 220 °C knusprig backen, Dressing verrühren, Gurke entkernen und würfeln, Zwiebel hacken und Knoblauch pressen, alles mischen"),
    dict(tab(["#", "Schritt", "Zeit", "Hinweis [Ergänzung]"],
        ["1", "Den Ofen auf 220 °C Ober-/Unterhitze vorheizen.", "", "Blech mit Backpapier auslegen."],
        ["2", "Die Kartoffeln in kleine Würfel schneiden, salzen und mit dem Öl vermengen.", "", "Etwa 1,5–2 cm, möglichst gleich groß. Vorher abtrocknen, dann werden sie knuspriger."],
        ["3", "In den Ofen geben, bis sie knusprig sind.", "35–40 Min.", "In einer Lage verteilen, nach der Hälfte der Zeit wenden und ab etwa 30 Min. nachsehen."],
        ["4", "Fürs Dressing saure Sahne, Mayo (oder leichte Salatcreme), Zitronensaft und Kräuter mit Salz und Pfeffer vermengen.", "", "Mit Salz sparsam sein: Kartoffeln und Mayo sind schon gesalzen."],
        ["5", "Die Gurke entkernen und in kleine Würfel schneiden, die Zwiebel fein hacken, den Knoblauch pressen.", "", "Längs halbieren, dann lassen sich die Kerne mit einem Löffel herausschaben."],
        ["6", "Alles mit dem Dressing vermischen.", "", "Die Kartoffeln erst kurz vor dem Essen dazugeben, wenn sie nicht mehr dampfen – oder neben die Gurkencreme legen. So bleiben sie knusprig."]), stapel=True),
    hin("**Herkunft:** Zutaten, Mengen und Zubereitung stammen von zwei Bildschirmfotos (24. und 25.12.2026). Die Spalte „Hinweis“ ist [Ergänzung]. Am 25.12.2026 hat Tom das Rezept nachgekocht: Zeichnungen und seine Würzung stehen im Reiter „Nachgekocht“."))

F = lambda n, t, x: {"id": "ofengurkensalat_s%d" % n, "titel": t, "text": x}
koch = R("nachgekocht", "Nachgekocht",
    txt("Am 25.12.2026 hat Tom das Rezept gekocht und die Kartoffeln kräftiger gewürzt als die Vorlage. Sein Urteil: „hat sehr gut geschmeckt“. Die Zeichnungen sind nach seinen Fotos entstanden. Zum Vergrößern antippen."),
    {"typ": "bildschritte", "eintraege": [
        F(1, "Kartoffeln und Gurke würfeln", "Kartoffeln und Gurke sind geschält und klein gewürfelt."),
        F(2, "Gurke entkernen", "So viel weiches, wässriges Inneres kommt heraus. Es bleibt draußen, damit das Dressing nicht dünn wird."),
        F(3, "Öl über die Kartoffeln geben", "Die Würfel liegen in einer Dose mit Deckel."),
        F(4, "Gewürze bereitstellen", "Paprika edelsüß, Curry, granulierter Knoblauch und Kräutersalz. Die Mengen stehen unten."),
        F(5, "Kartoffeln würzen", "Alles mischen, bis jeder Würfel rundum gefärbt ist. [Ergänzung] In der geschlossenen Dose geht das gut durch Schütteln."),
        F(6, "Backen", "Auf Backpapier im Ofen. 220 °C Ober-/Unterhitze, 35–40 Min., wie in der Vorlage."),
        F(7, "Frische Kräuter", "Je ein Bund Dill und glatte Petersilie statt TK-Kräutern. Wie viel davon hineinkam, ist nicht notiert ❓."),
        F(8, "Kräuter hacken", "Dill fein, Petersilie etwas gröber."),
        F(9, "Kräuter ins Dressing geben", "Deutlich mehr Kräuter als in der Vorlage – das Dressing wird davon grün."),
        F(10, "Alles mischen", "Fertig: Kartoffeln, Gurke und rote Zwiebel im Kräuterdressing.")]},
    dict(tab(["Was", "Vorlage", "Toms Version"],
        ["Kartoffeln würzen", "nur Salz", "1 TL Paprika edelsüß, ½ TL Curry, ½ TL granulierter Knoblauch, ½–1 TL Kräutersalz"],
        ["Schale", "keine Angabe", "Kartoffeln und Gurke geschält"],
        ["Kräuter", "4–5 Zweige Dill, je 1 EL TK-Petersilie und Schnittlauch", "viel frischer Dill und glatte Petersilie"]), stapel=True),
    hin("**Gewürze für 600 g Kartoffeln, mit dem Teelöffel gemessen:** 1 TL Paprika edelsüß, ½ TL Curry, ½ TL granulierter Knoblauch, ½–1 TL Kräutersalz. Von Tom bestätigt. [Ergänzung] Das Dressing dann vorsichtig salzen. Paprika wird bei großer Hitze schnell dunkel und bitter, deshalb ab etwa 30 Min. nachsehen."))

tipps = R("tipps", "Tipps & Varianten",
    abs_("Abwandeln [Ergänzung]", [
        "**Mayo oder Salatcreme:** Mayonnaise macht die Soße voller, leichte Salatcreme hat weniger Fett.",
        "**Schärfer:** 1 TL scharfer Senf, etwas Chili oder Meerrettich in die Soße.",
        "**Mit sauren Gurken:** 3–4 Stück aus dem Glas klein würfeln und untermischen, dann weniger Zitronensaft nehmen.",
        "**Milder:** Gehackte Zwiebel 10 Minuten in Zitronensaft und einer Prise Salz ziehen lassen.",
        "**Würziger vom Blech:** Kartoffeln wie im Reiter „Nachgekocht“ würzen oder die Knoblauchzehe in der Schale mitbacken und zerdrückt in die Soße rühren – das schmeckt milder als roh.",
        "**Weniger wässrig:** Gurkenwürfel mit ½ TL Salz 10 Minuten ziehen lassen und leicht ausdrücken, dann das Dressing weniger salzen.",
        "**Sattmacher:** hart gekochte Eier, Feta oder Räucherlachs dazu.",
        "**Weitere Kräuter:** Kresse oder etwas Minze."]),
    abs_("Vorbereiten und Aufbewahren [Ergänzung]", [
        "Soße und geschnittenes Gemüse lassen sich einige Stunden vorher getrennt kalt stellen. Kartoffeln erst kurz vor dem Essen backen und untermischen.",
        "Reste zugedeckt in den Kühlschrank stellen und am nächsten Tag essen. Die Würfel sind dann weich, der Salat schmeckt aber gut durchgezogen."]),
    dict(tab(["Rezept im Netz", "Kartoffeln im Ofen", "Soße"],
        ["**Dieses Rezept (Bildschirmfotos)**", "600 g in kleinen Würfeln, 35–40 Min. bei 220 °C", "200 g saure Sahne, 100 g Mayo oder Salatcreme, 30 ml Zitronensaft, Knoblauch"],
        ["Backkartoffel-Salat mit Gurke und Feta (Madame Cuisine)", "500 g in 2–3 cm großen Würfeln, 10 Min. vorgekocht, dann ca. 25 Min. bei 200 °C", "Senf, Honig, Essig, Öl, Gurkenwasser"],
        ["Kartoffelsalat aus dem Ofen (lecker.de)", "600 g kleine Kartoffeln, halbiert, ca. 30 Min. bei 200 °C", "100 g saure Sahne, Milch, Zitronensaft"],
        ["Knusper-Kartoffelsalat (REWE)", "1 kg gekocht, zerdrückt, 15 Min. bei 200 °C unter dem Grill", "Joghurt, Salatmayonnaise, Senf, Balsamico, Zitrone"],
        ["Röstkartoffel-Salat mit Pfifferlingen und Gurke (Lidl)", "1 kg, ca. 25 Min. bei 220 °C", "150 g saure Sahne, 2 EL Mayonnaise, 1 TL Senf, 1 EL Essig"],
        ["Schwedischer Kartoffelsalat (lecker.de)", "vorgekocht, dann in den Ofen", "200 g saure Sahne, 1 EL Mayonnaise, 2 TL Senf, Gurkenwasser"],
        ["Kartoffel-Gurken-Salat mit Saure-Sahne-Soße (lecker.de)", "nicht im Ofen", "150 g saure Sahne, 150 g Salatmayonnaise, 100 ml Gurkenwasser"]), stapel=True),
    dict(tab(["Problem [Ergänzung]", "Ursache", "Abhilfe"],
        ["Kartoffeln werden nicht knusprig", "zu nass oder zu eng auf dem Blech", "gut abtrocknen, bei Bedarf zwei Bleche nehmen"],
        ["Außen dunkel, innen hart", "Würfel zu groß", "kleiner schneiden oder auf 200 °C stellen und etwas länger backen"],
        ["Salat wird wässrig", "Gurke gibt nach dem Salzen Wasser ab", "entkernen, vorher salzen und ausdrücken, bald servieren"],
        ["Viel Soße übrig", "300 g Creme auf 600 g Kartoffeln ist reichlich", "erst zwei Drittel untermischen, Rest dazu reichen"]), stapel=True))

chemie = R("chemie", "Warum es klappt",
    abs_("Im Ofen statt im Topf [Ergänzung]", [
        "Im Ofen verdampft Wasser an der Oberfläche. Erst wenn sie trocken ist, bräunt sie: Zucker und Aminosäuren reagieren zu Röststoffen (Maillard-Reaktion).",
        "Innen nimmt die {{b:staerke|Stärke}} das Wasser der Kartoffel auf und verkleistert – der Würfel wird weich, ohne auszulaugen.",
        "Festkochende Sorten behalten beim Mischen ihre Form."]),
    abs_("Salz zieht Wasser aus der Gurke [Ergänzung]", [
        "Außen ist mehr Salz als in den Zellen, deshalb wandert Wasser nach draußen (Osmose). Was vorher austritt, landet nicht in der Soße. Darum wird die Gurke entkernt: Das weiche Innere ist am wässrigsten."]),
    abs_("Säure gegen Röstaroma [Ergänzung]", [
        "Zitronensaft und saure Sahne geben den gerösteten Kartoffeln und der Mayo Frische. Zitronensaft nimmt der rohen Zwiebel außerdem etwas Schärfe."]),
    hin("**Wie dunkel backen?** Beim Bräunen stärkereicher Lebensmittel entsteht Acrylamid, und zwar umso mehr, je dunkler sie werden – das [BfR](%s) empfiehlt deshalb nur leichtes Bräunen. Die österreichische [AGES](%s) nennt für den Ofen höchstens 200 °C ohne und 180 °C mit Umluft und rät, nach der Hälfte der Zeit zu wenden. Das Rezept vom Bildschirmfoto nennt 220 °C. Wer sich nach der AGES richten will, stellt 200 °C ein und backt etwas länger." % (BF, AG)))

quellen = R("quellen", "Quellen",
    q(["Bildschirmfoto von Tom, 24.12.2026: Zutatenliste mit Mengen", ""],
      ["Bildschirmfoto von Tom, 25.12.2026: Zubereitung (Herkunft des Rezepts nicht sichtbar ❓)", ""],
      ["Toms Notiz vom 23.12.2026: erste Zutatenliste, Kartoffeln gewürfelt aus dem Backofen", ""],
      ["Neun Fotos von Tom, 25.12.2026 (Vorlage für die Zeichnungen im Reiter „Nachgekocht“)", ""],
      ["Madame Cuisine: Backkartoffel-Salat mit Gurke und Feta (Würfelgröße, Backzeit)", MC],
      ["lecker.de: Kartoffelsalat aus dem Ofen (Temperatur, Backzeit, saure Sahne)", LE],
      ["REWE: Knusper-Kartoffelsalat (Gurke, rote Zwiebel, Dill, Petersilie, Zitrone)", RE],
      ["Lidl: Röstkartoffel-Salat mit Pfifferlingen (Verhältnis saure Sahne, Mayonnaise, Senf)", LI],
      ["lecker.de: Kartoffel-Gurken-Salat mit Saure-Sahne-Soße", SS],
      ["lecker.de: Schwedischer Kartoffelsalat (saure Sahne und Senf)", SW],
      ["lecker.de: Cremiger Kartoffelsalat mit Apfel-Gurken-Salsa (Salatcreme und Gurkensud)", SC],
      ["BfR: Mitteilung zu Acrylamid, 16.09.2024", BF],
      ["AGES: Acrylamid – Maßnahmen im Haushalt", AG]),
    txt("Zutaten und Zubereitung folgen den Bildschirmfotos; die Adresse der Vorlage fehlt ❓. Die Rezeptseiten dienen dem Vergleich und den Hinweisen. Geöffnet wurden Madame Cuisine, lecker.de (Ofen-Kartoffelsalat und Saure-Sahne-Soße), REWE und Lidl; die übrigen Quellen nur im Suchauszug gelesen."))

e = {"id": "ofengurkensalat", "nr": "R-28", "titel": "Gurken-Kartoffel-Salat mit Ofenkartoffeln",
    "illu": "ofengurkensalat_bild", "fotos": [],
    "text": "Geröstete Kartoffelwürfel aus dem Backofen mit frischer Gurke, roter Zwiebel und Dill in einer Knoblauch-Zitronen-Creme aus saurer Sahne und Mayo oder leichter Salatcreme.",
    "stichworte": ["Kartoffelsalat", "Gurkensalat", "Gurken-Kartoffel-Salat", "Ofenkartoffeln", "Kartoffelwürfel", "Backofen", "Paprika", "Curry", "Kräutersalz", "Salatcreme", "Mayonnaise", "Knoblauch", "rote Zwiebel", "Dill", "Petersilie", "Schnittlauch", "Zitrone", "saure Sahne", "Beilage", "Grillen", "vegetarisch"],
    "pflanzen": [],
    "kurz": "Ofen auf 220 °C Ober-/Unterhitze vorheizen. 600 g Kartoffeln klein würfeln, salzen, mit 1 EL Öl vermengen und 35–40 Min. knusprig backen. 200 g saure Sahne, 100 g Mayo oder leichte Salatcreme, 30 ml Zitronensaft, Dill und weitere Kräuter, Salz und Pfeffer verrühren. 1 Salatgurke entkernen und klein würfeln, ½ rote Zwiebel fein hacken, 1 Knoblauchzehe pressen und alles mit dem Dressing vermischen.",
    "steckbrief": [
        ["Menge", "[Ergänzung] 3–4 Portionen als Beilage, 2 als Hauptgericht"],
        ["Gesamtzeit", "[Ergänzung] ca. 1 Std. mit Vorheizen"],
        ["Art", "Salat, lauwarm oder kalt; vegetarisch (Etikett von Mayo oder Salatcreme prüfen)"],
        ["Ofen", "220 °C Ober-/Unterhitze, 35–40 Min."],
        ["Geräte", "Backblech, Backpapier, große Schüssel, Knoblauchpresse"],
        ["Nachgekocht", "25.12.2026 von Tom: sehr gut"],
        ["Quelle", "Zwei Bildschirmfotos von Tom, Hinweise ergänzt"]],
    "reiter": [rezept, koch, tipps, chemie, quellen]}
json.dump(e, open('/home/claude/scratch/gks/ofengurkensalat.json', 'w'), ensure_ascii=False)
print('ok')
