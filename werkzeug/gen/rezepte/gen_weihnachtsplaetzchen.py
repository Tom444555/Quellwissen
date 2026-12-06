# R-25 Weihnachtsplätzchen: Zimtwaffeln, Spritzgebäck, Vanillekipferl – nach einem handgeschriebenen Rezeptzettel
# (drei Fotos von Tom, 06.12.2026). Der Zettel nennt nur Zutaten; Zubereitung, Zeiten und Temperaturen sind [Ergänzung].
# Aufruf aus dem Repo-Hauptordner: python3 werkzeug/gen/rezepte/gen_weihnachtsplaetzchen.py
# danach: python3 werkzeug/einbauen.py rezepte /home/claude/scratch/plaetzchen/weihnachtsplaetzchen.json
import json, os, sys
sys.path.insert(0, '/home/claude/quellwissen/werkzeug')
from bausteine import *

LECKER = "https://www.lecker.de/zimtwaffeln-backen-so-gelingt-das-traditionsgebaeck-76617.html"
WOCHEN = "https://www.wochenblatt-reporter.de/c-ratgeber/zimtwaffeln-wie-frueher-knusprig-aromatisch-unwiderstehlich_a690015"
REWE = "https://www.rewe.de/rezepte/klassisches-spritzgebaeck/"
UTOPIA = "https://utopia.de/ratgeber/spritzgebaeck-rezept-fuer-die-weihnachtszeit-einfach-und-schnell_165266/"
BBV = "https://www.bayerischerbauernverband.de/system/files/2021-11/LF_Rezeptsammlung_Spritzgebaeck.pdf"
OETKER = "https://www.oetker.ch/ch-de/recipe/recipe-pdf/oetker.ch/klassische-vanillekipferl.pdf"
LIDL = "https://www.lidl.de/de/asset/other/Rezeptkarte_Lidl-Adventsbox_Vanillekipferl.pdf"
ALDI = "https://www.aldi-sued.de/rezepte/backen/plaetzchen/rdp-vanillekipferl"
WDR = "https://www.wdrmaus.de/spiel-und-spass/rezepte/pdf/vanillekipferl.pdf"
BFR = "https://www.bfr.bund.de/fragen-und-antworten/thema/fragen-und-antworten-zu-cumarin-in-zimt-und-anderen-lebensmitteln/"
LGL = "https://www.lgl.bayern.de/lebensmittel/chemie/inhaltsstoffe/pflanzeninhaltsstoffe/cumarin_zimt.htm"

# ---------- Rechnung zum Butteranteil (Annahmen stehen im Diagramm-Hinweis) ----------
EI, EIGELB, VZ = 55, 19, 8            # g: Ei ohne Schale, Eigelb, Päckchen Vanillinzucker
ZIMT, KAKAO, BACKP, MILCH = 80, 15, 6, 15
teig = {
    "Zimtwaffeln":    dict(butter=500, zucker=500, mehl=1000, rest=6 * EI + KAKAO + ZIMT),
    "Spritzgebäck":   dict(butter=250, zucker=250 + 2 * VZ, mehl=500, rest=3 * EIGELB + BACKP + MILCH),
    "Vanillekipferl": dict(butter=200, zucker=70, mehl=280, rest=100 + 2 * EIGELB)}
for t in teig.values(): t["summe"] = t["butter"] + t["zucker"] + t["mehl"] + t["rest"]
ant = {k: round(100 * t["butter"] / t["summe"]) for k, t in teig.items()}
assert ant == {"Zimtwaffeln": 21, "Spritzgebäck": 23, "Vanillekipferl": 29}, ant
ZIMT_JE_2G = round(2 / (ZIMT / teig["Zimtwaffeln"]["summe"]) / 5) * 5      # g Teig, die 2 g Zimt enthalten (auf 5 g gerundet)
assert ZIMT_JE_2G == 60, ZIMT_JE_2G

