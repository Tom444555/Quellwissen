"""A-11 Tom-Oliver Regenauer: Marken an den Abgleich-Punkten der Folgen `masterpeace`, `kontrolle`, `trump`, `iran` und `sozialismus` (04.12.2026).
Jeder Punkt einzeln gelesen; im Zweifel „teils“ oder „offen“. Kein Urteil, wer Recht hat.
Aufruf aus dem Repo-Hauptordner (wiederholbar):  python3 werkzeug/gen/regenauer/marken_regenauer.py"""
import sys; sys.path.insert(0, 'werkzeug/vorlagen'); from marken_lib import marken
Q = sys.argv[1] if len(sys.argv) > 1 else 'quelle/gruenwissen.html'

# ---------- Masterpeace-Gespräch (18 Punkte) ----------
M = {
 "Die Internationalen Gesundheitsvorschriften": "t",  # IHR gelten; WHO ohne Zwangsbefugnis, Lockdowns nach Bundes-/Landesrecht
 "BIZ in Basel": "t",                          # BIZ als Verbund von 63 Zentralbanken belegt; Gründungszweck laut BIZ ein anderer
 "UN-Dokument „Replacement Migration“": "u",   # Bericht von 2000, Rechenszenarien statt Vorgaben
 "Die Sozialdemokratie": "t",                  # Fabians/Labour und Eugenik-Ideen belegt; „Dritter Weg“ nicht belegt
 "UNESCO-Gründungsdokument": "t",              # Zitat S. 21 belegt; rund ein Dutzend statt Dutzende; Huxleys Schrift, nicht Verfassung
 "Gastgeber: Laut Tögel": "t",                 # „sixth operational domain“ in geförderter Studie; „Atomisierung“ nicht geprüft
 "Alle Smartphones": "t",                      # BLE belegt; Code öffentlich dokumentiert; Senden nach Abschalten nicht geprüft
 "98": "t",                                    # 99,1 % der Seitenaufrufe, nicht Personen
 "Ukraine: Diia-App": "t",                     # Slogan belegt; Nutzer- und Funktionszahlen abweichend; EU-Pilot nicht gefunden
 "CO2-Budget von": "t",                        # UBA: klimaverträglich unter 1 t; kein verbindliches Budget; Tagesschau-Stelle nicht gefunden
 "Commonwealth: 56": "t",                      # 56 und 15 belegt; etwa ein Drittel; Rolle der Krone weitgehend symbolisch
 "Den Great Reset": "t",                       # gemeinsam von Charles und Schwab vorgestellt
 "Die Briten hätten den Ersten": "u",          # Blockade setzte nach Kriegsbeginn ein
 "UN als Steuerzentrale": "t",                 # Pakt belegt; Steuerkonvention als Prozess, keine UN-Steuer, „innerhalb bestehender Befugnisse“
 "Gastgeber: Japan": "u",                      # SIPRI: Platz 10, 50,2 Mrd. US-$; 300 Mrd. ist Fünfjahresziel
 "Bukele (CPAC": "g",                          # Wortlaut auf der CPAC Februar 2024 belegt
 "Deutschland wäre bei": "t",                  # rechnerisch etwa 2232; je Einwohner 28.943 € statt 24–25.000
 "Palästina sei": "t",                         # Balfour-Erklärung belegt; arabische Zusagen und Herzl-Texte nicht geprüft
}
TOP = ["BIZ in Basel", "UNESCO-Gründungsdokument", "Ukraine: Diia-App", "Commonwealth: 56", "Die Briten hätten den Ersten",
       "UN als Steuerzentrale", "Palästina sei"]
THEMA = {"UN als Steuerzentrale": "Macht & Global Governance"}
KURZ = ["**Steuerung:** Finanziell steuere ein „Zentralbankenkartell“ um die BIZ in Basel, organisatorisch die UN [seine Sicht]. Die BIZ ist laut eigener Darstellung ein Verbund von 63 Zentralbanken, 1930 im Zusammenhang mit den Reparationen gegründet.",
        "**Eugenik und Technik:** Transhumanismus sei „Eugenik 2.0“ [seine Sicht]; die zitierte Stelle steht in Huxleys UNESCO-Schrift von 1946 auf S. 21. Smartphones, die Diia-App und ein CO2-Budget könnten ein unsichtbares Gefängnis bilden [seine Sicht].",
        "**Empire und Kriege:** Das Empire lebe im Commonwealth fort, die Briten hätten den Ersten Weltkrieg mit der Seeblockade ausgelöst [seine Sicht]; in der gängigen Darstellung setzte die Blockade erst nach Kriegsbeginn ein. Krisen stärkten supranationale Institutionen bis zum „Pakt für die Zukunft“ [seine Sicht].",
        "**Auswege und Haltung:** Keine Revolution, sondern friedlicher Rückzug: Zeitkonten, alternative Geräte, Boykott; der Gastgeber widerspricht teilweise. Zionismus trennt er von Judentum, Israelis und dem Staat Israel und nennt ihn ein Herrschaftsmodell [seine Sicht]."]
