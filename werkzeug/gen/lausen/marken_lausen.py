"""A-09 Tom Lausen: Marken an den Abgleich-Punkten der Videos `manova`, `fragen` und `enquete` (04.12.2026).
Jeder Punkt einzeln gelesen; im Zweifel „teils“ oder „offen“. Kein Urteil, wer Recht hat.
Aufruf aus dem Repo-Hauptordner (wiederholbar):  python3 werkzeug/gen/lausen/marken_lausen.py"""
import sys; sys.path.insert(0, 'werkzeug/vorlagen'); from marken_lib import marken

# ---------- Manova-Gespräch (14 Punkte) ----------
M = {
 "Besetzung: CDU etwa zehn": "g",             # Bundestag nennt dieselben Größen
 "Ein Erkenntnisgewinn": "u",                 # Bundestag beschreibt ein anderes Ziel; Sachverständige verteidigten die Maßnahmen
 "Fünf Minuten für Frage und Antwort": "t",   # Fünf-Minuten-Regel beschrieben; „24 Sitzungen“ nicht nachgezählt
 "Michael Müller prüft": "g",                 # früherer Regierender Bürgermeister, von der SPD als Sachverständiger benannt
 "Die Runde aus Kanzlerin": "o",              # Anhörung belegt, Aussagen der Juristen nicht nachgelesen
 "Das Protokoll gab die Antwort": "o",        # nicht prüfbar
 "Ohne die Risikobewertung": "t",             # fehlende Erinnerung berichtet; Zusammenhang mit einer Absprache zurückgewiesen
 "Die frühere ECDC-Direktorin": "o",          # nicht öffentliche Sitzung
 "Die staatlichen Maßnahmen": "u",            # RKI-Analyse 2023: Maßnahmen trugen wesentlich zur Eindämmung bei
 "Hitzetote gehen eher": "o",                 # RKI schätzt aus Sterbe- und Temperaturdaten; seine Auswertung nicht geprüft
 "Spahn sagte": "g",                          # Berichte über die Anhörung geben ihn so wieder
 "Die 2G-Regeln": "t",                        # Studie und PEI-Schreiben nicht geprüft; Datenlücken beim PEI belegt
 "Das Papier des Innenministeriums": "u",     # Bundesregierung: Arbeit einer Wissenschaftlergruppe ohne Zielvorgaben
 "Die Medien waren": "o",                     # er nennt selbst eine Sitzung zu den Medien; Tagesordnung nicht geprüft
}
TOP = ["Ein Erkenntnisgewinn", "Fünf Minuten für Frage und Antwort", "Das Protokoll gab die Antwort", "Ohne die Risikobewertung",
       "Die staatlichen Maßnahmen", "Spahn sagte"]
THEMA = {"Michael Müller prüft": "Kommission & Buch"}
KURZ = ["**Kommission:** 28 Mitglieder, monatliche Sitzungen bis Juli 2027, fünf Minuten für Frage und Antwort. Lausen sieht darin ein Format, das zusammenhängende Kritik verhindert [seine Sicht]; die Besetzung deckt sich mit den Angaben des Bundestages.",
        "**Nicht öffentlich:** In Kleingruppen könne er genauer nachfragen – daraus stammt der Kern des Buchs. Eine Antwort sei im Protokoll falsch wiedergegeben und die Tonaufnahme gelöscht worden; das ließ sich hier nicht prüfen ❓.",
        "**RKI und Risikobewertung:** Der RKI-Präsident habe sich nicht erinnern können, wo die Hochstufung im März 2020 entschieden wurde. Dass er sich an seinen Aufenthaltsort am 15. März 2020 nicht erinnerte, berichten auch Ärzteblatt und Berliner Zeitung; einen Zusammenhang mit einer Absprache wies er laut Bundestag zurück.",
        "**Impfung und Ziel:** Als stärksten Fund nennt er Spahns Aussage, bei der Impfung sei es nie um Fremdschutz gegangen. Sein Ziel ist ein genaues Gegenprotokoll, bevor der Abschlussbericht erscheint."]
DAZU = [("Spielregeln: Enquete statt Untersuchungsausschuss", "Wer"), ("24 Sitzungen und fünf Minuten", "Rechenbeispiel"),
        ("Thüringen – und sein Fazit", "Hitzebedingte")]
