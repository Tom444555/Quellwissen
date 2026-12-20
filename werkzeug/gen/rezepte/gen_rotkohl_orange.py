"""R-20 Rotkohl: zweites Rezept „Mit Orange & Preiselbeeren“ als eigener Reiter (nach Bildschirmfotos von Tom, 13.12.2026).
Wiederholbar. Vorher einmal: python3 werkzeug/zeichnung_einbauen.py werkzeug/z_rotkohl_orange.js
Aufruf aus dem Repo-Hauptordner: python3 werkzeug/gen/rezepte/gen_rotkohl_orange.py"""
import json, os, re, sys
sys.path.insert(0, 'werkzeug'); from bausteine import *
Q = os.environ.get('QW_Q', 'quelle/gruenwissen.html')
QUELLE = ["Rezeptseite „Rotkohl Rezept“ (Blog „Einfach Geschmack“, Adresse endet auf …chmack-blog.de; Bildschirmfotos des Nutzers vom 13.12.2026 – genaue Adresse nicht sichtbar ❓)", ""]

orange = R("orange", "Mit Orange & Preiselbeeren",
    txt("Eine fruchtige Variante ohne Rotwein: Orangen- und Apfelsaft statt Wein, Balsamico statt Apfelessig, Wacholder und Zimt im Teesieb, zum Schluss Preiselbeergelee. Nach einer Rezeptseite aus dem Netz (Bildschirmfotos); was dort nicht steht, ist als [Ergänzung] markiert."),
    illu("rotkohl_orange_leiste", "Kohl schneiden und mit Salz massieren, Zwiebeln anbraten, Zucker karamellisieren und mit Balsamico ablöschen, Säfte und Gewürze dazu, Kohl köcheln, zum Schluss Preiselbeergelee"),
    dict(tab(["Zutat", "Menge", "Angabe der Vorlage"],
        ["Rotkohl", "1 Kopf", "[Ergänzung: etwa 1–1,5 kg]"],
        ["Zwiebeln", "2", ""],
        ["Öl", "zum Anbraten", "oder Gänseschmalz"],
        ["Zucker", "1 EL", ""],
        ["Balsamicoessig", "1 guter Schuss", "[Ergänzung: etwa 2–3 EL]"],
        ["Orangensaft", "150 ml", ""],
        ["Apfelsaft", "150 ml", ""],
        ["Wasser", "200 ml", "oder mehr, nach Belieben"],
        ["Wacholderbeeren", "2", ""],
        ["Lorbeerblatt", "1", ""],
        ["Zimtstange", "1", ""],
        ["Nelken", "5", ""],
        ["Preiselbeergelee", "3–5 EL", ""],
        ["Apfelwürfel", "ein paar", "optional"],
        ["Salz", "zum Massieren", "steht nur in der Zubereitung; Menge fehlt ❓ [Ergänzung: etwa 1 TL]"]), schmal=True),
    tab(["#", "Schritt", "Zeit", "Hinweis [Ergänzung]"],
        ["1", "Äußere Blätter abnehmen, den Kohl vierteln, Strunk herausschneiden und den Kohl in feine Streifen schneiden. Die Streifen mit Salz durchkneten, damit sie weicher werden. Tipp der Vorlage: Messer oder Hobel nehmen und auf die Kleidung achten – Rotkohl färbt stark.", "", "Mit den Händen 1–2 Min. kräftig massieren, Handschuhe schützen vor lila Fingern."],
        ["2", "Zwiebeln in Halbringe schneiden und in heißem Öl oder Gänseschmalz anbraten.", "ca. 5 Min.", "Großer Topf mit Deckel; mittlere Hitze."],
        ["3", "Zucker dazugeben und die Zwiebeln karamellisieren lassen, dann mit Balsamicoessig ablöschen.", "2–3 Min.", "Dabeibleiben und rühren – Zucker wird schnell zu dunkel und bitter."],
        ["4", "Orangensaft, Apfelsaft und Wasser angießen. Wacholder, Lorbeer, Zimtstange und Nelken in ein Teesieb geben und in den Topf legen.", "", "Wacholderbeeren vorher leicht andrücken. Ein Teeei oder Gewürzsäckchen geht genauso."],
        ["5", "Den vorbereiteten Rotkohl in den Topf geben und köcheln lassen, bis er so weich ist, wie man ihn mag.", "1–2 Std.", "Deckel drauf, kleine Hitze, ab und zu umrühren; wird es zu trocken, etwas Wasser nachgießen."],
        ["6", "Zum Schluss Preiselbeergelee unterrühren, nach Belieben Apfelwürfel dazugeben. Kurz vor dem Servieren die Gewürze herausnehmen.", "", "Mit Salz, etwas Balsamico oder Gelee abschmecken: mehr Gelee macht ihn süßer, mehr Essig frischer."]),
    hin("**Was auf den Bildschirmfotos fehlt ❓:** die Zahl der Portionen und die Kochzeit insgesamt, die Menge Salz und der Satz vor „… super vorbereiten.“ (vermutlich: Rotkohl lässt sich gut vorbereiten) sowie der Abschnitt „Notizen“ unter dem Rezept-Video."),
    dict(tab(["⚖️ Vergleich", "Wie von Oma (Reiter „Rezept“)", "Mit Orange & Preiselbeeren"],
        ["Flüssigkeit", "100 ml Rotwein oder Traubensaft", "150 ml Orangensaft, 150 ml Apfelsaft, 200 ml Wasser"],
        ["Säure", "2 EL Apfelessig, Äpfel", "Balsamico, Orangensaft"],
        ["Süße", "2 EL Zucker", "1 EL Zucker, 3–5 EL Preiselbeergelee"],
        ["Gewürze", "Lorbeer, Nelken, Piment", "Lorbeer, Nelken, Wacholder, Zimt (im Teesieb)"],
        ["Kochzeit", "60–90 Min.", "1–2 Std."],
        ["Geschmack [Ergänzung]", "kräftig, würzig", "fruchtig, weihnachtlich"]), stapel=True))