DAZU = [("Wer steuert?", "Mitgliedstaaten"), ("Bürger in 15 Jahren", "Mobile Betriebssysteme"),
        ("Schulden und Japan", "Militärausgaben 2023"), ("Bukele, Staatsschulden", "Staatsverschuldung")]
marken('regenauer', 'masterpeace', M, TOP, THEMA, KURZ, DAZU, Q=Q)

# ---------- Vortrag „Bis 2030 totale Kontrolle?“ (26 Punkte) ----------
M = {
 "Quigley": "t",                  # Satz steht im Buch; Erscheinungsjahr 1966 statt 1974; Deutung offen
 "Bernays, „Propaganda“": "g",    # Zitat steht im ersten Kapitel
 "Bernays habe": "t",             # Alcoa-Fluorid belegt; Rolle Bernays' nicht gefunden; Wasser statt Zahnpasta
 "US-Gericht": "t",               # Urteil zum IQ-Risiko belegt; Bezirksgericht 09/2024, Trinkwasser, keine Punktzahl
 "Man solle keine": "u",          # Fachstellen empfehlen Fluorid-Zahnpasta in altersgerechter Menge
 "Fabian Society": "t",           # Labour-Premiers belegt; Emblem auf dem Fenster, kein offizielles Wappen
 "Moses Hess": "t",               # 1862 statt 1860; Korrespondent, nicht Gründer; Marx-Prägung belegt
 "Huxley": "t",                   # Ämter und Schrift belegt; Schrift als persönliche Ansicht zurückgewiesen; Umbenennung nicht belegt
 "Irland": "u",                   # 12,9 % ungültig, 45,8 % Beteiligung; Präsidentenwahl, keine Regierung
 "UN-Bericht": "u",               # Szenarien, ausdrücklich keine Vorhersagen oder Empfehlungen
 "Bezahlkarte": "o",              # Gesetz belegt; Verbindung zur Wallet nicht belegt
 "USA Okt.": "u",                 # 1,1 Mio. alle Gründe Jan.–Okt.; KI: 48.414
 "„30": "t",                      # Schutzziel belegt; Eigentumsübertragung nennt der Text nicht
 "Bundestag Feb.": "u",           # TEHG-Novelle 30.01.2025; nationale Festpreise standen schon fest
 "BIZ": "t",                      # „unified ledger“ als Konzept; Carstens-Zitat belegt; Sperrlisten nicht
 "Musks Großvater": "t",          # Führungsfigur belegt; keine genaue Mitgliederzahl
 "Kissinger": "t",                # Reise zur Normalisierung belegt; Auftrag Rockefellers nicht belegt
 "LifeLog": "t",                  # Datum belegt; Geheimdienstbeteiligung an Facebook nicht belegt; In-Q-Tel/Keyhole belegt
 "Österreich": "o",               # Registrierungen genannt, Anteil und Pflicht nicht geprüft
 "70": "t",                       # 51 % automatisiert; Android/iOS deckt sich; 6 Std. 38 Min.
 "Aufmerksamkeit": "o",           # Zahl ohne auffindbare Studie; biologische Messung nicht belegt
 "Starlink": "t",                 # rund 10.000 Satelliten belegt; „directed energy“ nicht genannt
 "NATO": "t",                     # sechste Domäne als offene Frage diskutiert
 "Smart Dust": "t",               # Patent belegt; Gehirn-Auslesen nicht belegt
 "IWF": "t",                      # Sonderorganisationen belegt; 16.9 nennt keine digitale ID; WFP-Biometrie im Jemen belegt
 "E-ID in Deutschland": "t",      # Start 02.01.2027 belegt; Nutzung freiwillig, Benachteiligung untersagt
}
TOP = ["Quigley", "Huxley", "Bezahlkarte", "„30", "BIZ", "LifeLog", "IWF", "E-ID in Deutschland"]
THEMA = {"Starlink": "Technokratie & Tech-Konzerne"}
KURZ = ["**These:** Die „Polykrise“ aus Demokratie, Migration, Wirtschaft, Technokratie und Global Governance sei kein Zufall, sondern laufe auf Kontrolle bis 2030 hinaus [seine Sicht]. Dass gewählte Politiker nicht die eigentliche Macht seien, begründet er mit Quigley und Bernays; die zitierten Sätze stehen in deren Büchern.",
        "**Geld und Natur:** Gemeingüter würden tokenisiert, Bargeld durch zentral abgeglichene Digitalwährungen ersetzt [seine Sicht]. Die BIZ stellte 2023 ein „unified ledger“ als Konzept vor; der 30×30-Zieltext nennt keine Eigentumsübertragung.",
        "**Technik und E-ID:** Technokratie, Starlink und Tech-Konzerne mit Geheimdienst-Startkapital dienten der Überwachung; die E-ID sei der Punkt des Widerstands [seine Sicht]. Die EUDI-Wallet soll in Deutschland am 02.01.2027 starten, ihre Nutzung ist laut Verordnung freiwillig.",
        "**Ausweg:** Andere Geräte und Software, eigene Informationswege, „kognitive Souveränität“ und ein glückliches Leben als „wahre Revolution“. Viele genannte Dokumente existieren; einzelne Zahlen weichen von den Quellen ab (Irland-Wahl, KI-Entlassungen, Fluorid-Urteil)."]