marken('lausen', 'manova', M, TOP, THEMA, KURZ, DAZU)

# ---------- Vortrag „Fragen bleiben“ (12 Punkte) ----------
M = {
 "Die Enquete-Kommission ist nicht fähig": "t",   # Auftrag laut Bundestag; über die Arbeit gibt es unterschiedliche Urteile
 "In der Bundestagsverwaltung": "o",              # nicht geprüft
 "2020 kamen in Deutschland": "g",                # Destatis: rund 2,5 Mio. Fälle weniger, Auslastung 68,8 % statt 77,2 %
 "In einer Pandemie wären": "u",                  # Statistikämter: Rückgang als Folge von Freihalten und Verschieben
 "Schweden hatte fast keine": "t",                # kein Lockdown, aber Regeln; Klinikbelegung ohne geprüfte Quelle
 "Pandemiepläne sahen Appelle": "o",              # Pläne beschreiben Stufen von Maßnahmen; nicht im Einzelnen abgeglichen
 "RKI-Protokoll 18.3.2020": "o",                  # Protokolle öffentlich; Wortlaut nicht gegen das Original geprüft
 "Die Mobilität war schon": "t",                  # etwa 40 % weniger Fahrten ab Mitte März belegt; Anstieg danach nicht geprüft
 "Im Szenarienpapier": "g",                       # über eine Million Tote und 1,2 % stehen im Papier; Kalibrieren laut NOS aus den E-Mails
 "Best-Case-Modell": "o",                         # E-Mail nicht im Original geprüft; das Papier nennt rund 12.000
 "Eine RKI-Modellierung": "o",                    # keine Quelle gefunden
 "Erwartete Tote ohne Lockdown": "o",             # Zahlen nicht nachgeprüft
}
TOP = ["2020 kamen in Deutschland", "In einer Pandemie wären", "Schweden hatte fast keine", "RKI-Protokoll 18.3.2020",
       "Die Mobilität war schon", "Im Szenarienpapier"]
KURZ = ["**Buch und Leitbegriff:** Lausen stellt „5 Minuten gegen die Macht“ vor. Leitbegriff ist die „Fiktion“: Annahmen und Modellrechnungen, die nach seiner Sicht die Maßnahmen trugen.",
        "**Kliniken:** 2020 gab es rund 2,5 Millionen Krankenhausfälle weniger – die Zahl deckt sich mit Destatis. Für ihn passt das nicht zum Bild einer Pandemie [seine Sicht]; das Amt nennt freigehaltene Betten und verschobene Behandlungen als Grund.",
        "**Mobilität und RKI:** Die Mobilität sei schon vor dem 22. März 2020 um 40 % gesunken, der Lockdown nicht mehr nötig gewesen [seine Sicht]. Den Rückgang zeigen auch die Mobilfunkdaten von RKI und HU Berlin.",
        "**Modelle:** Aus E-Mails zum Szenarienpapier des Innenministeriums liest er, Annahmen seien auf ein Ziel hin eingestellt worden [seine Sicht]. Die Bundesregierung erklärt, Zielvorgaben habe es nicht gegeben."]
DAZU = [("Sind Kliniken in einer Pandemie unterbelegt", "Stationäre"), ("Pandemiepläne: Appelle statt Zwang", "Übersterblichkeit 2020")]
marken('lausen', 'fragen', M, TOP, None, KURZ, DAZU)

