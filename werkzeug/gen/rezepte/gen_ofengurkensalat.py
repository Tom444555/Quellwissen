"""R-28 Gurken-Kartoffel-Salat mit Ofenkartoffeln – nach Toms Notiz vom 23.12.2026 (nur Zutaten, dazu: Kartoffeln gewürfelt aus dem Backofen); Mengen und Zeiten recherchiert, als [Ergänzung] markiert.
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
    dict(tab(["Zutat", "Menge [Ergänzung]", "Herkunft"],
        ["Kartoffeln, festkochend", "800 g", "Toms Notiz"],
        ["Salatgurke", "1 (ca. 400 g)", "Toms Notiz"],
        ["Rote Zwiebeln", "1 große oder 2 kleine", "Toms Notiz"],
        ["Saure Sahne", "150 g", "Toms Notiz"],
        ["Leichte Salatcreme", "3 EL (ca. 50 g)", "Toms Notiz"],
        ["Zitrone", "½–1 (2–3 EL Saft)", "Toms Notiz"],
        ["Dill", "½ Bund", "Toms Notiz"],
        ["Petersilie", "½ Bund", "Toms Notiz"],
        ["Scharfer Senf", "1 TL", "Toms Notiz: „scharf“ ❓"],
        ["Öl", "2 EL", "[Ergänzung]"],
        ["Salz, Pfeffer", "nach Geschmack", "[Ergänzung]"],
        ["Zucker", "1 Prise, nach Bedarf", "[Ergänzung]"]), schmal=True),
    illu("ofengurkensalat_leiste", "Kartoffeln würfeln, im Ofen backen, Gurke salzen und ausdrücken, Soße rühren, Kartoffeln abkühlen lassen, alles mischen"),
    dict(tab(["#", "Schritt", "Zeit", "Hinweis"],
        ["1", "Backofen auf 200 °C Ober-/Unterhitze (180 °C Umluft) vorheizen, ein Blech mit Backpapier auslegen.", "", "Mitte des Ofens."],
        ["2", "Kartoffeln waschen und in etwa 2 cm große Würfel schneiden. Mit einem Tuch gut trocken tupfen.", "10 Min.", "Dünne, saubere Schale kann dranbleiben. Gleich große Würfel werden gleichzeitig gar."],
        ["3", "Würfel mit 2 EL Öl und ½ TL Salz mischen und in einer Lage auf dem Blech verteilen.", "", "Nicht stapeln, sonst dämpfen sie statt zu rösten."],
        ["4", "Goldgelb backen, nach der Hälfte der Zeit wenden.", "30–35 Min.", "Gar, wenn eine Gabel leicht hineingleitet. Je nach Ofen und Sorte etwas kürzer oder länger."],
        ["5", "Inzwischen die Gurke längs halbieren, Kerne herausschaben, in Scheiben oder Würfel schneiden. Mit ½ TL Salz mischen, ziehen lassen und leicht ausdrücken.", "10 Min.", "So verwässert die Soße nicht."],
        ["6", "Zwiebeln in feine halbe Ringe schneiden, Kräuter hacken.", "5 Min.", ""],
        ["7", "Saure Sahne, Salatcreme, 2 EL Zitronensaft, Senf und Pfeffer glatt rühren, die Hälfte der Kräuter unterrühren.", "", "Mit Salz sparsam sein: Gurke, Kartoffeln und Salatcreme sind schon gesalzen."],
        ["8", "Kartoffeln auf dem Blech abkühlen lassen, bis sie nur noch lauwarm sind.", "10–15 Min.", "Auf sehr heißen Kartoffeln wird die Soße flüssig, und saure Sahne kann ausflocken."],
        ["9", "Gurke und Zwiebeln mit der Soße mischen, die Kartoffeln zuletzt locker unterheben. Mit Zitrone, Salz und Pfeffer abschmecken, restliche Kräuter darüberstreuen.", "", "Gleich lauwarm servieren – dann sind die Ränder noch knusprig."]), stapel=True),
    hin("**Aus Toms Notiz (23.12.2026):** die Zutatenliste und „Kartoffeln in Würfel schneiden und im Backofen machen“. Mengen, Zeiten und Schritte sind [Ergänzung] nach ähnlichen Rezepten (Reiter „Quellen“) und noch nicht nachgekocht."),
    hin("**„Saure scharf“ in der Notiz:** Tom liest das als saure Sahne (23.12.2026). Dazu passt, dass ähnliche Rezepte saure Sahne mit Mayonnaise oder Salatcreme mischen. Wofür „scharf“ steht, ist offen ❓ – hier sorgt scharfer Senf dafür, er kann auch wegbleiben."))

tipps = R("tipps", "Tipps & Varianten",
    abs_("Variante mit sauren scharfen Gurken [Ergänzung]", [
        "3–4 saure scharfe Gurken aus dem Glas klein würfeln und untermischen, dazu 2 EL Sud in die Soße. Dann weniger Zitrone und keinen Senf nehmen."]),
    abs_("Abwandeln [Ergänzung]", [
        "**Schärfer:** ½ TL Chiliflocken, frische Chili oder etwas Meerrettich in die Soße.",
        "**Milder:** Zwiebelringe 10 Minuten in Zitronensaft und einer Prise Salz ziehen lassen.",
        "**Würziger vom Blech:** Paprikapulver zum Öl geben oder eine ganze Knoblauchzehe in der Schale mitbacken und zerdrückt in die Soße rühren.",
        "**Sattmacher:** hart gekochte Eier, Feta oder Räucherlachs dazu.",
        "**Weitere Kräuter:** Schnittlauch, Kresse oder etwas Minze."]),
    abs_("Vorbereiten und Aufbewahren [Ergänzung]", [
        "Soße und geschnittenes Gemüse lassen sich einige Stunden vorher getrennt kalt stellen. Kartoffeln erst kurz vor dem Essen backen und untermischen.",
        "Reste zugedeckt in den Kühlschrank stellen und am nächsten Tag essen. Die Würfel sind dann weich, der Salat schmeckt aber gut durchgezogen."]),
    dict(tab(["Rezept im Netz", "Kartoffeln im Ofen", "Soße"],
        ["Backkartoffel-Salat mit Gurke und Feta (Madame Cuisine)", "500 g in 2–3 cm großen Würfeln, 10 Min. vorgekocht, dann ca. 25 Min. bei 200 °C", "Senf, Honig, Essig, Öl, Gurkenwasser"],
        ["Kartoffelsalat aus dem Ofen (lecker.de)", "600 g kleine Kartoffeln, halbiert, ca. 30 Min. bei 200 °C", "100 g saure Sahne, Milch, Zitronensaft"],
        ["Knusper-Kartoffelsalat (REWE)", "1 kg gekocht, zerdrückt, 15 Min. bei 200 °C unter dem Grill", "Joghurt, Salatmayonnaise, Senf, Balsamico, Zitrone"],
        ["Röstkartoffel-Salat mit Pfifferlingen und Gurke (Lidl)", "1 kg, ca. 25 Min. bei 220 °C", "150 g saure Sahne, 2 EL Mayonnaise, 1 TL Senf, 1 EL Essig"],
        ["Schwedischer Kartoffelsalat (lecker.de)", "vorgekocht, dann in den Ofen", "200 g saure Sahne, 1 EL Mayonnaise, 2 TL Senf, Gurkenwasser"],
        ["Kartoffel-Gurken-Salat mit Saure-Sahne-Soße (lecker.de)", "nicht im Ofen", "150 g saure Sahne, 150 g Salatmayonnaise, 100 ml Gurkenwasser"]), stapel=True),
    dict(tab(["Problem [Ergänzung]", "Ursache", "Abhilfe"],
        ["Kartoffeln werden nicht knusprig", "zu nass oder zu eng auf dem Blech", "gut abtrocknen, zwei Bleche nehmen"],
        ["Außen dunkel, innen hart", "Würfel zu groß", "kleiner schneiden oder 10 Min. vorkochen, dann nur ca. 25 Min. backen"],
        ["Salat wird wässrig", "Gurke nicht entwässert", "entkernen, salzen, ausdrücken"],
        ["Soße zu dick", "Kartoffeln saugen sie auf", "1–2 EL Milch oder Wasser dazu"]), stapel=True))

chemie = R("chemie", "Warum es klappt",
    abs_("Im Ofen statt im Topf [Ergänzung]", [
        "Im Ofen verdampft Wasser an der Oberfläche. Erst wenn sie trocken ist, bräunt sie: Zucker und Aminosäuren reagieren zu Röststoffen (Maillard-Reaktion).",
        "Innen nimmt die {{b:staerke|Stärke}} das Wasser der Kartoffel auf und verkleistert – der Würfel wird weich, ohne auszulaugen.",
        "Festkochende Sorten behalten beim Mischen ihre Form."]),
    abs_("Salz zieht Wasser aus der Gurke [Ergänzung]", [
        "Außen ist mehr Salz als in den Zellen, deshalb wandert Wasser nach draußen (Osmose). Was vorher austritt, landet nicht in der Soße."]),
    abs_("Säure gegen Röstaroma [Ergänzung]", [
        "Zitrone und saure Sahne gleichen die Kartoffeln und die cremige Soße aus. Zitronensaft nimmt der rohen Zwiebel außerdem etwas Schärfe."]),
    hin("**Goldgelb statt dunkel:** Beim Bräunen stärkereicher Lebensmittel entsteht Acrylamid, und zwar umso mehr, je dunkler sie werden – das [BfR](%s) empfiehlt deshalb nur leichtes Bräunen. Die österreichische [AGES](%s) nennt für den Ofen höchstens 200 °C ohne und 180 °C mit Umluft und rät, nach der Hälfte der Zeit zu wenden. So ist es hier angegeben." % (BF, AG)))

quellen = R("quellen", "Quellen",
    q(["Toms Notiz vom 23.12.2026: Zutatenliste „Gurken Kartoffel Salat?“, Kartoffeln gewürfelt aus dem Backofen", ""],
      ["Madame Cuisine: Backkartoffel-Salat mit Gurke und Feta (Würfelgröße, Backzeit)", MC],
      ["lecker.de: Kartoffelsalat aus dem Ofen (Temperatur, Backzeit, saure Sahne)", LE],
      ["REWE: Knusper-Kartoffelsalat (Gurke, rote Zwiebel, Dill, Petersilie, Zitrone)", RE],
      ["Lidl: Röstkartoffel-Salat mit Pfifferlingen (Verhältnis saure Sahne, Mayonnaise, Senf)", LI],
      ["lecker.de: Kartoffel-Gurken-Salat mit Saure-Sahne-Soße", SS],
      ["lecker.de: Schwedischer Kartoffelsalat (saure Sahne und Senf)", SW],
      ["lecker.de: Cremiger Kartoffelsalat mit Apfel-Gurken-Salsa (Salatcreme und Gurkensud)", SC],
      ["BfR: Mitteilung zu Acrylamid, 16.09.2024", BF],
      ["AGES: Acrylamid – Maßnahmen im Haushalt", AG]),
    txt("Ein Rezept mit genau diesen Zutaten wurde nicht gefunden. Geöffnet wurden Madame Cuisine, lecker.de (Ofen-Kartoffelsalat und Saure-Sahne-Soße), REWE und Lidl; die übrigen Quellen nur im Suchauszug gelesen."))

e = {"id": "ofengurkensalat", "nr": "R-28", "titel": "Gurken-Kartoffel-Salat mit Ofenkartoffeln",
    "illu": "ofengurkensalat_bild", "fotos": [],
    "text": "Geröstete Kartoffelwürfel aus dem Backofen mit frischer Gurke, roten Zwiebeln und viel Dill in einer leichten Soße aus saurer Sahne, Salatcreme und Zitrone.",
    "stichworte": ["Kartoffelsalat", "Gurkensalat", "Gurken-Kartoffel-Salat", "Ofenkartoffeln", "Kartoffelwürfel", "Backofen", "Salatcreme", "rote Zwiebel", "Gewürzgurken", "Dill", "Petersilie", "Zitrone", "saure Sahne", "Beilage", "Grillen", "vegetarisch"],
    "pflanzen": [],
    "kurz": "800 g Kartoffeln in 2-cm-Würfel schneiden, mit 2 EL Öl und Salz mischen und bei 200 °C Ober-/Unterhitze 30–35 Min. goldgelb backen, einmal wenden. Gurke entkernen, schneiden, salzen, ausdrücken. 150 g saure Sahne, 3 EL leichte Salatcreme, 2 EL Zitronensaft, 1 TL scharfen Senf, Pfeffer, Dill und Petersilie verrühren. Mit Gurke, roten Zwiebeln und den lauwarmen Kartoffeln mischen.",
    "steckbrief": [
        ["Menge", "[Ergänzung] 4 Portionen als Beilage, 2 als Hauptgericht"],
        ["Gesamtzeit", "[Ergänzung] ca. 1 Std., davon 30–35 Min. im Ofen"],
        ["Art", "Salat, lauwarm oder kalt; vegetarisch (Etikett der Salatcreme prüfen)"],
        ["Geräte", "Backblech, Backpapier, große Schüssel"],
        ["Quelle", "Toms Notiz, ergänzt nach ähnlichen Rezepten"]],
    "reiter": [rezept, tipps, chemie, quellen]}
json.dump(e, open('/home/claude/scratch/gks/ofengurkensalat.json', 'w'), ensure_ascii=False)
print('ok')
