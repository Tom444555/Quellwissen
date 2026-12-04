"""A-08 {ungeskriptet} by Ben: Marken an den Abgleich-Punkten der Folgen `gudwis`, `merscher`, `regenauer`, `jebsen`, `drewermann`, `gantefoer`, `kowallik` und `guerot` (04.12.2026).
Jeder Punkt einzeln gelesen; im Zweifel „teils“ oder „offen“. Kein Urteil, wer Recht hat.
Aufruf aus dem Repo-Hauptordner (wiederholbar):  python3 werkzeug/gen/ungeskriptet/marken_ungeskriptet.py"""
import sys; sys.path.insert(0, 'werkzeug/vorlagen'); from marken_lib import marken
Q = sys.argv[1] if len(sys.argv) > 1 else 'quelle/gruenwissen.html'

# ---------- Elias Gudwis (24 Punkte) ----------
M = {
 "IQ-Erblichkeit bei Erwachsenen": "g",          # 70–80 % bei Erwachsenen, Elternhaus-Anteil gegen null
 "Getrennt aufgewachsene eineiige": "g",         # Minnesota-Studie: Ähnlichkeit ca. 0,7
 "„Vorlesen macht": "t",                         # für Erwachsenen-IQ kaum Effekt; für Sprache und Lesen Zusammenhänge
 "90 % des Bildungserfolgs": "g",                # Detterman: Schulen erklären etwa 10 %
 "Intelligenzbezogene Genvarianten": "t",        # kleiner Rückgang in Island belegt; 150 Jahre nicht geprüft, IQ-Werte stiegen
 "Viktorianischer Durchschnitts-IQ": "t",        # These aus Reaktionszeit-Daten, Aussagekraft diskutiert
 "Reich-Studie": "t",                            # Preprint mit Selektionssignalen; genannte Studie nicht eindeutig zuzuordnen
 "Erblichkeit von Kriminalität": "t",            # Gen-Anteil ca. 41 %; Elternhaus 16 statt 25 %
 "Lottogewinne ändern": "o",                     # gemeinte Studie nicht gefunden
 "Bildung hebt den IQ": "t",                     # 1–5 Punkte je Schuljahr, Hinweise auf dauerhafte Wirkung
 "Effekte von Förderprogrammen": "t",            # Fade-out häufig; Langzeitstudien mit Effekten, uneinheitlich
 "Herkunft und Leistung": "t",                   # Zusammenhang laut PISA belegt; Anteil Ursache/Vererbung diskutiert
 "IQ erklärt ca. 20 %": "t",                     # Korrelation um 0,2 und Plateau belegt; „erklärt 20 %“ nicht gleichbedeutend
 "Freunde genetisch": "g",                       # US-Studie (Framingham) beschreibt es so
 "Gebildete Frauen": "g",                        # Destatis: 1,5 gegenüber 2,2 Kinder
 "Erhöhte Kriminalitätsraten": "t",              # nach Bereinigung kleinere, teils fortbestehende Unterschiede
 "Netto-Beitrag zu den Staatsfinanzen": "t",     # NL- und DK-Berechnungen zeigen große Unterschiede; für Deutschland je nach Methode verschieden
 "Vielfalt mindert Zusammenhalt": "g",           # Putnam, Metaanalyse kleiner negativer Zusammenhang, Kontakteffekt belegt
 "Osteuropäisches Land": "t",                    # Steuerbefreiung für Mütter in Ungarn; Staffel „ein Drittel“ nicht bekannt
 "Geburtenrate Israel": "t",                     # ca. 2,9 im Schnitt, Ultraorthodoxe höher
 "Parteibindung kaum erblich": "g",              # Fachliteratur: Einstellungen mittel, Parteiidentifikation gering erblich
 "Der Notwehrparagraph": "t",                    # Ehre nicht wörtlich genannt, aber nach Rechtsprechung notwehrfähig
 "Gleichheit vor Gericht": "g",                  # Art. 3 Abs. 1 GG
 "Westfernsehen senkte": "o",                    # passende Studie nicht sicher zuzuordnen
}
TOP = ["IQ-Erblichkeit bei Erwachsenen", "Herkunft und Leistung", "IQ erklärt ca. 20 %", "Intelligenzbezogene Genvarianten",
       "Netto-Beitrag zu den Staatsfinanzen", "Vielfalt mindert Zusammenhalt", "Erblichkeit von Kriminalität", "Gebildete Frauen"]
