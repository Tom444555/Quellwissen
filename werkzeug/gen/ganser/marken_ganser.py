"""A-04 Ganser: Marken an den Abgleich-Punkten der Folgen `video` ({ungeskriptet}) und `giganten` (04.12.2026).
Jeder Punkt einzeln gelesen. Aufruf aus dem Repo-Hauptordner:  python3 werkzeug/gen/ganser/marken_ganser.py"""
import sys; sys.path.insert(0, 'werkzeug/vorlagen'); from marken_lib import marken

# ---------- {ungeskriptet}-Gespräch ----------
M = {
 "Merz habe die Schuldenbremse": "g",        # Beschluss des alten Bundestags nach der Wahl belegt; „No Go“ ist Wertung
 "Gekündigte Säle": "t",                     # Dortmund belegt, Moers nicht gefunden
 "Eine UN-Untersuchung spricht von Genozid": "g",
 "Die USA bzw. Bidens Umfeld sprengten Nord Stream": "u",   # Ermittlungen richten sich gegen ukrainische Verdächtige
 "Deutschland habe „50 Milliarden“": "t",    # Militärhilfe 57,8 Mrd., dazu 45,7 Mrd. zivil
 "Die PUK entdeckte 1990": "t",              # P-26 belegt; BND/„Harpoon“ nicht gefunden
 "Eisenhower wollte Castro stürzen": "g",
 "Lösung der Kubakrise": "g",
 "Der UN-Sicherheitsrat hat „zehn": "u",     # 15 Mitglieder (damals 11)
 "Die CIA habe Kennedy 1963 getötet": "u",   # keine amtliche Untersuchung stellte das fest
 "Die Maidan-Schüsse am 20.02.2014": "t",    # Schüsse auf Polizisten aus dem Konservatorium beschrieben; „False Flag“ nicht festgestellt
 "Die CIA verübte in Italien Anschläge": "t",# Ordine Nuovo und Ablenkung belegt; Täterschaft der CIA nicht
 "Biden sei „dement“": "t",                  # keine Diagnose; Hur: schlechtes Gedächtnis; Arzt: amtsfähig
 "Trump „bestraft“ die Schweiz": "g",
 "Task Force Dragon in Wiesbaden": "t",      # belegt; „mehr als 300“ statt 3000 Interviews
 "Bukarest 2008: Bush wollte Ukraine und Georgien": "g",
 "Hegseth erklärte im Februar 2025": "g",
 "Im Ukrainekrieg gebe es „über eine Million“ Tote": "u",   # Schätzung meint Tote und Verwundete
 "Die Zusage, die NATO nicht nach Osten": "t",
 "Die USA zahlen 900 Mrd. Dollar Zinsen": "g",
 "BRICS: „bald zehn“": "t",                  # elf Vollmitglieder; 3 Mrd. passt
 "500.000 sowjetische Soldaten": "g",
 "George Friedman sagte 2015": "o",          # Auftritt belegt, Wortlaut nicht geprüft
 "Die CIA stürzte 1953": "g",
 "Der Church-Ausschuss fand Mordpläne": "g",
 "WTC 7 wurde gesprengt": "u",
 "2025 sagte ein republikanischer Senator": "t",   # er brachte eine Sprengung ins Spiel
 "Put-Optionen auf American und United": "u",
}
TOP = ["Die USA bzw. Bidens Umfeld sprengten Nord Stream", "Die PUK entdeckte 1990", "Lösung der Kubakrise", "Task Force Dragon in Wiesbaden",
       "Bukarest 2008: Bush wollte Ukraine und Georgien", "Die Zusage, die NATO nicht nach Osten", "Die USA zahlen 900 Mrd. Dollar Zinsen", "WTC 7 wurde gesprengt"]
THEMA = {"Deutschland habe „50 Milliarden“": "Ukrainekrieg & NATO", "Die Maidan-Schüsse am 20.02.2014": "Ukrainekrieg & NATO",
         "Die Zusage, die NATO nicht nach Osten": "Ukrainekrieg & NATO", "Trump „bestraft“ die Schweiz": "Weltordnung: China, BRICS, Westen",
         "Der Church-Ausschuss fand Mordpläne": "Geheimdienste & Geheimarmeen"}