# ---------- Reiter 1: Zimtwaffeln ----------
zimt = R("zimtwaffeln", "Zimtwaffeln",
    illu("weihnachtsplaetzchen_bild", "Holzbrett von oben: links zwei dunkelbraune, quadratische Zimtwaffeln mit eingeprägtem Muster, in der Mitte goldgelbes Spritzgebäck als S-Form, Kranz und Stange, rechts drei helle Vanillekipferl mit Puderzucker"),
    txt("Drei Sorten von einem handgeschriebenen Rezeptzettel: **Zimtwaffeln**, **Spritzgebäck** und **Vanillekipferl** – jede hat hier ihren eigenen Reiter. Auf dem Zettel stehen nur die Zutaten. Alles zur Zubereitung ist ergänzt [Ergänzung]; es stützt sich auf übliche Backpraxis und die Rezepte unter „Quellen“. Unter den Vanillekipferln beginnt auf dem Zettel noch „Zimtsterne“ – dieser Teil ist auf den Fotos abgeschnitten und fehlt deshalb."),
    {"schmal": True, **tab(["Zutat", "Menge laut Zettel", "Anmerkung"],
        ["Butter", "500 g", "[Ergänzung] weich, zimmerwarm"],
        ["Zucker", "500 g", ""],
        ["Eier", "6", "[Ergänzung] Größe M"],
        ["Mehl", "1 kg", "[Ergänzung] Weizenmehl Type 405 oder 550"],
        ["Kakao", "1–2 EL", "auf dem Zettel „Kakau“; [Ergänzung] ungesüßtes Kakaopulver zum Backen"],
        ["Zimt", "6 P. (Päckchen)", "Größe der Päckchen nicht angegeben ❓"])},
    hin("**Wie viel Zimt sind 6 Päckchen?** Das steht nicht auf dem Zettel ❓. Zum Vergleich [Ergänzung]: Ein gedrucktes Rezept mit genau der halben Teigmenge (500 g Mehl, 250 g Butter, 250 g Zucker, 3 Eier) nimmt 40 g Zimt ([lecker.de](" + LECKER + ")). Auf die Menge vom Zettel gerechnet wären das 80 g. Wer die Päckchengröße von damals nicht mehr kennt, kann damit anfangen und beim nächsten Mal nach Geschmack anpassen."),
    illu("zimtwaffeln_leiste", "Butter, Zucker und Eier schaumig rühren, Mehl mit Zimt und Kakao unterkneten, Teig über Nacht kalt stellen, Kugeln formen, im Zimtwaffeleisen backen, ausgekühlt in die Blechdose"),
    tab(["#", "Schritt [Ergänzung]", "Zeit", "Hinweis"],
        ["1", "Weiche Butter und Zucker schaumig rühren, dann die Eier einzeln unterrühren.", "", "Die Butter rechtzeitig aus dem Kühlschrank nehmen."],
        ["2", "Mehl, Zimt und Kakao mischen und nach und nach unterkneten, bis ein fester, glatter Teig entsteht.", "", "Der Teig ist viel fester als bei gewöhnlichen Waffeln. Bei 1 kg Mehl in zwei Portionen kneten oder eine kräftige Küchenmaschine nehmen."],
        ["3", "Den Teig abgedeckt kalt stellen.", "mind. 1 Std., am besten über Nacht", "Die Gewürze ziehen durch, und der kalte Teig lässt sich besser zu Kugeln formen."],
        ["4", "Aus dem Teig etwa walnussgroße Kugeln formen.", "", "Die passende Größe hängt vom Eisen ab: Eine Kugel soll ihr Feld gerade füllen. Zuerst eine Probe backen."],
        ["5", "Das Zimtwaffeleisen vorheizen, in jedes Feld eine Kugel legen, das Eisen schließen und backen.", "ca. 2–3 Min. je Füllung", "Die Zeit schwankt je nach Gerät. Die Waffeln sollen braun werden, nicht dunkel. Ob das Eisen gefettet wird, steht in dessen Anleitung."],
        ["6", "Die Waffeln herausnehmen und auf einem Gitter auskühlen lassen. Zusammenhängende Platten erst nach dem Abkühlen auseinanderbrechen.", "", "Warm sind sie noch weich; knusprig werden sie beim Abkühlen."],
        ["7", "In einer gut schließenden Blechdose kühl aufbewahren.", "", "Laut dem Vergleichsrezept bleiben sie so bis zu 4 Wochen knusprig, und der Zimtgeschmack wird mit der Zeit kräftiger."]),
    hin("**Große Menge [Ergänzung]:** Die Mengen auf dem Zettel sind das Doppelte des Vergleichsrezepts – es werden also viele Waffeln. Für die halbe Menge: 250 g Butter, 250 g Zucker, 3 Eier, 500 g Mehl, 1 EL Kakao und die halbe Zimtmenge."),
    abs_("Gut zu wissen – welcher Zimt? [Ergänzung]", [
        "Im Handel ist üblicherweise Cassia-Zimt; er enthält deutlich mehr {{b:cumarine|Cumarin}} als Ceylon-Zimt ([LGL Bayern](" + LGL + ")).",
        "Das Bundesinstitut für Risikobewertung (BfR) nennt 0,1 mg Cumarin je kg Körpergewicht als Menge, die ein Leben lang täglich ohne gesundheitliche Schäden aufgenommen werden kann. Bei Cassia-Zimt mit durchschnittlichem Gehalt entspricht das etwa 2 g Zimt am Tag für einen Erwachsenen (60 kg) und etwa 0,5 g für ein Kleinkind (15 kg).",
        "Hintergrund ist die Leber: Aus der Anwendung als Arzneimittel sind bei empfindlichen Personen Leberschäden durch Cumarin bekannt, die sich in der Regel zurückbilden. Nach Zimtverzehr sind sie laut BfR bisher nicht beschrieben, und eine leichte Überschreitung über ein bis zwei Wochen gilt dort als unbedenklich.",
        "Das BfR rät, Cassia-Zimt maßvoll zu verzehren und bei häufig großen Mengen Ceylon-Zimt zu nehmen ([BfR, Fragen und Antworten zu Cumarin in Zimt](" + BFR + ")). Am Pulver lässt sich die Sorte kaum erkennen; manche Packungen weisen Ceylon-Zimt ausdrücklich aus.",
        "Eigene Rechnung: Mit 80 g Zimt auf rund 2,4 kg Teig stecken 2 g Zimt in etwa " + str(ZIMT_JE_2G) + " g Teig."]))