# ---------- Enquete und KI (REALTALK-Gespräch, 24 Punkte) ----------
M = {
 "Die Exekutive habe Parlamente": "t",            # Anhörung: Machtverschiebung benannt; Bundestag laut Waldhoff jederzeit arbeitsfähig
 "Morgen kommen Maaßen": "g",
 "Monatlich kommen fünf": "g",                    # sechs Geladene am 29.01.2026
 "Lausen sei von der Bundestagspräsidentin": "t", # von der AfD benannt belegt; geänderte Einladungspraxis nicht geprüft
 "Dettmar sei": "t",                              # verurteilt wegen Rechtsbeugung, vorläufig suspendiert
 "Spahn habe den Vorwurf": "o",                   # Wortwechsel nicht nachgeprüft
 "Kontaktnachverfolgung funktioniere": "t",       # überlastete Gesundheitsämter belegt (Januar 2022); „nur am Anfang“ nicht abgeglichen
 "Besuchsverbote hätten": "o",                    # keine amtliche Zahl; Datenerhebung fehlte laut Sachverständigenausschuss
 "Der BGH habe die Schwelle": "u",                # laut LTO keine Absenkung der Vorsatzanforderungen berichtet
 "Ein Leben dürfe nicht": "g",                    # Luftsicherheitsurteil 2006; Übertragung auf die Pandemie ist Deutungsfrage
 "Kennedy habe Warken": "g",
 "Warken habe die Verfahren": "g",                # BMG-Mitteilung; für Ärzte gilt § 278 StGB
 "2020/21 habe es massiv": "o",                   # seine Zahlen nicht einsehbar; keine zentrale Erfassung
 "Musk habe rund 8.000": "t",                     # 10.000 im März 2026; Ausbauziel nicht geprüft
 "Der AI Act sei 2020": "u",                      # Verordnung vom 13.06.2024
 "Gastgeber: Der AI Act": "o",                    # Regeln zur Umschichtung nicht gefunden
 "Gastgeber: Netanjahu": "o",                     # kein Beleg zum Training von OpenAI gefunden
 "Gastgeber: Bei TikTok": "t",                    # gilt, wenn das Wort als Ersatz für Juden oder Israelis benutzt wird
 "Gastgeber: KI nenne": "o",                      # Aussage über die KI nicht geprüft
 "Geburtenstarke Jahrgänge": "t",                 # Höchststand 1964; 1967 noch über 1 Mio.
 "Viele aus den starken Jahrgängen": "t",         # Anstieg belegt; laut Destatis vor allem durch den erweiterten Pflegebegriff
 "2020 habe niemand": "o",                        # Sterbefallzahlen sagen nichts über Bekanntschaften
 "Gastgeber: Iran-Todeszahlen": "t",              # über 6.000 bestätigt; Starlink und Störung berichtet; „Zellen“ ohne Beleg
 "Gastgeber: „Regime Change“": "o",               # 1953 belegt; für 2026 nicht
}
TOP = ["Die Exekutive habe Parlamente", "Lausen sei von der Bundestagspräsidentin", "Besuchsverbote hätten", "Der BGH habe die Schwelle",
       "Warken habe die Verfahren", "Musk habe rund 8.000", "2020 habe niemand", "Gastgeber: Iran-Todeszahlen"]
# nach Inhalt umsortiert: der Fall Dettmar zu den Gerichten, die Corona-Aussage zu den Corona-Folgen, Aussagen des Gastgebers zu dessen Thesen
THEMA = {"Dettmar sei": "Recht & Gerichte", "2020 habe niemand": "Corona-Folgen & Pflege",
         "Gastgeber: Der AI Act": "Thesen des Gastgebers", "Gastgeber: Netanjahu": "Thesen des Gastgebers",
         "Gastgeber: Bei TikTok": "Thesen des Gastgebers", "Gastgeber: KI nenne": "Thesen des Gastgebers"}
KURZ = ["**Enquete-Kommission:** Aufgenommen am Vorabend der Anhörung mit Maaßen und Faeser. Lausen deutet die Corona-Politik als Übergriff der Exekutive auf Parlamente und Gerichte [seine Sicht]; zur AfD sagt er, er sei nicht politisch.",
        "**Corona-Folgen:** Er will zuerst klären, ob Besuchsverbote und Maßnahmen alten Menschen das Leben gekostet haben. Eine amtliche Zahl dazu liegt nicht vor ❓.",
        "**Digitaler „Käfig“ und KI:** Satelliten, QR-Codes und digitales Geld sieht er als möglichen „Käfig“, die KI dagegen als Chance – eine Denkfabrik für jeden. Er fordert ein Recht, analog zu bleiben [seine Sicht].",
        "**Gastgeber:** Er bringt lange eigene Thesen ein, etwa zu Iran, Israel und TikTok; Lausen geht dabei meist nicht mit."]
DAZU = [("Wie die Kommission arbeitet", "Wer"), ("Bergamo, Spanien", "Sterbefälle 2020–2022"), ("Pillenknick und Rente", "Lebendgeborene"),
        ("Pflegebedarf und Pflegeroboter", "Wie Pflegebedürftige"), ("Energie-Abriss, Kriegsangst", "Sterbefälle im Dezember")]
marken('lausen', 'enquete', M, TOP, THEMA, KURZ, DAZU)