DAZU = [("Irland 2025", "Irland"), ("Migration: Bezahlkarte", "Wanderungssaldo"), ("Insolvenzen und Entlassungen", "USA, Oktober 2025"),
        ("WEF-Bericht September 2025", "Nationaler CO2-Preis"), ("Smartphone: Bots", "Mobile Betriebssysteme")]
marken('regenauer', 'kontrolle', M, TOP, THEMA, KURZ, DAZU, Q=Q)

# ---------- REALTALK-Gespräch: Trump, Epstein, Musikindustrie (24 Punkte) ----------
M = {
 "Der GENIUS Act": "t",           # kein CBDC-Verbot im Gesetz; Deckung mit Staatsanleihen belegt, „Umschuldung“ nicht
 "Ziel sei": "o",                 # nur Daten zum Bargeldumlauf; Zahlungsverhalten nicht geprüft
 "Joi Ito": "g",                  # MIT-Bericht: 850.000 US-$, Ito ging Spenden nach
 "US-Staatsschulden": "t",        # rund 37,6–38,5 Billionen; Zahl im Gespräch unvollständig
 "Roger Ver": "t",                # Festnahme 2024 belegt; er räumte Nichtmeldung ein und zahlte knapp 50 Mio.
 "Trump habe vor": "t",           # Memo: keine „Klientenliste“; Versprechen nicht geprüft
 "Das Gefängnisvideo": "t",       # Kameras laut Generalinspekteur unzuverlässig; fehlende Minute nicht geprüft
 "Regenauer hält": "u",           # Suizid amtlich festgestellt; keine widersprechenden Belege
 "Über 1.000": "t",               # über 1.000 Betroffene belegt; Befragungen nicht geprüft
 "Trumps Erlasse": "t",           # Datenteilung per EO 14243 belegt; Palantir und IRS nicht genannt
 "JPMorgan": "t",                 # Vergleiche belegt; Summen öffentlich bekannt
 "Eine Richterin": "t",           # Tat und Zuteilung belegt; Zusammenhang nicht belegt
 "Mark Carney": "t",              # Premier über Parteivorsitz belegt; Wahlkreis im April 2025 gewonnen
 "Die UNO": "t",                  # Costa-Interview 2009 im Observer, kein UN-Bericht 2019; Aussage ähnlich
 "Beim ersten Fall": "o",         # OPR-Bericht zu Acosta; Rolle des FBI nicht geprüft
 "Combs": "g",                    # zwei von fünf Punkten, je bis zu zehn Jahre
 "Die Staatsanwältin": "o",       # Comey im Prozess belegt; frühere Fälle und Verwandtschaft nicht geprüft
 "Brett Ratner": "t",             # Doku und Vorwürfe 2017 belegt; „Flucht nach Israel“ ohne Quelle
 "Michael Jacksons": "o",         # Arzt wegen fahrlässiger Tötung verurteilt; für die Vermutung kein Beleg
 "Prince": "u",                   # Gerichtsmedizin: versehentliche Fentanyl-Überdosis
 "Anne Heches": "u",              # Mini Cooper, Tod als Unfall eingestuft
 "Avicii": "o",                   # Cornell: Suizid festgestellt; übrige nicht geprüft, keine Quelle zur Doku
 "Beim ARD": "g",                 # Zentrum für Politische Schönheit nannte sich als Urheber, Bus belegt
 "Höcke": "o",                    # zum Gesprächsstil keine Daten
}
TOP = ["Der GENIUS Act", "Trump habe vor", "Regenauer hält", "JPMorgan", "Die UNO", "Combs", "Michael Jacksons"]
THEMA = {"Roger Ver": "Geld, Krypto & Tech", "Beim ersten Fall": "Epstein-Akten", "Die UNO": "Banken & Mafia",
         "Trumps Erlasse": "Trump & US-Politik"}