# ---------- Reiter 2: Spritzgebäck ----------
spritz = R("spritzgebaeck", "Spritzgebäck",
    txt("So steht es auf dem Zettel – nur die Zutaten. Die Zubereitung darunter ist ergänzt [Ergänzung]."),
    {"schmal": True, **tab(["Zutat", "Menge laut Zettel", "Anmerkung"],
        ["Butter", "250 g", "[Ergänzung] weich, zimmerwarm"],
        ["Zucker", "250 g", ""],
        ["Vanillinzucker", "2 P. (Päckchen)", "[Ergänzung] handelsüblich 8 g je Päckchen"],
        ["Eigelb", "3", "[Ergänzung] Größe M; das Eiweiß bleibt übrig"],
        ["Mehl", "500 g", "[Ergänzung] Weizenmehl Type 405"],
        ["Backpulver", "2 TL", "auf dem Zettel „2 Teel.“"],
        ["Milch", "ca. 1 EL", "auf dem Zettel „ca 1 Eßl.“"])},
    illu("spritzgebaeck_leiste", "Butter, Zucker und Eigelb schaumig rühren, Mehl mit Backpulver unterkneten, Teig kalt stellen, durch den Fleischwolf drehen, Stangen, S-Formen und Kränze aufs Blech legen, hellgelb backen"),
    tab(["#", "Schritt [Ergänzung]", "Zeit", "Hinweis"],
        ["1", "Weiche Butter mit Zucker und Vanillinzucker schaumig rühren, dann die Eigelbe nacheinander unterrühren.", "", "Die Butter rechtzeitig aus dem Kühlschrank nehmen."],
        ["2", "Mehl und Backpulver mischen und unterkneten. Die Milch nur zugeben, wenn der Teig zu fest oder bröselig ist.", "", "Das „ca.“ auf dem Zettel deutet darauf hin: Mit der Milch wird die Festigkeit eingestellt."],
        ["3", "Den Teig abgedeckt kalt stellen.", "30–60 Min.", "Für den Fleischwolf soll der Teig fest und kühl sein. Mit dem Spritzbeutel lässt er sich dagegen nur weich verarbeiten – dann gleich weitermachen."],
        ["4", "Den Teig portionsweise durch den Fleischwolf mit Spritzgebäck-Vorsatz drehen. Die Stränge in Stücke schneiden und als Stangen, S-Formen oder Kränze auf ein Blech mit Backpapier legen.", "", "Ohne Fleischwolf geht es mit einer Gebäckpresse oder einem stabilen Spritzbeutel mit großer Sterntülle."],
        ["5", "Im vorgeheizten Ofen auf der mittleren Schiene backen: 175–180 °C Ober-/Unterhitze (Umluft etwa 160 °C).", "10–15 Min. je Blech", "Das Gebäck soll hellgoldgelb sein, nicht braun. In den letzten Minuten danebenbleiben."],
        ["6", "Mit dem Backpapier vom Blech ziehen und auf einem Gitter auskühlen lassen. In einer Blechdose aufbewahren.", "", "Erst ganz ausgekühlt in die Dose geben, sonst wird das Gebäck weich."]),
    hin("**Übrig bleiben 3 Eiweiß [Ergänzung].** Sie passen zu Makronen oder Zimtsternen und lassen sich auch roh einfrieren – mehr zum Verfahren unter {{s:einfrieren|Einfrieren}}."))