THEMA = {"Westfernsehen senkte": "Demografie & Migration"}
KURZ = ["**Gene oder Umwelt:** Nach Zwillings- und Adoptionsstudien sei der IQ Erwachsener zu ca. 80 % erblich, das Elternhaus wirke vor allem im Kindesalter; die genannten Studien nennen 70–80 % für Erwachsene. Für Kriminalität nennt er einen Erbanteil von 40–45 % – eine Metaanalyse zu antisozialem Verhalten nennt rund 41 %.",
        "**Chancengleichheit:** Je gleicher die Chancen, desto größer der Gen-Anteil; der Zusammenhang von Herkunft und Leistung sei Korrelation, kein Beweis für Ungerechtigkeit [seine Sicht]. PISA zeigt den Zusammenhang für Deutschland, wie viel davon Ursache ist, wird diskutiert.",
        "**Intelligenz und Kinderzahl:** Intelligenzbezogene Genvarianten nähmen seit ca. 150 Jahren ab, weil gebildete Frauen später und weniger Kinder bekommen [seine Sicht]; Destatis bestätigt die geringere Kinderzahl, für Island ist ein kleiner Rückgang gemessen – die gemessenen IQ-Werte stiegen im 20. Jahrhundert dennoch stark.",
        "**Migration:** Entscheidend sei, wer kommt [seine Sicht]; Berechnungen aus den Niederlanden und Dänemark zeigen große Unterschiede beim Beitrag zu den Staatsfinanzen nach Herkunftsregion, für Deutschland kommen Studien je nach Methode zu unterschiedlichen Ergebnissen. Zum Zusammenhalt findet eine Metaanalyse einen kleinen negativen Zusammenhang; Kontakt baut Vorurteile nachweislich ab."]
DAZU = [("Kinderzahl, lange Ausbildung", "Alter der Mutter"), ("Totalitäre Irrwege, Geburtenanreize", "Geburten je Frau")]
marken('ungeskriptet', 'gudwis', M, TOP, THEMA, KURZ, DAZU, Q=Q)

# ---------- Dr. Bea Merscher (26 Punkte) ----------
M = {
 "Carsten Linnemann sei": "g",                   # Kabinettsumbildung 24.07.2026 so belegt
 "Vorsorge und Psychotherapie": "t",             # Budgetierung und Wartezeit belegt; 18-Stunden-Grenze nicht gefunden
 "Brand in Crans-Montana": "u",                  # Polizei: 40 Tote im Alter von 14 bis 39
 "Spahn trat wegen": "t",                        # Rücktritt belegt; Haushaltsausschuss nicht belegt
 "Über 290 Seiten": "g",                         # Ärzteblatt und BVerfG-Ablehnung belegt
 "Union und SPD fast": "o",                      # nur Gesamtergebnis; Aufschlüsselung nicht gefunden
 "„Stabilisiert überhaupt": "t",                 # Zweifel des Rechnungshofs belegt; Ø-Zusatzbeitrag 2027 unverändert
 "KBV-Berechnung": "o",                          # Werte −16/−25 % im Papier nicht gefunden
 "Im ambulanten Bereich": "g",                   # KBV: ca. 2,7 Mrd. €
 "Finanzkommission: Kategorien": "t",            # Kategorien belegt; „nur B“ nicht vollständig zuzuordnen
 "Krankschreibung ab dem ersten Tag": "t",       # Nachweis erst ab Tag 4, Arbeitgeber darf früher verlangen
 "Geplant: AU ab Tag 1": "g",                    # 30 Mio. Kontakte, Bas-Prüfung, 14,6 Tage belegt
 "Kanzleramts-Erweiterung": "g",                 # 777 Mio. €; Bellevue zusammen rund 1,06 Mrd. €
 "„Acht Mal“": "g",                              # Datenhandbuch: acht nicht ausgefertigte Gesetze
 "Amtseid: Nutzen mehren": "t",                  # Scholz ohne Formel belegt; Merkel sprach sie 2018 mit
 "90 % gesetzlich versichert": "g",              # 74,6 Mio., 93 Kassen
 "Wechsel in die PKV": "t",                      # maßgeblich ist die Versicherungspflichtgrenze (77.400 €)
 "Pharmafirmen bestimmen": "g",                  # Erstattungsbetrag ab dem siebten Monat
 "Kassen müssen risikoarm": "t",                 # Anlageregel belegt; Frist drei bzw. fünf Wochen
 "Bertelsmann-Studie 2019": "t",                 # Empfehlung „unter 600“ von knapp 1.400; heute 1.807
 "Australien hat die DRG": "u",                  # AR-DRG werden weiter genutzt
 "Helios und Asklepios": "t",                    # Asklepios nicht börsennotiert; Helios nicht geprüft
 "Luftrettung: 221 Mio.": "t",                   # 221 Mio. € belegt, Zeitraum 2027–2031
 "Pflegeheim ca. 3.500": "g",                    # Ø 3.364 €, Entlastungsbetrag 131 €
 "Kindersofortzuschlag": "t",                    # Streichungsplan und Kindergeld belegt; Sondervermögen offen
 "Hälfte der Geburtskliniken": "t",              # Geburtenstand belegt; Halbierung über 35 Jahre (Kreißsäle)
}
TOP = ["„Stabilisiert überhaupt", "Vorsorge und Psychotherapie", "Über 290 Seiten", "Im ambulanten Bereich",
       "Finanzkommission: Kategorien", "Bertelsmann-Studie 2019", "Australien hat die DRG", "Kanzleramts-Erweiterung"]