KURZ = ["**Geld:** Der GENIUS Act und Stablecoins seien ein Weg zu vollständig digitalem, überwachbarem Geld; Bitcoin sei zum Anlageprodukt geworden [seine Sicht]. Ein CBDC-Verbot enthält das Gesetz nicht; Stablecoins müssen u. a. mit Staatsanleihen gedeckt sein.",
        "**Epstein:** Die Trump-Regierung rudere bei den Akten zurück; Regenauer zweifelt am Tod und meint, die eigentliche „Liste“ sei längst öffentlich [seine Sicht]. Amtliche Stellen stellten Suizid fest und fanden keine „Klientenliste“.",
        "**Banken, Mafia, Musik:** Großbanken, Mafia, Geheimdienste und Politik seien verflochten, auch in der Musikindustrie [ihre Sicht]. JPMorgan und Deutsche Bank zahlten in Vergleichen 290 bzw. 75 Mio. US-$; Combs wurde in zwei von fünf Punkten schuldig gesprochen.",
        "**Stars und Deutschland:** Abstürze und Todesfälle von Stars deuten die Sprecher als fremdgesteuert, meist ausdrücklich als Vermutung [ihre Sicht]. Politik sei Fernsehen und der Nationalstaat werde zugunsten der UN geschwächt [seine Sicht]; Höckes Gesprächsstil lobt er, dessen Identitätsbegriff teilt er nicht."]
DAZU = [("Kaltstart: GENIUS Act", "US-Bundesschulden"), ("Epstein-Geld am MIT", "Epsteins Spenden"),
        ("Franklin-Fall und die Banken", "Epstein-bezogene")]
marken('regenauer', 'trump', M, TOP, THEMA, KURZ, DAZU, Q=Q)