# ---------- Reiter 3: Vanillekipferl ----------
kipferl = R("vanillekipferl", "Vanillekipferl",
    txt("So steht es auf dem Zettel – die Zutaten („Menge“) und am linken Rand die doppelte Menge („Rand: doppelt“). Die Zubereitung darunter ist ergänzt [Ergänzung]."),
    {"schmal": True, **tab(["Zutat", "Menge", "Rand: doppelt"],
        ["Gemahlene Mandeln", "50 g", "„200“ ❓"],
        ["Gemahlene Haselnüsse", "50 g", "–"],
        ["Mehl", "280 g", "560"],
        ["Zucker", "70 g", "140"],
        ["Salz", "1 Prise", "–"],
        ["Butter", "200 g", "400"],
        ["Eigelb", "2", "4"],
        ["Vanillinzucker", "5 P. (Päckchen)", "10"],
        ["Puderzucker", "½ Tasse", "1"])},
    txt("**Anmerkungen [Ergänzung]:** Mehl: Weizenmehl Type 405. Butter: kalt, in Stücken. Vanillinzucker: handelsüblich 8 g je Päckchen. Die Größe der Tasse ist nicht angegeben. „Gem.“ auf dem Zettel steht für gemahlen."),
    hin("**Randnotizen:** Links neben der Liste steht jeweils die doppelte Menge (560, 140, 400, 4, 10, 1). Neben den Mandeln steht „200“; zwischen dieser Zahl und „50 gr.“ ist etwas durchgestrichen. Das passt zu Mandeln und Haselnüssen zusammen bei doppelter Menge (2 × 100 g) – sicher ist diese Lesart nicht ❓."),
    hin("**Wofür sind Vanillinzucker und Puderzucker?** Der Zettel sagt es nicht ❓. Naheliegend [Ergänzung]: Beide werden gemischt, und die noch warmen Kipferl werden darin gewendet. So machen es gedruckte Rezepte ([Dr. Oetker](" + OETKER + ")); eines nimmt zum Wälzen allein 6 Päckchen Vanillezucker ([WDR, Die Sendung mit der Maus](" + WDR + ")). Wer mag, gibt ein Päckchen davon in den Teig."),
    illu("vanillekipferl_leiste", "Alles rasch zum Teig verkneten, in Folie kalt stellen, Rollen formen und in Stücke schneiden, zu Hörnchen biegen, hell backen, noch warm in Puderzucker mit Vanillinzucker wenden"),
    tab(["#", "Schritt [Ergänzung]", "Zeit", "Hinweis"],
        ["1", "Mehl, Mandeln, Haselnüsse, Zucker und Salz mischen. Die kalte Butter in Stücken und die Eigelbe dazugeben und alles rasch zu einem glatten Teig verkneten.", "", "Nur kneten, bis der Teig zusammenhält. Wird die Butter dabei zu warm, wird der Teig fettig und reißt beim Formen – Bäcker nennen das „brandig“."],
        ["2", "Den Teig in Folie wickeln und kalt stellen.", "ca. 1 Std.", ""],
        ["3", "Den Teig portionsweise zu fingerdicken Rollen formen, in etwa 5 cm lange Stücke schneiden, die Enden etwas dünner rollen und zu Hörnchen biegen. Auf ein Blech mit Backpapier setzen.", "", "Die Spitzen nicht zu dünn formen, sonst werden sie beim Backen schnell dunkel. Den übrigen Teig so lange im Kühlschrank lassen."],
        ["4", "Im vorgeheizten Ofen auf der mittleren Schiene backen: 180 °C Ober-/Unterhitze (Umluft 160 °C).", "ca. 10–15 Min. je Blech", "Kipferl sollen hell bleiben; nur die Spitzen dürfen leicht Farbe bekommen. Kleine, dünne Kipferl sind früher fertig."],
        ["5", "Puderzucker und Vanillinzucker mischen. Die Kipferl einige Minuten auf dem Blech abkühlen lassen und noch warm vorsichtig in der Mischung wenden.", "", "Direkt aus dem Ofen brechen sie sehr leicht. Wer das Wenden scheut, siebt die Mischung über die warmen Kipferl."],
        ["6", "Auf einem Gitter ganz auskühlen lassen und in einer gut schließenden Dose aufbewahren.", "", "Getrennt von anderen Sorten lagern, damit sie mürbe bleiben und kein fremdes Aroma annehmen."]),
    hin("**Übrig bleiben 2 Eiweiß [Ergänzung]** – zusammen mit dem Spritzgebäck sind es fünf."))