THEMA = {"Vorsorge und Psychotherapie": "Spargesetz & Politik", "Hälfte der Geburtskliniken": "Kliniken & Versorgung"}
KURZ = ["**Das Gesetz:** Das GKV-Beitragssatzstabilisierungsgesetz sei ein „Kürzungsgesetz“, unter Zeitdruck beschlossen [ihre Sicht]; die 290 Seiten Änderungsanträge und der abgewiesene Eilantrag sind belegt, der durchschnittliche Zusatzbeitrag 2027 bleibt bei 2,9 %.",
        "**Vorsorge und Psychotherapie:** Die Deckelung treffe vor allem freiwillige Vorsorge und Psychotherapie; laut KBV fällt die Bezahlung außerhalb des Budgets dafür ab 2027 weg.",
        "**Kliniken:** Fallpauschalen und Konzerne bestimmten über Medizin, Kliniken würden über Finanzdruck geschlossen [ihre Sicht]; die Bertelsmann-Studie 2019 war eine Empfehlung, kein Beschluss.",
        "**Prioritäten:** Gekürzt werde bei den Schwächsten, während Geld für Rüstung, Kanzleramt (777 Mio. €) und Schloss Bellevue fließe [ihre Sicht]; die Finanzkommission sieht Strukturreformen bis Ende 2026 vor."]
DAZU = [("Krankenhausabbau und die Bertelsmann", "Zahl der Krankenhäuser"), ("Brennendes System, Lauterbach", "Krankenhausbetten"),
        ("Amtseid, „Kürzungsgesetz“", "Durchschnittlicher")]
marken('ungeskriptet', 'merscher', M, TOP, THEMA, KURZ, DAZU, Q=Q)

# ---------- Tom-Oliver Regenauer (26 Punkte) ----------
M = {
 "Der Herrhausen-Mord": "t",                     # RAF bekannte sich; Täter bis heute nicht identifiziert
 "Strafbarkeit von Politikerbeleidigung": "t",   # § 188 StGB belegt; seit wann diese Fassung gilt, nicht geprüft
 "Russell schreibe 1916": "t",                   # Weltstaat und internationale Armee belegt, als „fern“ bezeichnet; Weltreligion offen
 "RAND-Papier": "t",                             # Papier belegt (2019), untersucht nichtgewaltsame Optionen
 "Red-House-Report": "t",                        # Geheimdienstbericht belegt, Echtheit teils hinterfragt
 "Aus den Römischen Verträgen": "t",             # EU erst mit Maastricht; EP seit 1979 direkt gewählt, ohne Personenstimme
 "Walter Hallstein": "t",                        # Kommissionspräsident und NS-Mitgliedschaften belegt; SS nicht genannt
 "Adenauer habe Le Cercle": "g",                 # Mitgründer und Bilderberg-Leitung belegt
 "Prescott Bush": "t",                           # Union Banking Corporation beschlagnahmt; direkte Überweisungen nicht beschrieben
 "Business Plot": "g",                           # Aussage 1934 und Ausschussbericht belegt
 "Den Begriff „Verschwörungstheoretiker“": "t",  # Dokument 1035-960 belegt; Begriff älter
 "Round Table 1891": "t",                        # Leitungsfolge belegt; Stead, Apartheid und Lager weichen ab
 "Mark Carney": "t",                             # Chatham House belegt; FSB ab 2011, 2025 gewählt
 "Wilson-Zitat von 1913": "g",                   # „The New Freedom“ wörtlich
 "Moses Hess": "t",                              # Mitgründung 1841 und Redaktion 1842 belegt; Triarchie ≠ Triple Entente
 "Fabian Society ab 1884": "t",                  # Gründung und Labour belegt; 80 % nicht angegeben
 "UN-Bericht „Replacement Migration“": "t",      # Datum belegt; fünf Szenarien bis 2050, Ziel nicht das BIP
 "Julian Huxley": "t",                           # UNESCO und Begriff belegt; nur eine Amtszeit genannt
 "Kaufkraftverlust Euro": "u",                   # HVPI: gut 22 % weniger Kaufkraft 2015–2025
 "IEA-10-Punkte-Plan": "t",                      # Plan und Maßnahmen belegt; Vergleich ist seine Deutung
 "SDG-Unterziele": "t",                          # Unterziele 16.9 und 8.10 belegt; Pflicht steht nicht im Wortlaut
 "Wilson unterzeichnete 1913": "g",              # Fed Act, 20-jährige Charter, Jacksons Veto belegt
 "US-Staatsschulden ca. 40": "t",                # 40,17 Billionen $ belegt; Quote schon 2013 über 100 %
 "„1929 Bank Holiday“": "u",                     # Bankfeiertag 1933; rund 4000 Banken blieben geschlossen
 "Euroclear: ca. 40 Billionen": "t",             # Gründung und Größenordnung belegt; 70 %-Angabe nicht so belegt
 "Schweizer Einbürgerung": "t",                  # 10 Jahre belegt; Einwohnerzahl über neun Millionen
}
TOP = ["Russell schreibe 1916", "RAND-Papier", "Red-House-Report", "Round Table 1891", "Mark Carney",
       "UN-Bericht „Replacement Migration“", "US-Staatsschulden ca. 40", "Euroclear: ca. 40 Billionen"]