# ---------- REALTALK „Good Morning Germany“: Iran und Energiekrise (20 Punkte) ----------
M = {
 "Merz": "g",                          # Paris 17.04.2026: Minenräumung und Seeaufklärung unter Bedingungen
 "Gastgeber: Narrativ": "t",           # gemeldete Zahlen 3.117 bis über 36.500, keine Quelle mit 40.000–90.000
 "Gastgeber: das": "o",                # IAEA-Feststellung zur Kooperation; kein Stand einer Waffe
 "Gastgeber: Netanjahu": "t",          # IStGH-Haftbefehl belegt; Völkermord nicht Gegenstand, übriger Vorwurf ohne Beleg
 "Die IEA": "g",                       # Tracker der IEA belegt
 "Die „niemals": "t",                  # US-Blockade iranischer Häfen ab 13.04.2026; Zweck ist Deutung
 "Europa": "t",                        # Asien als Hauptabnehmer belegt; Rang Europas nicht ausgewiesen
 "Der Iran-Krieg": "g",                # Krieg ab 28.02.2026, Hormus gesperrt
 "Gastgeber: Friedensgespräche": "t",  # Waffenruhe und Gespräche in Islamabad belegt; Absage und Bruch nicht geprüft
 "Die deutsche Bürger-Wallet": "u",    # Start 02.01.2027; keine Kopplung an Energiekontingente
 "Burmah Oil": "t",                    # 1886 statt 1883; Anglo-Persian, Castrol und BP belegt
 "Gastgeber: 1953": "g",               # CIA-Geschichte: Putsch unter CIA-Leitung
 "Regenauer: Hitler": "t",             # Fords Serie und Hitlers Lob belegt; Abschreiben großer Teile nicht belegt
 "Gastgeber: Kellogg": "t",            # Eugenik-Stiftung und Empfehlungen belegt; 40 Adoptivjungen nicht belegt
 "Carney": "u",                        # Premierminister; Partei gewann die Wahl 2025
 "Die erste Zentralbank": "t",         # 1791 statt 1832; ausländische Anteile nicht geprüft
 "Regenauer spricht": "o",             # nur Einordnungshinweis, keine Daten
 "Bei Spotify": "t",                   # 60.000 täglich bei Deezer; für Spotify keine Zahl
 "Deutschland habe": "g",              # 6,6 Mio. € vom 28.02. bis 27.03.2026 genehmigt
 "Wagenknecht": "o",                   # Ermittlungen belegt; Genehmigung durch Selenskyj nicht festgestellt
}
TOP = ["Die IEA", "Die „niemals", "Der Iran-Krieg", "Die deutsche Bürger-Wallet", "Burmah Oil", "Gastgeber: 1953", "Carney"]
THEMA = {"Der Iran-Krieg": "Iran-Krieg & Weltbühne", "Gastgeber: Friedensgespräche": "Iran-Krieg & Weltbühne"}
KURZ = ["**Energiekrise:** Den IEA-Maßnahmen-Tracker und viele Raffineriebrände sieht Regenauer als Zeichen einer langen Krise mit Rationierung und Zuteilung über die Bürger-Wallet [seine Sicht]. Den Tracker betreibt die IEA; eine Kopplung der Wallet (Start 02.01.2027) an Energiekontingente sehen die geprüften Angaben nicht vor.",
        "**Krieg als Bühne:** Der Iran-Krieg sei eine „Truman Show“, Trumps Ankündigungen dienten der Marktmanipulation [seine Sicht]. Belegt sind der Kriegsbeginn am 28.02.2026, die Sperrung von Hormus und die US-Blockade iranischer Häfen ab 13.04.2026.",
        "**Iran kein Gegenpol:** Hohe Impfquote, Digitalwährung und E-ID; seit Burmah Oil und der Anglo-Persian Oil Company sei der Iran Teil des britisch-amerikanischen Zugriffs [seine Sicht]. Burmah Oil gründete die Anglo-Persian; den Putsch 1953 beschreibt eine interne CIA-Geschichte als „unter CIA-Leitung“.",
        "**Macht und Auswege:** Albert-Pike-Brief, Deagel-Liste und Georgia Guidestones weist er zurück; belegbar sei Macht nur bis zu Banken und Thinktanks [seine Sicht]. Als Auswege nennt er, den Gegner nicht zu überschätzen, sich lokal zu vernetzen und Telefone ohne Big Tech zu nutzen."]
DAZU = [("Teaser und Nachrichtenblock", "Genehmigte"), ("IEA-Maßnahmen-Tracker", "Straße von Hormus 2024"),
        ("„Trading Desk“", "Ölpreis Brent"), ("Orwells ewiger Krieg", "Proteste im Iran, Januar")]
marken('regenauer', 'iran', M, TOP, THEMA, KURZ, DAZU, Q=Q)