# ---------- Reiter 4: Tipps & Varianten ----------
tipps = R("tipps", "Tipps & Varianten",
    abs_("Zimtwaffeln [Ergänzung]", [
        "**Ohne Zimtwaffeleisen:** Laut einem Pfälzer Rezept geht auch ein Eisen für Bricelets, die dünnen Schweizer Waffeln ([Wochenblatt-Reporter](" + WOCHEN + ")). Ein gewöhnliches Waffeleisen hat tiefere Felder; die Waffeln werden darin dicker und weicher.",
        "**Vorbereiten:** Der Teig wird am Vortag gemacht – die Nacht im Kühlschrank ist ohnehin vorgesehen.",
        "**Andere Rezepturen:** Manche Familienrezepte ersetzen einen Teil des Mehls durch gemahlene Mandeln und geben Rum dazu. Das ergibt eine andere Waffel als die vom Zettel.",
        "**Aufbewahren:** luftdicht und kühl in der Blechdose, laut Vergleichsrezept bis zu 4 Wochen."]),
    abs_("Spritzgebäck [Ergänzung]", [
        "**Teig zu fest für den Spritzbeutel:** esslöffelweise Milch einkneten. **Teig zu weich für den Fleischwolf:** länger kalt stellen.",
        "**Schokolade:** Die ausgekühlten Enden in geschmolzene Kuvertüre tauchen und auf Backpapier fest werden lassen.",
        "**Nüsse:** Das Grundrezept lässt sich mit gemahlenen Nüssen abwandeln; sie ersetzen dann einen Teil des Mehls.",
        "**Gleichmäßig backen:** Stücke gleicher Dicke auf ein Blech legen – dünne Kränze und dicke Stangen bräunen unterschiedlich schnell."]),
    abs_("Vanillekipferl [Ergänzung]", [
        "**Nur eine Nusssorte:** 100 g gemahlene Mandeln ergeben hellere, mildere Kipferl, 100 g Haselnüsse kräftigere.",
        "**Teig bröselt beim Formen:** kurz in der Hand anwärmen und zusammendrücken. **Teig klebt:** zurück in den Kühlschrank.",
        "**Vanille:** Vanillinzucker enthält den Aromastoff Vanillin, Bourbon-Vanillezucker gemahlene echte Vanille. Beides funktioniert.",
        "**Doppelte Menge:** Sie steht schon als Randnotiz auf dem Zettel – siehe Reiter „Vanillekipferl“."]),
    abs_("Übrige Eiweiße [Ergänzung]", [
        "Spritzgebäck und Vanillekipferl brauchen zusammen 5 Eigelb – 5 Eiweiß bleiben übrig.",
        "Sie passen zu Makronen und zu Zimtsternen, die auf dem Zettel als Nächstes stehen.",
        "Eiweiß lässt sich roh einfrieren; mehr zum Verfahren unter {{s:einfrieren|Einfrieren}}."]),
    tab(["Problem [Ergänzung]", "Ursache", "Abhilfe"],
        ["Zimtwaffeln quellen aus dem Eisen", "Kugeln zu groß", "kleinere Kugeln formen und erst eine Probe backen"],
        ["Zimtwaffeln werden nicht knusprig", "zu kurz gebacken oder noch warm verpackt", "etwas länger backen; erst ganz ausgekühlt in die Dose geben"],
        ["Zimtwaffeln schmecken bitter", "zu dunkel gebacken", "kürzer backen oder eine niedrigere Stufe wählen"],
        ["Spritzgebäck verliert die Rillen", "Teig zu warm oder zu weich", "Teig und geformte Stücke vor dem Backen kalt stellen"],
        ["Spritzgebäck lässt sich nicht spritzen", "Teig zu fest oder zu kalt", "kurz bei Zimmertemperatur stehen lassen, etwas Milch einkneten"],
        ["Kipferl zerlaufen", "Teig zu warm aufs Blech gekommen", "geformte Kipferl vor dem Backen 10–15 Min. kühlen"],
        ["Kipferl zerbrechen beim Wenden", "zu heiß angefasst", "einige Minuten abkühlen lassen oder die Zuckermischung darübersieben"]))