KURZ = ["**Pläne in Dokumenten:** Akteure schrieben ihre Pläne selbst auf (Russell 1916, RAND), planbar sei die „Mechanik“, nicht der Zeitpunkt [seine Sicht]; beide Texte sind belegt, Russell nennt einen Weltstaat aber „fern“.",
        "**EU und Kontinuität:** Die EU gehe auf Pläne von 1944 und NS-Kontinuitäten zurück, eine Linie reiche von der Round Table 1891 bis zu Mark Carney [seine Sicht]; der Red-House-Bericht ist belegt, seine Echtheit teils hinterfragt.",
        "**Wählen und Ideal:** Wählen sei die Auswahl eines Herrschers; sein Ideal sind kleine, selbstverwaltete Einheiten wie Schweizer Gemeinden und Landsgemeinden [seine Sicht].",
        "**Geld:** Statt Staatsbankrott erwartet er Umstrukturierung, Crash und digitalen Euro; die US-Schulden von rund 40 Billionen $ sind belegt, über dem BIP lagen sie schon seit 2013."]
DAZU = [("Staatsschulden, Tokenisierung", "US-Staatsschulden"), ("digitale Mauer und Energiekrise", "Verbraucherpreise")]
marken('ungeskriptet', 'regenauer', M, TOP, None, KURZ, DAZU, Q=Q)

# ---------- Kayvan Soufi-Siavash (Ken Jebsen) (20 Punkte) ----------
M = {
 "Der Rauswurf beim RBB": "t",                   # Aussetzung 06.11., Trennung Ende November; RBB nennt andere Gründe
 "Zehn Jahre KenFM": "g",                        # 2001–2011 bei Fritz
 "Hörfunkpreis Baden-Württemberg": "o",          # nur späterer CIVIS-Preis belegt
 "Öffentlich-rechtlicher Rundfunk als": "o",     # Vertrauens- und Finanzzahlen, weder Stütze noch Widerspruch
 "„Es gibt diese E-Mail nicht“": "u",            # Berichte: Mail geschrieben, Urheberschaft nicht bestritten
 "Der RBB habe erst eine Bewährung": "g",        # Festhalten mit Auflage am 09.11., Absetzung 23.11.2011
 "Vom Lokalradio über Volontariat": "g",         # Neufunkland, ZDF 1994, ProSieben 1999
 "Nach dem Rauswurf ins Netz": "g",              # Webportal ab 2012
 "YouTube, Spotify, Apple": "t",                 # YouTube-Sperre 2021 belegt; Spotify/Apple nicht geprüft
 "Man versuche, ihn mit Mitteln": "t",           # Verfahren der Medienanstalt belegt, eingestellt; Absicht ist Deutung
 "Ältere schauen ÖR": "t",                       # TV und Online gleichauf; bei Jungen ein Drittel soziale Medien
 "Meinungsfreiheit werde durch": "t",            # RSF nennt Angriffe und Diffamierung; Kontokündigungen nicht erfasst
 "Massenmedien dienten": "o",                    # nur Umfragewerte zum Vertrauen
 "Medien und Politik arbeiteten": "o",           # nur Umfragewerte (23 % Zustimmung)
 "Name: „Ich bin nicht Ken Jebsen“": "g",        # bürgerlicher Name Soufi-Siavash, Künstlername
 "Mossadegh 1953": "g",                          # CIA räumte 2013 die Organisation des Putsches ein
 "Der Schah habe das Öl": "o",                   # nicht geprüft
 "In Gaza seien 80 %": "t",                      # UN: 97 % der Schulen beschädigt/zerstört; IGH-Verfahren offen
 "Corona-Impfung solle": "u",                    # Behörden sehen kein Fruchtbarkeitssignal
 "Corona sei geplant": "u",                      # Event 201 war ein Planspiel, kein Beleg für Planung
}
TOP = ["Der Rauswurf beim RBB", "„Es gibt diese E-Mail nicht“", "Meinungsfreiheit werde durch", "Medien und Politik arbeiteten",
       "Mossadegh 1953", "In Gaza seien 80 %", "Corona-Impfung solle", "Corona sei geplant"]
THEMA = {"Der Rauswurf beim RBB": "Rauswurf, Sperren & Plattformen", "Vom Lokalradio über Volontariat": "Radio & Medienkarriere",
         "Name: „Ich bin nicht Ken Jebsen“": "Lebensweg & Familie"}
KURZ = ["**Weg und Rauswurf:** Über Lokalradio, Volontariat und Fritz kam er zu KenFM (2001–2011); die Trennung vom RBB 2011 sei von außen erzwungen [seine Sicht] – der Sender nannte nicht eingehaltene Vereinbarungen.",
        "**Macht und Medien:** Macht laufe über Narrative, Rufmord und Kontokündigungen konkurrierender Eliten, die Demokratie sei eine „Scheindemokratie“ [seine Sicht]; Reporter ohne Grenzen führt Deutschland 2026 auf Platz 14.",
        "**Iran und Gaza:** Mossadegh sei 1953 von CIA und MI6 gestürzt worden – die CIA räumte 2013 ihre Rolle ein; Gaza nennt er „Völkermord“, darüber verhandelt der Internationale Gerichtshof noch.",
        "**Corona und Ausblick:** Corona sei geplant gewesen und habe auf weniger Geburten gezielt [seine Sicht]; Arzneimittelbehörden sehen kein Signal für beeinträchtigte Fruchtbarkeit. Er erwartet einen „Kipppunkt“ in fünf Jahren und setzt auf lokal, analog, Nachbarschaft."]
DAZU = [("Lizenz, Studioaufbau", "Erträge"), ("sehr steile These", "Medienvertrauen"), ("Plattform- und Bank-Sperren", "Deutschlands Platz"),
        ("Massenmedien und Besitzer", "Vertrauen in Nachrichten")]
