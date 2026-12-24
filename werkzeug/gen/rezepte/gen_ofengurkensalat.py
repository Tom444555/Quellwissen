"""R-28 Gurken-Kartoffel-Salat mit Ofenkartoffeln – Zutaten und Mengen nach Toms Bildschirmfoto vom 24.12.2026 (vorher nur Notiz vom 23.12.2026); Schritte und Zeiten recherchiert, als [Ergänzung] markiert.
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
    illu("ofengurkensalat_leiste", "Kartoffeln würfeln, im Ofen backen, Gurke salzen und ausdrücken, Soße rühren, Kartoffeln abkühlen lassen, alles mischen"),
    dict(tab(["#", "Schritt [Ergänzung]", "Zeit", "Hinweis"],
        ["1", "Backofen auf 200 °C Ober-/Unterhitze (180 °C Umluft) vorheizen, ein Blech mit Backpapier auslegen.", "", "Mitte des Ofens."],
        ["2", "Kartoffeln (am besten festkochende) waschen und in etwa 2 cm große Würfel schneiden. Mit einem Tuch gut trocken tupfen.", "10 Min.", "Dünne, saubere Schale kann dranbleiben. Gleich große Würfel werden gleichzeitig gar."],
        ["3", "Würfel mit 1 EL Öl und ½ TL Salz mischen und in einer Lage auf dem Blech verteilen.", "", "Nicht stapeln, sonst dämpfen sie statt zu rösten."],
        ["4", "Goldgelb backen, nach der Hälfte der Zeit wenden.", "30–35 Min.", "Gar, wenn eine Gabel leicht hineingleitet. Je nach Ofen und Sorte etwas kürzer oder länger."],
        ["5", "Inzwischen die Gurke längs halbieren, Kerne herausschaben, in Scheiben oder Würfel schneiden. Mit ½ TL Salz mischen, ziehen lassen und leicht ausdrücken.", "10 Min.", "So verwässert die Soße nicht."],
        ["6", "Zwiebel in feine Streifen schneiden, Knoblauch fein hacken oder pressen, Dill hacken.", "5 Min.", ""],
        ["7", "Saure Sahne, Mayo oder Salatcreme, Zitronensaft und Knoblauch glatt rühren. Kräuter unterrühren, etwas Dill zum Bestreuen aufheben, mit Pfeffer und wenig Salz würzen.", "", "Mit Salz sparsam sein: Gurke, Kartoffeln und Mayo sind schon gesalzen."],
        ["8", "Kartoffeln auf dem Blech abkühlen lassen, bis sie nur noch lauwarm sind.", "10–15 Min.", "Auf sehr heißen Kartoffeln wird die Soße flüssig, und saure Sahne kann ausflocken."],
        ["9", "Gurke und Zwiebel mit der Soße mischen, die Kartoffeln zuletzt locker unterheben. Abschmecken, restlichen Dill darüberstreuen.", "", "Gleich lauwarm servieren – dann sind die Ränder noch knusprig. Oder die Kartoffeln neben die Gurkencreme legen, so bleiben sie am längsten kross."]), stapel=True),
    hin("**Herkunft:** Zutaten und Mengen stammen vom Bildschirmfoto (24.12.2026), „Kartoffeln in Würfel schneiden und im Backofen machen“ von Tom. Die Zubereitung stand nicht auf dem Bild: Schritte, Temperatur und Zeiten sind [Ergänzung] nach ähnlichen Rezepten (Reiter „Quellen“) und noch nicht nachgekocht."))

tipps = R("tipps", "Tipps & Varianten",
    abs_("Abwandeln [Ergänzung]", [
        "**Mayo oder Salatcreme:** Mayonnaise macht die Soße voller, leichte Salatcreme hat weniger Fett.",
        "**Schärfer:** 1 TL scharfer Senf, etwas Chili oder Meerrettich in die Soße.",
        "**Mit sauren Gurken:** 3–4 Stück aus dem Glas klein würfeln und untermischen, dann weniger Zitronensaft nehmen.",
        "**Milder:** Zwiebelstreifen 10 Minuten in Zitronensaft und einer Prise Salz ziehen lassen.",
        "**Würziger vom Blech:** Paprikapulver zum Öl geben oder die Knoblauchzehe in der Schale mitbacken und zerdrückt in die Soße rühren – das schmeckt milder als roh.",
        "**Sattmacher:** hart gekochte Eier, Feta oder Räucherlachs dazu.",
        "**Weitere Kräuter:** Kresse oder etwas Minze."]),
    abs_("Vorbereiten und Aufbewahren [Ergänzung]", [
        "Soße und geschnittenes Gemüse lassen sich einige Stunden vorher getrennt kalt stellen. Kartoffeln erst kurz vor dem Essen backen und untermischen.",
        "Reste zugedeckt in den Kühlschrank stellen und am nächsten Tag essen. Die Würfel sind dann weich, der Salat schmeckt aber gut durchgezogen."]),
    dict(tab(["Rezept im Netz", "Kartoffeln im Ofen", "Soße"],
        ["**Dieses Rezept (Bildschirmfoto)**", "600 g in Würfeln; [Ergänzung] 30–35 Min. bei 200 °C", "200 g saure Sahne, 100 g Mayo oder Salatcreme, 30 ml Zitronensaft, Knoblauch"],
        ["Backkartoffel-Salat mit Gurke und Feta (Madame Cuisine)", "500 g in 2–3 cm großen Würfeln, 10 Min. vorgekocht, dann ca. 25 Min. bei 200 °C", "Senf, Honig, Essig, Öl, Gurkenwasser"],
        ["Kartoffelsalat aus dem Ofen (lecker.de)", "600 g kleine Kartoffeln, halbiert, ca. 30 Min. bei 200 °C", "100 g saure Sahne, Milch, Zitronensaft"],
        ["Knusper-Kartoffelsalat (REWE)", "1 kg gekocht, zerdrückt, 15 Min. bei 200 °C unter dem Grill", "Joghurt, Salatmayonnaise, Senf, Balsamico, Zitrone"],
        ["Röstkartoffel-Salat mit Pfifferlingen und Gurke (Lidl)", "1 kg, ca. 25 Min. bei 220 °C", "150 g saure Sahne, 2 EL Mayonnaise, 1 TL Senf, 1 EL Essig"],
        ["Schwedischer Kartoffelsalat (lecker.de)", "vorgekocht, dann in den Ofen", "200 g saure Sahne, 1 EL Mayonnaise, 2 TL Senf, Gurkenwasser"],
        ["Kartoffel-Gurken-Salat mit Saure-Sahne-Soße (lecker.de)", "nicht im Ofen", "150 g saure Sahne, 150 g Salatmayonnaise, 100 ml Gurkenwasser"]), stapel=True),
    dict(tab(["Problem [Ergänzung]", "Ursache", "Abhilfe"],
        ["Kartoffeln werden nicht knusprig", "zu nass oder zu eng auf dem Blech", "gut abtrocknen, bei Bedarf zwei Bleche nehmen"],
        ["Außen dunkel, innen hart", "Würfel zu groß", "kleiner schneiden oder 10 Min. vorkochen, dann nur ca. 25 Min. backen"],
        ["Salat wird wässrig", "Gurke nicht entwässert", "entkernen, salzen, ausdrücken"],
        ["Viel Soße übrig", "300 g Creme auf 600 g Kartoffeln ist reichlich", "erst zwei Drittel untermischen, Rest dazu reichen"]), stapel=True))

chemie = R("chemie", "Warum es klappt",
    abs_("Im Ofen statt im Topf [Ergänzung]", [
        "Im Ofen verdampft Wasser an der Oberfläche. Erst wenn sie trocken ist, bräunt sie: Zucker und Aminosäuren reagieren zu Röststoffen (Maillard-Reaktion).",
        "Innen nimmt die {{b:staerke|Stärke}} das Wasser der Kartoffel auf und verkleistert – der Würfel wird weich, ohne auszulaugen.",
        "Festkochende Sorten behalten beim Mischen ihre Form."]),
    abs_("Salz zieht Wasser aus der Gurke [Ergänzung]", [
        "Außen ist mehr Salz als in den Zellen, deshalb wandert Wasser nach draußen (Osmose). Was vorher austritt, landet nicht in der Soße."]),
    abs_("Säure gegen Röstaroma [Ergänzung]", [
        "Zitronensaft und saure Sahne geben den gerösteten Kartoffeln und der Mayo Frische. Zitronensaft nimmt der rohen Zwiebel außerdem etwas Schärfe."]),
    hin("**Goldgelb statt dunkel:** Beim Bräunen stärkereicher Lebensmittel entsteht Acrylamid, und zwar umso mehr, je dunkler sie werden – das [BfR](%s) empfiehlt deshalb nur leichtes Bräunen. Die österreichische [AGES](%s) nennt für den Ofen höchstens 200 °C ohne und 180 °C mit Umluft und rät, nach der Hälfte der Zeit zu wenden. So ist es hier angegeben." % (BF, AG)))

quellen = R("quellen", "Quellen",
    q(["Bildschirmfoto von Tom, 24.12.2026: Zutatenliste mit Mengen (Herkunft des Rezepts nicht sichtbar ❓)", ""],
      ["Toms Notiz vom 23.12.2026: erste Zutatenliste, Kartoffeln gewürfelt aus dem Backofen", ""],
      ["Madame Cuisine: Backkartoffel-Salat mit Gurke und Feta (Würfelgröße, Backzeit)", MC],
      ["lecker.de: Kartoffelsalat aus dem Ofen (Temperatur, Backzeit, saure Sahne)", LE],
      ["REWE: Knusper-Kartoffelsalat (Gurke, rote Zwiebel, Dill, Petersilie, Zitrone)", RE],
      ["Lidl: Röstkartoffel-Salat mit Pfifferlingen (Verhältnis saure Sahne, Mayonnaise, Senf)", LI],
      ["lecker.de: Kartoffel-Gurken-Salat mit Saure-Sahne-Soße", SS],
      ["lecker.de: Schwedischer Kartoffelsalat (saure Sahne und Senf)", SW],
      ["lecker.de: Cremiger Kartoffelsalat mit Apfel-Gurken-Salsa (Salatcreme und Gurkensud)", SC],
      ["BfR: Mitteilung zu Acrylamid, 16.09.2024", BF],
      ["AGES: Acrylamid – Maßnahmen im Haushalt", AG]),
    txt("Nach der Vorlage des Bildschirmfotos wurde nicht eigens gesucht; ihre Adresse fehlt ❓. Geöffnet wurden Madame Cuisine, lecker.de (Ofen-Kartoffelsalat und Saure-Sahne-Soße), REWE und Lidl; die übrigen Quellen nur im Suchauszug gelesen."))

e = {"id": "ofengurkensalat", "nr": "R-28", "titel": "Gurken-Kartoffel-Salat mit Ofenkartoffeln",
    "illu": "ofengurkensalat_bild", "fotos": [],
    "text": "Geröstete Kartoffelwürfel aus dem Backofen mit frischer Gurke, roter Zwiebel und Dill in einer Knoblauch-Zitronen-Creme aus saurer Sahne und Mayo oder leichter Salatcreme.",
    "stichworte": ["Kartoffelsalat", "Gurkensalat", "Gurken-Kartoffel-Salat", "Ofenkartoffeln", "Kartoffelwürfel", "Backofen", "Salatcreme", "Mayonnaise", "Knoblauch", "rote Zwiebel", "Dill", "Petersilie", "Schnittlauch", "Zitrone", "saure Sahne", "Beilage", "Grillen", "vegetarisch"],
    "pflanzen": [],
    "kurz": "600 g Kartoffeln in 2-cm-Würfel schneiden, mit 1 EL Öl und Salz mischen und bei 200 °C Ober-/Unterhitze 30–35 Min. goldgelb backen, einmal wenden. 1 Salatgurke entkernen, schneiden, salzen, ausdrücken. 200 g saure Sahne, 100 g Mayo oder leichte Salatcreme, 30 ml Zitronensaft, 1 Knoblauchzehe, Dill und weitere Kräuter verrühren, salzen und pfeffern. Mit Gurke, ½ roten Zwiebel und den lauwarmen Kartoffeln mischen.",
    "steckbrief": [
        ["Menge", "[Ergänzung] 3–4 Portionen als Beilage, 2 als Hauptgericht"],
        ["Gesamtzeit", "[Ergänzung] ca. 1 Std., davon 30–35 Min. im Ofen"],
        ["Art", "Salat, lauwarm oder kalt; vegetarisch (Etikett von Mayo oder Salatcreme prüfen)"],
        ["Geräte", "Backblech, Backpapier, große Schüssel"],
        ["Quelle", "Bildschirmfoto von Tom (Zutaten und Mengen), Zubereitung ergänzt nach ähnlichen Rezepten"]],
    "reiter": [rezept, tipps, chemie, quellen]}
json.dump(e, open('/home/claude/scratch/gks/ofengurkensalat.json', 'w'), ensure_ascii=False)
print('ok')