# ---------- Reiter 5: Warum es klappt ----------
chemie = R("chemie", "Warum es klappt",
    {**tab(["Vergleich", "Zimtwaffeln", "Spritzgebäck", "Vanillekipferl"],
        ["Butter : Zucker : Mehl", "1 : 1 : 2", "1 : 1 : 2", "1 : 0,35 : 1,4"],
        ["Butter am Teig", "ca. %d %%" % ant["Zimtwaffeln"], "ca. %d %%" % ant["Spritzgebäck"], "ca. %d %%" % ant["Vanillekipferl"]],
        ["Ei", "6 ganze Eier", "3 Eigelb", "2 Eigelb"],
        ["Lockerung", "keine", "Backpulver", "keine"],
        ["Besonderes", "Zimt und Kakao; zwischen zwei heißen Platten gebacken", "etwas Milch; durch Fleischwolf oder Tülle geformt", "100 g Nüsse; warm in Zucker gewendet"]), "stapel": True},
    {"typ": "balken", "titel": "📊 Butteranteil am Teig – in Prozent", "einheit": "%", "dez": 0,
     "zeilen": [["Zimtwaffeln", ant["Zimtwaffeln"]], ["Spritzgebäck", ant["Spritzgebäck"]], ["Vanillekipferl", ant["Vanillekipferl"]]],
     "quelle": "Eigene Rechnung aus den Mengen des Rezeptzettels [Ergänzung]",
     "hinweis": "Angesetzt: Ei ohne Schale 55 g, Eigelb 19 g, Päckchen Vanillinzucker 8 g, Zimt 80 g, Kakao 15 g, Backpulver 6 g, Milch 15 g. Bei den Kipferln ohne den Zucker zum Wenden."},
    abs_("Drei Mürbeteige [Ergänzung]", [
        "Alle drei Teige bestehen vor allem aus Butter, Zucker und Mehl und enthalten kaum Wasser. Das Fett legt sich um die Mehlteilchen; so kann sich nur wenig Klebernetz aus {{b:gluten|Gluten}} bilden. Das Gebäck wird mürbe statt zäh.",
        "Je mehr Butter im Verhältnis zum Mehl, desto zarter und zerbrechlicher: Die Vanillekipferl haben den höchsten Butteranteil, und die Nüsse bringen weiteres Fett mit. Deshalb brechen sie warm so leicht.",
        "Zimtwaffeln und Spritzgebäck haben dasselbe Grundverhältnis 1 : 1 : 2. Den Unterschied machen Ei, Gewürze und die Art des Backens."]),
    abs_("Ganzes Ei oder nur Eigelb [Ergänzung]", [
        "Eiklar besteht fast nur aus Wasser und Eiweiß; es bindet und macht Gebäck fester. Eigelb bringt Fett und Lecithin mit, das Fett und Wasser verbindet – der Teig wird geschmeidig, das Gebäck zart und gelb.",
        "Die Zimtwaffeln nehmen ganze Eier: Die dünne Waffel braucht Bindung, damit sie hart und knusprig wird. Spritzgebäck und Kipferl nehmen nur das Eigelb und bleiben mürbe."]),
    abs_("Warum der Teig in die Kälte muss [Ergänzung]", [
        "Butter wird bei Zimmertemperatur weich und schmilzt ab etwa 30 °C. Kalter Teig hält seine Form: Rillen, Hörnchen und Kugeln bleiben erhalten, bis die Hitze sie festbackt.",
        "In der Ruhezeit nimmt das Mehl die wenige Feuchtigkeit auf, und der Teig klebt weniger. Beim Zimtwaffel-Teig verteilen sich über Nacht außerdem die Aromen von Zimt und Kakao."]),
    abs_("Was im Waffeleisen passiert [Ergänzung]", [
        "Die Teigkugel wird zwischen zwei heißen Platten flach gedrückt und von beiden Seiten zugleich gebacken. In zwei bis drei Minuten verdampft fast das ganze Wasser.",
        "Zucker und Eiweiß bräunen dabei (Karamellisierung und Maillard-Reaktion) – daher Farbe und Röstaroma. Beim Abkühlen erstarren Zucker und Fett: Die Waffel wird hart und knusprig.",
        "Weil der Teig fest ist und kein Backpulver enthält, bleibt das eingeprägte Muster der Platten scharf."]),
    abs_("Backpulver im Spritzgebäck [Ergänzung]", [
        "Backpulver setzt in der Ofenhitze Kohlendioxid frei. Die kleinen Gasbläschen lockern den dichten Teig etwas auf – das Gebäck wird feiner und weniger hart.",
        "Zu viel davon ließe die Rillen verlaufen."]),
    abs_("Warum warm wenden? [Ergänzung]", [
        "An der warmen Oberfläche haftet der Zucker gut; an ausgekühlten Kipferln fällt er großteils wieder ab.",
        "Ganz heiß sind die Kipferl aber noch weich, weil die Butter flüssig ist. Erst beim Abkühlen wird das Gebäck stabil – deshalb einige Minuten warten."]))