marken('ungeskriptet', 'jebsen', M, TOP, THEMA, KURZ, DAZU, Q=Q)

# ---------- Eugen Drewermann (28 Punkte) ----------
M = {
 "Die Bundeswehr brauche": "g",          # Pistorius: rund 50.000 bis 60.000 zusätzliche Soldaten
 "60 % halten": "g",                     # DeutschlandTREND: 61 %, beliebtester Politiker
 "Sowjetunion: 27": "g",                 # offizielle Zahl 27 Mio.
 "Auschwitz wurde": "t",                 # Rote Armee befreite; die Sowjetunion gehörte aber zu den Alliierten
 "Entwicklungshilfe: Ziel": "u",         # OECD: 0,70 % (2016), 0,85 % (2022)
 "Einstein fragte": "t",                 # Briefwechsel 1932; das Freud-Bild stammt aus einem Text von 1915
 "Grubenunglück": "t",                   # Courrières 1906, nicht 1908; Hilfe aus dem Ruhrgebiet belegt
 "1991 Lehrerlaubnis": "t",              # Lehrerlaubnis 1991, Priesteramt erst 1992
 "Russland gibt": "g",                   # SIPRI: Verhältnis ≈ 1 : 9,6
 "Baker habe": "t",                      # „not one inch“ belegt, aber 1990; kein schriftlicher Vertrag
 "NATO von 17": "u",                     # zwölf Gründer, heute 32 Mitglieder
 "Merkel habe": "t",                     # Zitat „Zeit zu geben“ belegt; Deutung uneinheitlich
 "Ben: 5 %": "g",                        # NATO-Gipfel Den Haag: 5 % bis 2035
 "Irak-Embargo": "t",                    # Albright-Zitat belegt; Zahl der toten Kinder laut späteren Erhebungen nicht
 "1999 erstmals": "g",                   # Tornado-Einsatz im Kosovokrieg, erster Kampfeinsatz seit 1945
 "US-Militärausgaben": "g",              # SIPRI: rund 1.005 bzw. 929 Mrd. $
 "Kant 1795": "g",                       # 3. Präliminarartikel
 "Brzeziński 1998": "t",                 # Zitat belegt, Buch aber von 1997
 "Putin warnte": "g",                    # Münchner Rede vom 10.02.2007
 "Fritz Haber": "g",                     # Ypern 1915, Tod Clara Immerwahrs 1915
 "Scholz habe": "g",                     # Rede am 18.08.2023 belegt
 "In Hiroshima": "t",                    # Schätzspanne 90.000–166.000, bis Monate danach
 "Wasserstoffbombe": "t",                # stärkste Bombe etwa 4.000-mal, übliche weit darunter
 "Im April 2022": "t",                   # Kommuniqué und Vertragsarbeit belegt; „fast unterschriftsreif“ nicht
 "Max Weber": "t",                       # Unterscheidung belegt; Vortrag vom Januar 1919, nicht 1917
 "500 Milliarden": "u",                  # Sondervermögen für Infrastruktur und Klimaneutralität
 "Kirchensteuer über": "u",              # auch in Österreich, Schweiz, Skandinavien u. a.
 "Kirchen schweigen": "t",               # Austritte belegt; Zusammenhang mit „Schweigen“ nicht geprüft
}
TOP = ["500 Milliarden", "Russland gibt", "Baker habe", "Im April 2022", "Merkel habe", "Irak-Embargo", "Scholz habe", "Kirchen schweigen"]
THEMA = {"Einstein fragte": "Psychoanalyse & Gehorsam", "1991 Lehrerlaubnis": "Bibel & Kirche",
         "Im April 2022": "Geopolitik & Geschichte", "500 Milliarden": "Krieg & Rüstung"}
KURZ = ["**Aufrüstung:** Der Theologe und Psychotherapeut hält Aufrüstung, Wehrdienst-Werbung und „Kriegstüchtigkeit“ für den falschen Weg – Frieden beginne mit Frieden [seine Sicht]. Die genannten 500 Milliarden sind laut Grundgesetz ein Sondervermögen für Infrastruktur und Klimaneutralität.",
        "**Gut und Böse:** Ursache vieler Kriege sei eine Moral, die nur gut und böse kennt; aus Nürnberg folge, dass „Befehl ist Befehl“ nicht gilt und jeder für sein Gewissen verantwortlich bleibt. Strafrecht nennt er den „Krieg nach innen“ [seine Sicht].",
        "**Ukraine und USA:** Er verweist auf NATO-Osterweiterung, Bakers Zusage, Istanbul 2022 und Merkels Aussage zu Minsk und deutet US-Kriege als Macht- und Geldpolitik [seine Sicht]. Bakers „not one inch“ ist für Februar 1990 dokumentiert, ein schriftlicher Vertrag nicht; zum Ende der Istanbuler Gespräche gibt es unterschiedliche Darstellungen.",
        "**Gegenentwurf:** Ben hält an mehreren Stellen dagegen. Drewermann setzt auf Bergpredigt, Gandhi, gewaltfreie Kommunikation und Literatur aus Sicht der Besiegten [seine Sicht]."]