h = open(Q).read(); m = re.search(r'(<script type="application/json" id="daten">)(.*?)(</script>)', h, re.S); d = json.loads(m.group(2))
e = next(x for x in d['rezepte'] if x['id'] == 'rotkohl')
e['reiter'] = [r for r in e['reiter'] if r['id'] != 'orange']
i = next(n for n, r in enumerate(e['reiter']) if r['id'] == 'rezept'); e['reiter'].insert(i + 1, orange)
qb = next(b for r in e['reiter'] if r['id'] == 'quellen' for b in r['bloecke'] if b.get('typ') == 'quellen')
qb['eintraege'] = [x for x in qb['eintraege'] if not x[0].startswith('Rezeptseite „Rotkohl Rezept“')] + [QUELLE]
sb = [z for z in e.get('steckbrief', []) if z[0] != 'Zweites Rezept']
sb.append(['Zweites Rezept', 'Mit Orange & Preiselbeeren (Säfte statt Rotwein, 1–2 Std. köcheln) – eigener Reiter'])
e['steckbrief'] = sb
h = h[:m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + h[m.end(2):]
zeile = "  {d:'2026-12-13', t:'Rotkohl mit Orange & Preiselbeeren', k:'R-20 Rotkohl hat ein zweites Rezept: mit Orangen- und Apfelsaft statt Rotwein, Wacholder und Zimt im Teesieb, zum Schluss Preiselbeergelee – mit Bildleiste und Vergleich der beiden Rezepte.', h:'#r-rotkohl-orange', art:'Inhalt'},\n"
h = re.sub(r"  \{d:'2026-12-13', t:'Rotkohl mit Orange[^\n]*\n", '', h)
j = h.index('<script id="qw-konfig">'); a = re.search(r"\n(  \{d:'[\d-]+',\s*t:)", h[j:]); p = j + a.start() + 1; h = h[:p] + zeile + h[p:]
open(Q, 'w').write(h); print('R-20:', [r['id'] for r in e['reiter']])