# ---------- Reiter 6: Quellen ----------
quellen = R("quellen", "Quellen",
    q(["Handgeschriebener Rezeptzettel: Zimtwaffeln, Spritzgebäck, Vanillekipferl (drei Fotos des Nutzers vom 06.12.2026; nur Zutatenlisten, bei den Vanillekipferln dazu Randnotizen mit der doppelten Menge)", ""],
      ["lecker.de: Zimtwaffeln – so gelingt das Traditionsgebäck (Vergleichsrezept mit halber Menge und 40 g Zimt; Kühlzeit, Kugelgröße, Backzeit, Aufbewahrung; beliebt im Saarland und in der Pfalz)", LECKER],
      ["Wochenblatt-Reporter: Zimtwaffeln wie früher (Teig über Nacht kühlen, walnussgroße Kugeln, Bricelet-Eisen als Ersatz; Rezeptur mit Mandeln und Rum)", WOCHEN],
      ["REWE Rezepte: Klassisches Spritzgebäck (175–180 °C Ober-/Unterhitze, 10–15 Min., leicht goldgelb)", REWE],
      ["utopia.de: Spritzgebäck-Rezept (Fleischwolf, Spritzbeutel mit großer Sterntülle oder Gebäckpresse; Teig für den Fleischwolf kühlen; Abwandlung mit gemahlenen Nüssen)", UTOPIA],
      ["Bayerischer Bauernverband: Rezeptsammlung Spritzgebäck, PDF (Teig mindestens 1 Std. kühlen; Fleischwolf oder Kekspresse)", BBV],
      ["Dr. Oetker (Schweiz): Klassische Vanillekipferl, PDF (180 °C Ober-/Unterhitze, 160 °C Heißluft; warme Kipferl in Puderzucker mit Vanillezucker wenden)", OETKER],
      ["Lidl: Rezeptkarte „Omas Vanillekipferl“, PDF (Ruhezeit ca. 1 Std., Backzeit ca. 10–15 Min., Vanillinzucker je 8 g, warm sehr zerbrechlich)", LIDL],
      ["ALDI SÜD: Vanillekipferl (Spitzen nicht zu dünn formen)", ALDI],
      ["WDR, Die Sendung mit der Maus: Vanillekipferl, PDF (6 Päckchen Vanillezucker zum Wälzen)", WDR],
      ["Bundesinstitut für Risikobewertung (BfR): Fragen und Antworten zu Cumarin in Zimt und anderen Lebensmitteln (FAQ vom 27.09.2012, aktualisiert)", BFR],
      ["Bayerisches Landesamt für Gesundheit und Lebensmittelsicherheit (LGL): Cumarin in Zimt und zimthaltigen Lebensmitteln", LGL]),
    txt("Zutaten und Mengen stammen vom Rezeptzettel; „gr.“, „Eßl.“, „Teel.“ und „P.“ sind als g, EL, TL und Päckchen wiedergegeben. Der Zettel enthält keine Zubereitung, keine Temperaturen und keine Zeiten. Alles mit [Ergänzung] Markierte – Arbeitsschritte, Backzeiten, Tipps, Problemtabelle, Backchemie und die Rechnung zum Butteranteil – stammt aus allgemeinem Backwissen und den genannten Quellen. ❓ markiert, was auf dem Zettel offen bleibt: die Größe der Zimt-Päckchen, die Zahl „200“ am Rand und die Verwendung von Vanillinzucker und Puderzucker bei den Kipferln. Das vierte Rezept des Zettels, „Zimtsterne“, ist auf den Fotos abgeschnitten und nicht übernommen."))