DAZU = [("Vorgeschichte des Ukrainekriegs", "Militärausgaben"), ("NATO-Osterweiterung, Adenauer", "Militärausgaben in %"),
        ("Gewaltfreie Kommunikation", "Weltweite"), ("Entwicklungshilfe, Libyen", "Entwicklungshilfe"),
        ("schweigende Kirchen", "Kirchenaustritte"), ("Afghanistan", "Tote in staatlichen"),
        ("Propaganda, Schüler", "Militärausgaben in % 2"), ("Minsk, Lissabon", "Die zehn größten")]
marken('ungeskriptet', 'drewermann', M, TOP, THEMA, KURZ, DAZU, Q=Q)

# ---------- Gerd Ganteför (24 Punkte) ----------
M = {
 "Golfstrom-Studie": "u",                # Studie: mehrere Städte 5–15 °C insgesamt, nicht 30 °C
 "Süßwasser": "g",                       # „Hosing“-Experiment so beschrieben
 "Laut IPCC": "t",                       # Abschwächung belegt; zur Abkühlung keine Angabe
 "Ozean- und Landsenke": "g",            # zusammen ca. 20,5 Mrd. t, rund die Hälfte
 "Die Senken helfen": "t",               # Senken wirken, werden laut GCB aber durch den Klimawandel geschwächt
 "Ist der Amazonas": "o",                # Frage; Daten weder Stütze noch Widerspruch
 "Halbierte Emissionen": "g",            # steht so im Vorwort des Buchs
 "Medien messen": "o",                   # ❓ nicht systematisch geprüft
 "Plan A": "o",                          # Zahlen zu Deutschland, keine Aussage zur globalen Energiewende
 "Erwärmung in Deutschland": "o",        # globale Messwerte, nichts zur Wahrnehmbarkeit
 "Weltweit „40": "t",                    # mit Landnutzung ca. 42 Mrd. t; Gesamtwert aber leicht rückläufig erwartet
 "Mehr als 2 Grad": "o",                 # Quellen enthalten zu 2 °C keine Aussage
 "25 Jahre": "g",                        # berufen 1997, im Dienst bis 2022
 "Damals ca. 150": "o",                  # nur heutiger Stand (460 Videos) genannt
 "Deutschland kann": "t",                # Anteile großer Emittenten belegt; Deutschlands Anteil nicht genannt
 "Klimaschutz kam": "g",                 # Beschluss des 20. Bundestages am 18.03.2025
 "Gates:": "g",                          # Memo vom 28.10.2025
 "Erstes Buch": "t",                     # Buch belegt; Verlag nennt 2013 ❓
 "Fentanyl:": "t",                       # Größenordnung; CDC: 76.282 (2023) und 48.422 (2024)
 "PISA wird": "g",                       # 2022 und 2025 jeweils gesunken
 "Hauptproblem": "t",                    # KMK nennt u. a. heterogenere Schülerschaft; Stellenwert nicht geprüft
 "Mit schlechter Bildung": "t",          # Einkommenseinbußen geschätzt; Deutung nicht prüfbar
 "Billige, grundlastfähige": "o",        # nur Strompreise, keine Aussage zu Gaskraftwerken
 "Wohnt in": "g",                        # lebt im Thurgau am Bodensee
}
TOP = ["Golfstrom-Studie", "Laut IPCC", "Ozean- und Landsenke", "Die Senken helfen", "Damals ca. 150", "Klimaschutz kam", "Gates:", "PISA wird"]
THEMA = {"Weltweit „40": "Klima & Wissenschaft", "Mehr als 2 Grad": "Klima & Wissenschaft",
         "Billige, grundlastfähige": "Gesellschaft, Medien & Politik"}
KURZ = ["**Zwei Grad und Plan B:** Der pensionierte Physikprofessor hält zwei Grad Erwärmung für ein ernstes, aber kein Weltuntergangs-Problem; Ozean und Land nähmen rund die Hälfte des CO₂ auf und hälfen auch ohne globale Energiewende [seine Sicht]. Die Hälfte deckt sich mit dem Global Carbon Budget, das zugleich eine Schwächung der Senken durch den Klimawandel nennt.",
        "**Golfstrom:** Eine viel beachtete Studie hält er für eine Modellrechnung, die vom IPCC-Hauptbericht abweicht; Ben verweist auf das Gutachterverfahren. Die Studie selbst nennt für mehrere Städte 5–15 °C Abkühlung.",
        "**Uni-Verfahren:** Nach einer anonymen Anzeige ließ die Uni Konstanz im letzten Dienstjahr seine YouTube-Videos prüfen – ohne Befund; er spricht von einem „Trauma“ und sieht Selbstzensur und das Klima als Hebel für einen Gesellschaftsumbau [seine Sicht]. Bei der Rolle der Medien widerspricht Ben, Ganteför räumt das ein.",
        "**Bildung und Welt:** Bildung nennt er die wichtigste Zukunftsinvestition – die PISA-Werte sanken 2022 und 2025 weiter. Im Ukraine-Krieg fordert er Vermittlung statt weitreichender Waffen; auswandern würde er in die USA [seine Sicht]."]
DAZU = [("Penang", "Anteile am weltweiten"), ("Plan B mit natürlichen Senken", "Weltweit"),
        ("Frühwarnzeichen", "PISA-Punkte deutscher"), ("Auswege: Frieden, Gaskraftwerke", "Strompreis")]