KURZ = ["**Geheimdienste:** Ganser erzählt von Geheimarmeen (P-26, Gladio), Mordplänen gegen Castro und der Kubakrise. Vieles ist durch Akten und Untersuchungen belegt; eine Täterschaft der CIA bei Kennedy und in Italien stellte keine amtliche Untersuchung fest.",
        "**Ukrainekrieg:** Die Wurzel sei der NATO-Gipfel in Bukarest 2008; die Task Force Dragon in Wiesbaden habe Zieldaten geliefert (laut New York Times belegt). Er schlägt Neutralität der Ukraine, ein Ende der Sanktionen und Gebietsabtretungen vor [seine Sicht]; Ben widerspricht.",
        "**Weltordnung:** Der Westen sei in der Krise, China und Russland rückten in den BRICS zusammen [seine Sicht]. Dass die USA so viel für Zinsen zahlen wie fürs Militär, deckt sich mit den Haushaltsdaten.",
        "**Nord Stream und 9/11:** Die USA hätten Nord Stream gesprengt, WTC 7 sei gesprengt worden [seine Sicht]. Die Ermittler und die Behörde NIST kommen zu anderen Ergebnissen."]
DAZU = [("China und Russland – Sprachraum", "Zahl der NATO-Mitglieder"), ("BRICS und Chinas Aufstieg", "Bevölkerung 2023"), ("Westen in der Krise", "USA")]
marken('ganser', 'video', M, TOP, THEMA, KURZ, DAZU)

# ---------- Kampf der Giganten ----------
M = {
 "Am 04.02.2022 lehnten Putin und Xi": "g",
 "Die USA haben Nord Stream gesprengt": "u",      # Anklage gegen einen Ukrainer; Auftraggeber offen
 "Gaza: Ganser spricht von Genozid": "t",         # UN-Kommission ja; Urteil des IGH liegt nicht vor
 "China hat nur einen Militärstützpunkt": "t",    # Dschibuti belegt; „nur einen“ nicht geprüft
 "Libyen 2011": "g",
 "Taiwan saß bis 1971": "g",
 "Iran zerstörte AWACS-Flugzeuge": "t",           # ein Flugzeug zerstört, weitere beschädigt
 "Baker sicherte Gorbatschow 1990": "t",          # Zusicherungen belegt; Reichweite strittig, kein Vertrag
 "Bukarest 2008: Bush wollte die Ukraine einladen": "g",
 "Maidan 2014: Putsch": "t",                      # Urteil gegen Berkut; Bewaffnete im Hotel Ukraina festgestellt, Schützen ungeklärt
 "Istanbul März 2022": "t",                       # Entwürfe belegt; Scheitern nicht allein auf Johnson zurückzuführen
 "Eine RAND-Studie wollte Russland": "g",
 "Kennan nannte die NATO-Osterweiterung": "g",
 "CIA-Direktor Brennan flog 2014": "t",           # Besuch bestätigt; Anordnung der Operation nicht belegt
 "1953 stürzten CIA und MI6": "g",
 "Der Westen unterstützte Saddam": "g",
 "China liefert dem Iran über Beidou": "u",       # die Quelle berichtet Vermutungen, keine Lieferung von Zielkoordinaten
 "„Task Force Dragon“ in Wiesbaden": "g",
 "Schweiz übernahm am 28.02.2022": "g",
 "Neutralitätsinitiative": "g",
}
TOP = ["Am 04.02.2022 lehnten Putin und Xi", "Die USA haben Nord Stream gesprengt", "China hat nur einen Militärstützpunkt", "Baker sicherte Gorbatschow 1990",
       "Maidan 2014: Putsch", "Istanbul März 2022", "Kennan nannte die NATO-Osterweiterung", "China liefert dem Iran über Beidou"]
THEMA = {"Iran zerstörte AWACS-Flugzeuge": "Iran", "„Task Force Dragon“ in Wiesbaden": "Ukraine & NATO", "Libyen 2011": "Giganten & Weltordnung"}
KURZ = ["**These:** Die Welt sei seit 2022 multipolar; die USA hätten mit ihrer Politik Russland und China in ein Bündnis getrieben [seine Sicht].",
        "**China und Taiwan:** China setze auf Handel statt Krieg; Taiwan und die Ukraine seien „Frontstaaten“ zwischen Giganten. Er rät zu friedlicher Koexistenz und Neutralität.",
        "**Ukrainekrieg:** Die russische Invasion 2022 sei illegal; Ursachen sieht er auch in der NATO-Osterweiterung, in Bukarest 2008 und im Maidan 2014 – jede Seite trage Teilschuld [seine Sicht].",
        "**Iran und Schweiz:** Der Krieg seit dem 28.02.2026 sei nur mit der Geschichte seit 1953 zu verstehen. In der Schweiz stimmte er für die Neutralitätsinitiative; 70,2 % lehnten sie ab."]
DAZU = [("Anlass des Buchs: drei Giganten", "Bevölkerung 2025"), ("Von Mao zur „Werkbank der Welt“", "BIP nach Kaufkraft"),
        ("Die multipolare Welt ist da", "Militärausgaben 2025"), ("Was China und Russland eint", "Handel zwischen China")]
marken('ganser', 'giganten', M, TOP, THEMA, KURZ, DAZU)