e = {"id": "weihnachtsplaetzchen", "nr": "R-25", "titel": "Weihnachtsplätzchen: Zimtwaffeln, Spritzgebäck, Vanillekipferl",
    "illu": "weihnachtsplaetzchen_bild", "fotos": [],
    "text": "Drei Weihnachtsplätzchen von einem handgeschriebenen Rezeptzettel: Zimtwaffeln aus dem Zimtwaffeleisen, wie sie im Saarland und in der Pfalz Tradition haben, dazu Spritzgebäck und Vanillekipferl. Der Zettel nennt nur die Zutaten – die Zubereitung ist ergänzt.",
    "stichworte": ["Zimtwaffeln", "Zimtwaffel", "Zimtwaffeleisen", "Spritzgebäck", "Vanillekipferl", "Kipferl", "Plätzchen", "Weihnachtsplätzchen", "Weihnachtsbäckerei", "Weihnachten", "Advent", "Kekse", "Gebäck", "Mürbeteig", "Zimt", "Cumarin", "Kakao", "Vanillinzucker", "Puderzucker", "Mandeln", "Haselnüsse", "Fleischwolf", "Saarland", "Pfalz", "Rezeptzettel", "Zimtsterne", "backen"],
    "pflanzen": [],
    "kurz": "Zimtwaffeln: 500 g Butter, 500 g Zucker, 6 Eier, 1 kg Mehl, 1–2 EL Kakao, 6 Päckchen Zimt – Teig über Nacht kühlen, walnussgroße Kugeln im Zimtwaffeleisen ca. 2–3 Min. backen. Spritzgebäck: 250 g Butter, 250 g Zucker, 2 Päckchen Vanillinzucker, 3 Eigelb, 500 g Mehl, 2 TL Backpulver, ca. 1 EL Milch – durch den Fleischwolf drehen, bei 175–180 °C 10–15 Min. backen. Vanillekipferl: je 50 g gemahlene Mandeln und Haselnüsse, 280 g Mehl, 70 g Zucker, 1 Prise Salz, 200 g Butter, 2 Eigelb – bei 180 °C 10–15 Min. backen, warm in 5 Päckchen Vanillinzucker und ½ Tasse Puderzucker wenden. Die Zutaten stehen so auf dem Zettel, die Zubereitung ist ergänzt [Ergänzung].",
    "steckbrief": [
        ["Sorten", "Zimtwaffeln · Spritzgebäck · Vanillekipferl"],
        ["Vorlage", "handgeschriebener Rezeptzettel, nur Zutatenlisten; „Zimtsterne“ folgt darauf, ist auf den Fotos aber abgeschnitten"],
        ["Kühlzeit", "[Ergänzung] Zimtwaffel-Teig am besten über Nacht; Spritzgebäck 30–60 Min.; Vanillekipferl ca. 1 Std."],
        ["Backen", "[Ergänzung] Zimtwaffeln im Zimtwaffeleisen ca. 2–3 Min. · Spritzgebäck 175–180 °C, 10–15 Min. · Vanillekipferl 180 °C, 10–15 Min. (jeweils Ober-/Unterhitze)"],
        ["Geräte", "[Ergänzung] Zimtwaffeleisen; Fleischwolf mit Spritzgebäck-Vorsatz, Gebäckpresse oder Spritzbeutel; Backblech, Backpapier, Gitter, Blechdosen"],
        ["Übrig bleibt", "5 Eiweiß (3 vom Spritzgebäck, 2 von den Kipferln)"],
        ["Aufbewahrung", "[Ergänzung] ausgekühlt in gut schließenden Blechdosen, jede Sorte für sich"],
        ["Quelle", "Rezeptzettel (drei Fotos des Nutzers vom 06.12.2026)"]],
    "reiter": [zimt, spritz, kipferl, tipps, chemie, quellen]}
os.makedirs('/home/claude/scratch/plaetzchen', exist_ok=True)
json.dump(e, open('/home/claude/scratch/plaetzchen/weihnachtsplaetzchen.json', 'w'), ensure_ascii=False)
print('ok', {k: (t["summe"], ant[k]) for k, t in teig.items()})