marken('ungeskriptet', 'gantefoer', M, TOP, THEMA, KURZ, DAZU, Q=Q)

# ---------- Fabian Kowallik (20 Punkte) ----------
M = {
 "Fluorid senkt": "t",                   # NTP: Zusammenhang über 1,5 mg/l; für 0,7 mg/l keine Aussage
 "Fluorid wirkt": "t",                   # Wirkung belegt; Trinkwasser laut Cochrane heute schwächer wirksam
 "Hydroxylapatit": "t",                  # eine Studie: nicht unterlegen; Studienbasis kleiner
 "Mit den „1000": "u",                   # DGE nennt 800 IE, mit Sonne ausreichend
 "Vitamin-D-Mangel ist": "g",            # RKI: 30,2 % unter 30 nmol/l
 "Zielwert": "u",                        # Fachstellen: ab 20 ng/ml ausreichend
 "DKFZ:": "t",                           # −12 % nur bei täglicher Gabe; insgesamt −6 % n. s.
 "Salmonellen-Angst": "u",               # BfR: bekannte Salmonellen-Quelle
 "Impfungen kamen": "u",                 # Polio-Höchststand 1952, Rückgang nach Impfbeginn 1955
 "„Unser Essen": "t",                    # Adipositas gestiegen; Lebenserwartung ebenfalls; Ursache nicht geprüft
 "In 40 %": "u",                         # Studie: 58 % von Patienten mit Halsschlagader-OP, keine Herzinfarkt-Quote
 "Reiswaffeln": "g",                     # BfR: vergleichsweise viel anorganisches Arsen
 "Sauna": "t",                           # Zusammenhang in Kohortenstudie; Ursache nicht bewiesen
 "Sonnencreme": "t",                     # Octocrylen-Abbau belegt; UV-Filter laut BfR auf Sicherheit bewertet
 "Rückgang durch": "t",                  # Todesfälle sanken schon vorher; Fallzahlen erst mit der Impfung
 "Impfmasern": "g",                      # BMG: etwa 5 % der Geimpften
 "Chemtrails": "u",                      # UBA: keine Belege
 "Die Sonne kommt": "u",                 # DWD: Sonnenscheindauer gestiegen
 "Lebensmittel kosten": "u",             # Destatis: rund ein Drittel teurer
 "Die Behörden": "g",                    # BBK empfiehlt Vorrat für 10 Tage
}
TOP = ["Fluorid senkt", "„Unser Essen", "Vitamin-D-Mangel ist", "In 40 %", "Impfungen kamen", "Rückgang durch", "Chemtrails", "Sonnencreme"]
THEMA = {"Impfungen kamen": "Impfen & Corona"}
KURZ = ["**Gast und Grundfrage:** Früher Medizinstudent und Ernährungswissenschaftler in Pharma-, Lebensmittel- und Supplementfirmen, heute Influencer „Exiled Medic“ auf Zypern. Ben fragt mehrfach, wem ein Laie glauben soll; Fabian rät zu Selbstversuch und mehreren Meinungen [seine Sicht].",
        "**Fluorid und Industrie:** Fabian sieht „follow the money“ statt Verschwörung, Ben hält den unterstellten Plan für unrealistisch komplex. Der genannte US-Bericht verbindet Fluorid erst über 1,5 mg/l im Trinkwasser mit niedrigerem IQ.",
        "**Grundpfeiler:** Mängel prüfen, Hochverarbeitetes weglassen, natürliche Fette und Gemüse essen, Giftstoffe wie Mikroplastik, Schwermetalle und Arsen meiden [seine Sicht]; dass Reiswaffeln vergleichsweise viel Arsen enthalten, sagt auch das BfR.",
        "**Gegen den Mainstream:** Er spricht über 9/11, rohe Eier, Impfungen, Chemtrails, Reich gegen Arm und Sonne ohne Sonnencreme [seine Sicht]; Ben hält mit Gegenfragen dagegen. Zu Polio, Salmonellen, Chemtrails und Sonnenscheindauer nennen Fachstellen und Messreihen andere Ergebnisse."]
DAZU = [("Gesundheit vor Steuern", "Lebenserwartung"), ("Blutbild, Statine", "Vitamin-D-Status"),
        ("Vitamin D, Darm", "Erwachsene"),
        ("Masernimpfung des Sohnes", "Gemeldete Masernfälle"), ("schwächere Sonne", "Sonnenscheindauer")]
marken('ungeskriptet', 'kowallik', M, TOP, THEMA, KURZ, DAZU, Q=Q)