# ---------- REALTALK-Gespräch: Sozialismus, Zionismus und NS-Zeit (20 Punkte) ----------
M = {
 "Moses Hess:": "t",              # 1812 in Bonn belegt; Korrespondent, Chefredaktion nicht genannt
 "Hess habe": "t",                # Zusammenarbeit belegt, Hinführung ungeklärt; Marx verspottete ihn im Manifest
 "SPD": "t",                      # Inschrift belegt; Urheber nicht genannt
 "Labour": "t",                   # Beteiligung an der Labour-Gründung belegt; 80 % nicht gefunden
 "Huxley": "t",                   # Stelle zu Eugenik belegt; Weg zum Transhumanismus nicht behandelt
 "Rhodes": "t",                   # Glen Grey Act 1894 belegt; Apartheid als System ab 1948
 "Hess’": "g",                    # 1862, frühes zionistisches Buch, Einfluss auf Herzl
 "Transfer-Abkommen": "t",        # Haavara belegt; Motiv ist Deutung, Streit in der Bewegung
 "Verfolgung": "t",               # rund 60.000 nach Palästina bis 1939, rund 400.000 insgesamt ausgewandert
 "Hitler habe": "g",              # USHMM: sechs Millionen ermordete Juden
 "Balfour": "t",                  # Brief Balfours an Rothschild; unterzeichnet von Balfour; Entwurf nicht geprüft
 "Reparationen": "t",             # 132 Mrd. Mark 1921, Young-Plan 112 Mrd. bis 1988; gezahlt rund 25 Mrd.
 "Betar-Gründer": "t",            # Marineschule 1934 mit Mussolinis Zustimmung belegt; Verallgemeinerung ist Deutung
 "UN-Abstimmung": "t",            # Resolution 181 am 29.11.1947 belegt; Erpressung ohne Beleg
 "Prescott Bush": "t",            # Artikel und UBC-Beschlagnahme belegt; Artikel sieht keine NS-Neigung
 "Die Wall Street": "o",          # Forschung zur NSDAP-Finanzierung uneinheitlich; ausländische Geldgeber nicht behandelt
 "Dawes": "o",                    # nur BIZ-Rahmen belegt; Personen nicht geprüft
 "Raffi Eitan": "t",              # Eitan gehörte zum Einsatzteam; Festnahme am 11.05.1960, nicht in den 80ern
 "Wilsons": "o",                  # eigene Interpretation, nur Einordnungshinweis
 "Israels": "t",                  # rund 403.000 Beschäftigte; 17,3 % BIP, 56,4 % Exporte; „geheimdienstnah“ nicht abgegrenzt
}
TOP = ["Hess habe", "Labour", "Rhodes", "Transfer-Abkommen", "UN-Abstimmung", "Prescott Bush", "Die Wall Street", "Israels"]
THEMA = {"Reparationen": "NS-Zeit, Geld & Weltkriege", "Hitler habe": "NS-Zeit, Geld & Weltkriege",
         "UN-Abstimmung": "Zionismus-Geschichte & Palästina", "Betar-Gründer": "Zionismus-Geschichte & Palästina"}
KURZ = ["**Anliegen:** Judentum, Israelis, israelische Regierung und Zionismus seien auseinanderzuhalten; Zionismus sei eine politische, keine religiöse Idee [seine Sicht]. Anlass ist sein Artikel „Das ‚arabische Problem‘“.",
        "**Moses Hess:** Hess (1812–1875) habe die Grundlagen für Sozialismus und Zionismus gelegt [seine Sicht]. Geburtsjahr, die Grabinschrift „Vater der deutschen Sozialdemokratie“ und „Rom und Jerusalem“ (1862) sind belegt; ob Hess Marx und Engels zum Sozialismus brachte, ist laut den Quellen nicht geklärt.",
        "**Fabians, Empire, Zionismus:** Fabian Society, Rhodes, Milner und der Round Table verbänden Kollektivismus, Eugenik und Kolonialismus; der Zionismus sei von Anfang an auf Vertreibung angelegt, das Haavara-Abkommen ein Kolonisierungsinstrument gewesen [seine Sicht]. Laut bpb sollte Haavara (1933) deutschen Juden die Auswanderung nach Palästina mit einem Teil ihres Vermögens ermöglichen; Resolution 181 (29.11.1947) ist belegt.",
        "**NS-Zeit und heute:** Gastgeber und Gast sehen anglo-amerikanische Finanziers hinter Hitlers Aufstieg [ihre Sicht] und lehnen jede Verklärung Hitlers ab. Die Forschung bewertet die Finanzierung der NSDAP vor 1933 unterschiedlich; die Beschlagnahme der Union Banking Corporation 1942 ist belegt, derselbe Guardian-Artikel sieht keine NS-Neigung Prescott Bushs. Tech-Konzerne seien mit israelischen Sicherheitsfirmen verflochten [seine Sicht]."]
DAZU = [("das Transfer-Abkommen", "Jüdische Auswanderung"), ("UN-Abstimmung: die Erpressungs", "UN-Generalversammlung"),
        ("NS-Verklärung", "Opfer von Holocaust"), ("Gastgeber: Reparationen", "Reparationen"),
        ("Israels Tech-Sektor", "Israels Hightech-Sektor")]
marken('regenauer', 'sozialismus', M, TOP, THEMA, KURZ, DAZU, Q=Q)