# ---------- Ulrike Guérot (28 Punkte) ----------
M = {
 "Gekündigt": "u",                       # Gerichte bestätigten Kündigung wegen Täuschung bis zum BAG
 "Ein Kollege": "o",                     # Gespräch auf dem Sommerfest nicht überprüfbar ❓
 "Die Uni Bonn": "t",                    # Stellungnahme vom 31.10.2022 belegt; nennt weder Person noch Buch
 "Seit 2020": "t",                       # 61 Fälle belegt, aber in rund 20 Jahren und ohne amtliche Statistik
 "Um die 50": "t",                       # Allensbach: 44 % „besser vorsichtig“
 "Mittel für": "t",                      # Anstieg belegt, größter Sprung 2016→2017; andere Programme ❓
 "Ballweg": "t",                         # U-Haft und 19,53 € berichtet; Anklage betraf vor allem Spendengelder
 "20 Mio.": "t",                         # 19,8 Mio. Ungeimpfte; Dunkelziffer eher bei Geimpften
 "Rund 8 Mrd.": "u",                     # rund 286 Mio. € ausgegeben; 8 Mrd. nicht belegt
 "Jacques Baud": "g",                    # Listung am 15.12.2025, ohne vorherige Anhörung
 "Man weiß heute": "t",                  # Masken laut Cochrane wohl wenig Unterschied; Rest nicht geprüft
 "In der Enquete": "u",                  # Protokolle und Sudhof-Bericht geschwärzt
 "Spahn hat": "t",                       # Rüge des Rechnungshofs belegt; Masken 5,9 Mrd. €, nicht 11
 "Scheuer": "t",                         # Unterschrift vor dem EuGH-Urteil belegt; 243 Mio. € Schadenersatz
 "Mehr Aborte": "u",                     # Destatis, PEI, RKI, JAMA: kein Zusammenhang gefunden
 "Innenminister Seiters": "t",           # Rücktritt belegt; 1993, Anlass war der Einsatz in Bad Kleinen
 "In Indiens": "o",                      # eigene Beobachtung; die Unfallstatistik (2022: 168.491 Tote) sagt nichts darüber
 "Nie sei": "t",                         # kein Gutachten eingeholt – so auch das BAG; es verwarf die Beschwerde aber
 "Die EU wollte": "t",                   # Darlehensplan nicht umgesetzt, De Wever hatte Bedenken; keine Konfiszierung
 "Gaza": "t",                            # UN-Untersuchungskommission so; IGH-Urteil steht aus ❓
 "Die EU hat": "t",                      # Kredit belegt; Schuldengemeinschaft ist Deutung
 "Luxemburg": "t",                       # ungleiches Stimmgewicht belegt; Sitze 6 und 96 statt 4 und 99
 "Estland": "t",                         # rund 1,37 Mio. Einwohner; „kleiner als Berlin“ stimmt
 "Das Budget": "u",                      # Art. 314 AEUV: Parlament und Rat gemeinsam
 "Merz hat": "t",                        # alter Bundestag belegt; Linke im Bundestag dagegen, Länder mit Linke-Beteiligung dafür
 "Epstein": "o",                         # rechts nur Hinweis zum Transparenzgesetz
 "Thatcher": "t",                        # Satz belegt; Interview von 1987, nicht 1982
 "Einstein schrieb": "u",                # Brief nicht nachweisbar
}
TOP = ["Gekündigt", "Mittel für", "Um die 50", "Rund 8 Mrd.", "Man weiß heute", "Spahn hat", "Die EU wollte", "Luxemburg"]
THEMA = {"Einstein schrieb": "Hoffnung, Ethik & Haltung", "Nie sei": "Kündigung & Wissenschaft",
         "Jacques Baud": "Ukraine, Weltordnung & Frieden", "Mehr Aborte": "Corona & Aufarbeitung",
         "Merz hat": "Gesellschaft, Staat & Konformität"}
KURZ = ["**Kündigung:** Die Uni Bonn habe sie 2023 aus politischen Gründen entlassen, Auslöser seien ihre Bücher zu Corona und zum Ukrainekrieg [ihre Sicht]. Die Gerichte bestätigten die Kündigung wegen eines Plagiats bis zum BAG (März 2026).",
        "**Meinungsklima:** Seit 2016 werde die öffentliche Meinung mit Fördergeld und Algorithmen gelenkt; dahinter stehe kein Kommando, sondern selbstgesteuerte Konformität [ihre Sicht]. Die Mittel für „Demokratie leben!“ stiegen ab 2016, am stärksten von 2016 auf 2017.",
        "**Corona und Verantwortung:** Sie kritisiert Maßnahmen, Impfdruck und Kampagnen sowie aus ihrer Sicht folgenlose Vorgänge wie Masken, Maut und Schuldenpaket [ihre Sicht]. Die Vorgänge sind amtlich belegt, mehrere Zahlen weichen ab (Masken 5,9 statt 11 Mrd. €, Informationsarbeit rund 286 Mio. statt 8 Mrd. €).",
        "**Europa:** Gegen Bens Schreckensszenario setzt sie auf Utopie, Neutralität Europas und eine Europäische Republik der Regionen mit gleichem Wahlrecht [ihre Sicht]; Ben hält Identität und Machtinteressen dagegen. Ungleiches Stimmgewicht im EU-Parlament ist belegt, die genannten Sitzzahlen nicht."]
DAZU = [("Zensurnetzwerk", "Bundesprogramm"), ("Rücktritte früher", "Schutzmasken des Bundes"),
        ("Deutschland neutral", "Verteidigungsausgaben"), ("Regionen statt Nationalstaaten", "Sitze im Europäischen"),
        ("Demokratiedefizit", "Wahlbeteiligung")]
marken('ungeskriptet', 'guerot', M, TOP, THEMA, KURZ, DAZU, Q=Q)
