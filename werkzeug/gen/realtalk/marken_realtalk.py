"""A-12 REALTALK MEDIA: Marken an den Abgleich-Punkten der Folgen `krah`, `wisnewski`, `schrang`, `pohlmannraf`, `pohlmannschmidt`, `leppe`, `schoening` und `corona2` (04.12.2026).
Jeder Punkt einzeln gelesen; im Zweifel „teils“ oder „offen“. Kein Urteil, wer Recht hat.
Aufruf aus dem Repo-Hauptordner (wiederholbar):  python3 werkzeug/gen/realtalk/marken_realtalk.py"""
import sys; sys.path.insert(0, 'werkzeug/vorlagen'); from marken_lib import marken
Q = sys.argv[1] if len(sys.argv) > 1 else 'quelle/gruenwissen.html'

# ---------- Maximilian Krah (20 Punkte) ----------
M = {
 "Die AfD sei keine": "t",              # Einstufung 2025, vom VG Köln vorerst ausgesetzt; Gericht sieht zugleich verfassungsfeindliche Bestrebungen
 "Nach der Europawahl": "t",            # Abgeordneter belegt; Parteivorstand nicht geprüft
 "Er stehe ständig": "t",               # Berichte über Ermittlungen belegt; Grund „Ideen“ ist Deutung
 "Krah sitzt": "g",                     # Direktmandat 2025
 "Bis Ende des Jahrzehnts": "t",        # Rückgang auf 1,32 belegt; Vorausberechnung 1,0 nicht geprüft
 "Thiel halte": "t",                    # Interview belegt; Rangfolge der Gefahren nicht in der Quelle
 "Der Sozialstaat koste": "g",          # Eurostat 30,87 % (2024)
 "Die Zahl der Beamten": "t",           # +95.900 in einem Jahr; Ampel-Zeit gesamt nicht geprüft
 "5-%-Ziel": "t",                       # „bei zwei“ belegt; 40 % des Haushalts nicht geprüft
 "Rüstungsgüter": "t",                  # Anstieg der Ausgaben belegt; „im Depot“ nicht geprüft
 "Columbia": "t",                       # Einigung Columbia belegt; Harvard nicht geprüft
 "Jeff Bezos": "o",                     # nicht geprüft; für einen Kauf der Vogue keine Quelle gefunden
 "Im Wahlkreis": "t",                   # AfD im Wahlkreis knapp hinter SPD; Stadtteile und Wählergruppen nicht erfasst
 "Die Türkei liege": "t",               # 1,48 (2024); Schrumpfen nicht geprüft
 "Afghanen": "o",                       # keine Quelle geprüft
 "Deutschland habe ein": "t",           # 14 Jahre belegt; § 182 und § 174 schützen darüber hinaus
 "„60 Missbrauchsfälle": "t",           # rund 45 Fälle je Tag im Hellfeld; Größenordnung ähnlich
 "Katholische Kirche": "g",             # MHG-Studie: Versetzungen, vernichtete oder manipulierte Akten
 "Die Bundeszentrale": "o",             # Forderung; Behörde wurde umbenannt, besteht fort
 "Bei Wiederholungstätern": "o",        # nicht geprüft
}
TOP = ["Die AfD sei keine", "Bis Ende des Jahrzehnts", "Thiel halte", "Der Sozialstaat koste", "5-%-Ziel",
       "Im Wahlkreis", "Deutschland habe ein", "Die Bundeszentrale"]
KURZ = ["**AfD und Nazi-Vorwurf:** Krah weist den Vorwurf zurück und beschreibt die AfD als Sammelbecken von Kritikern der Euro-Rettung, der Grenzöffnung 2015 und der Corona-Politik [seine Sicht]. Der Verfassungsschutz stufte die AfD 2025 als „gesichert rechtsextremistisch“ ein; das VG Köln untersagte im Februar 2026 vorerst, die Einstufung zu verwenden (nicht rechtskräftig), und sah zugleich verfassungsfeindliche Bestrebungen innerhalb der Partei.",
        "**Demografie und KI:** Das seien die großen Zukunftsfragen; Automatisierung solle fehlende Arbeitskräfte ersetzen, zugleich warnt er vor Manipulation und einer Tech-Oligarchie um Thiel [seine Sicht]. Die Geburtenziffer lag 2025 bei 1,32 Kindern je Frau.",
        "**Staat und Rüstung:** Er wolle einen starken, schlanken Staat; Sozialstaat und Verwaltung seien zu groß, das 5-%-Ziel der NATO nicht finanzierbar [seine Sicht]. Die rund 30 % des BIP für Sozialschutz decken sich mit Eurostat.",
        "**Migration und Kinderschutz:** Einwanderer seien nach Gruppen zu unterscheiden, türkeistämmige Wähler sieht er als Partner [seine Sicht]. Er will keine externe Sexualkunde an Grundschulen und härtere Strafen; zur Kirche spricht er von einem „Schweigekartell“ – die MHG-Studie nennt Versetzungen und vernichtete Akten."]
DAZU = [("Demografie und KI als Überlebensfrage", "Geburtenziffer"), ("Neoliberal? Sozialstaat und Beamte", "Ausgaben"),
        ("Rüstung als schlechteste Konjunkturpolitik", "Verteidigungsausgaben 2"), ("Das 5-%-Ziel und das US-Handelsdefizit", "Verteidigungsausgaben"),
        ("Türkische Wähler und die Geburtenrate", "Bundestagswahl 2025")]
marken('realtalk', 'krah', M, TOP, None, KURZ, DAZU, Q=Q)

# ---------- Gerhard Wisnewski, 9/11 (18 Punkte) ----------
def gegenstimme_einordnen():
    """Der Umbau hatte die Gegenstimme zu WTC 7 als eigenen Punkt ohne Aussage angelegt („(Gegenstimme zu WTC 7) – passend zu.“).
    Sie gehört zum Punkt davor (Architects & Engineers) und wird dort angehängt. Wiederholbar."""
    import json, re
    h = open(Q).read(); m = re.search(r'(<script type="application/json" id="daten">)(.*?)(</script>)', h, re.S); d = json.loads(m.group(2))
    R = {r['id']: r for r in next(x for x in d['autoren'] if x['id'] == 'realtalk')['reiter']}
    P = next(b for b in R['wisnewskiabgleich']['bloecke'] if b['typ'] == 'bilanz')['punkte']
    i = next((i for i, p in enumerate(P) if p['a'].startswith('(Gegenstimme zu WTC 7)')), None)
    if i is None: return
    ziel = next(p for p in P if p['a'].startswith('Architects & Engineers'))
    ziel['s'] += ' **Gegenstimme:** ' + P[i]['s']
    if P[i].get('q') and P[i]['q'] not in ziel.get('q', ''): ziel['q'] = ' · '.join(x for x in (ziel.get('q'), P[i]['q']) if x and x != '–')
    del P[i]
    for b in R['wisnewski']['bloecke']:
        if b['typ'] == 'folge':
            for k in b.get('kacheln', []):
                if k[1] == 'Abgleich-Punkte': k[0] = str(len(P))
    h = h[:m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + h[m.end(2):]
    open(Q, 'w').write(h); print('wisnewski: Gegenstimme zu WTC 7 in den Punkt davor eingeordnet,', len(P), 'Punkte')
gegenstimme_einordnen()
M = {
 "WDR-Film und Spiegel 2003": "t",      # Spiegel-Titel 08.09.2003 belegt; Kriegsgrund und „Kampagne“ nicht geprüft
 "WDR-Runde als": "t",                  # Sendung vom 10.09.2003 belegt; Bezug naheliegend, nicht bestätigt
 "Gastgeber: 65 %": "u",                # Umfrage 2006: 36 %
 "Ein Strategiepapier": "g",            # PNAC-Papier, September 2000
 "Erstmals in der Geschichte": "g",     # Bündnisfall 12.09.2001
 "„Täter binnen 48 Stunden": "u",       # 9/11-Kommission: 19 Entführer im Auftrag von Al-Qaida; Zeitpunkt der Fotos nicht geprüft
 "Die Opfer „hat’s": "g",               # 2.977 Tote
 "Shanksville: Laut": "t",              # Satz als erster Eindruck berichtet; Absturz von United 93 laut Kommission
 "Pentagon: Eine Boeing": "u",          # Kommission und ASCE: Einschlag von American 77
 "Keine Abfangjäger": "t",              # späte Meldungen an NEADS belegt; „Routine-Begleitung“ nicht geprüft
 "Zeitablauf: vier": "g",               # vier Einschläge, Zeiten laut Kommission
 "Architects & Engineers": "u",         # NIST: Feuer, keine Hinweise auf Sprengung; die Gegenstudie (UAF) steht im selben Punkt
 "Ausweis eines Täters": "t",           # Fund erwähnt; Zustand nicht im Original geprüft
 "Gastgeber: bis zu 100": "t",          # fünf Festnahmen belegt, ohne Belege für Vorwissen; „bis zu 100“ nicht gefunden
 "Wesley Clark": "g",                   # Interview 2007, Iran als letztes Land
 "Patriot Act als": "t",                # Unterzeichnung 26.10.2001; Seitenzahl nicht geprüft
 "Folgen: „Krieg": "t",                 # Kriege und Kosten belegt; Deutung nicht prüfbar
 "Die „Schnüffelindustrie“": "t",       # Budget stieg; Bericht nennt den 11.9. nicht als Grund
}
TOP = ["WDR-Film und Spiegel 2003", "Ein Strategiepapier", "„Täter binnen 48 Stunden", "Shanksville: Laut",
       "Pentagon: Eine Boeing", "Keine Abfangjäger", "Folgen: „Krieg", "Die „Schnüffelindustrie“"]
THEMA = {"Die Opfer „hat’s": "Der 11. September – Ablauf & Zweifel", "Wesley Clark": "Vorgeschichte & Krieg gegen den Terror",
         "Folgen: „Krieg": "Kriege & Migration"}
KURZ = ["**Ausgangspunkt:** Seine Recherche zur RAF-Spätzeit ab 1992 habe ihn gelehrt, dieselben Muster am 11.9. zu erkennen; die offizielle Darstellung könne nicht stimmen [seine Sicht]. Die 9/11-Kommission ordnet die Anschläge 19 Entführern im Auftrag von Al-Qaida zu.",
        "**Vorgeschichte:** Ein Strategiepapier (2000) sprach von einem Ereignis „wie Pearl Harbor“ – der Satz steht im Papier des Project for the New American Century. Nach dem Kalten Krieg habe der Westen mit dem islamistischen Terror einen neuen Feind gebraucht [seine Sicht].",
        "**Der Tag:** Keine Abfangjäger, ein unversehrter Ausweis, am Pentagon ein unmögliches Manöver, in Shanksville „kein Flugzeug“ [seine Sicht]. Laut 9/11-Kommission schlugen American 77 im Pentagon und United 93 bei Shanksville ein; die Luftverteidigung erfuhr spät oder erst nach dem Absturz davon.",
        "**Gegenwind und Folgen:** Spiegel-Titel, eine WDR-Runde, die er „Tribunal“ nennt, Ende beim WDR. Als Folgen sieht er „Krieg, Konfrontation und Kontrolle“ bis zu KI und Drohnen [seine Sicht]; das US-Geheimdienstbudget stieg von 26,7 Mrd. US-$ (1998) auf 53,1 Mrd. (2010)."]
DAZU = [("fehlenden Abfangjäger", "Ablauf am 11. September"), ("Shanksville", "Todesopfer der Anschläge"),
        ("Patriot Act und die Länderliste", "US-Kosten der Kriege"), ("Schnüffelindustrie", "US-Geheimdienstbudget")]
marken('realtalk', 'wisnewski', M, TOP, THEMA, KURZ, DAZU, Q=Q)

# ---------- Heiko Schrang und Kayvan Soufi-Siavash (17 Punkte) ----------
M = {
 "„Jetzt haben sie den Jahrgang 2008": "t",   # Fragebogen und Musterung ab Jahrgang 2008 Pflicht; Dienst bleibt freiwillig
 "Man kann gemustert werden": "g",           # Art. 4 Abs. 3 GG
 "Köhler habe": "t",                         # Rücktritt 31.05.2010 belegt; Interview im Deutschlandradio Kultur; Weißbuch nicht geprüft
 "Golf von Tonkin": "t",                     # NSA-Studie: Angriff am 2.8. ja, am 4.8. nein; Morrison nicht geprüft
 "Hollywood sei ein Werkzeug": "t",          # bpb: Militär prüft Drehbücher; Top Gun nicht geprüft
 "Das Buch „Endlich Frieden“": "g",          # Besprechung nennt 100 Autoren, darunter die genannten
 "Die Bundeswehr werbe": "o",                # Werbekampagnen nicht ausgewertet
 "Die Bundeswehr lasse": "o",                # Personalzahlen; Umgang mit Erkrankten nicht geprüft
 "Geopolitische Interessen": "o",            # Höchststand der Ausgaben belegt; Aussage über Gewinne nicht geprüft
 "Vietnam: 2–3": "t",                        # 58.220 US-Gefallene; vietnamesische Zahlen nicht geprüft
 "Uranmunition": "o",                        # nicht im Einzelnen geprüft
 "„NATO verbrennt": "o",                     # Forderung; rechts nur Ausgabenzahlen
 "Hitler sei „nachweislich“": "u",           # keine Belege für Mitwirkung von Zionisten; Holocaust vom NS-Regime geplant; Finanzierung nicht geprüft
 "Der Krieg sei in Planung": "t",            # Aufrüstung belegt; „in Planung“ nicht prüfbar
 "„Ein Drittel des Planeten": "u",           # ITU: rund ein Viertel offline, nicht 50 %; Smartphones nicht geprüft
 "Warner Music": "g",                        # Einigung und Partnerschaft am 25.11.2025
 "Zitat: erst Freiwilligkeit": "t",          # Gesetz sieht diesen Ablauf vor; Wortlaut und Datum nicht geprüft
}
TOP = ["„Jetzt haben sie den Jahrgang 2008", "Man kann gemustert werden", "Golf von Tonkin", "Hollywood sei ein Werkzeug",
       "Das Buch „Endlich Frieden“", "Die Bundeswehr werbe", "Hitler sei „nachweislich“", "Der Krieg sei in Planung"]
THEMA = {"Die Bundeswehr werbe": "Bilder, Medien & Propaganda", "Die Bundeswehr lasse": "Wehrdienst, Bundeswehr & Verweigerung",
         "Geopolitische Interessen": "Macht, Geld & Rüstung", "Der Krieg sei in Planung": "Macht, Geld & Rüstung",
         "Zitat: erst Freiwilligkeit": "Wehrdienst, Bundeswehr & Verweigerung"}
KURZ = ["**Kernthese:** Krieg brauche Personal – verweigerten genug Menschen („20 % Sand im Getriebe“), finde er nicht statt [ihre Sicht]. Das Recht zu verweigern steht in Art. 4 Abs. 3 GG; seit 2026 ist die Musterung für Männer ab Jahrgang 2008 Pflicht, der Dienst bleibt freiwillig.",
        "**Bilder:** Bundeswehr-Werbung und Hollywood zeigten Abenteuer statt Tod, Opferbilder würden vermieden; Veteranen mit Prothesen sollten an Schulen sprechen [ihre Sicht]. Die bpb beschreibt, dass Militärs bei Filmen mitentscheiden, was gezeigt wird.",
        "**Geschichte:** Tonkin, Lusitania und die Brutkastenlüge nennen sie als Kriegslügen; laut NSA-Studie fand der zweite Angriff im Golf von Tonkin nicht statt, der erste schon. Soufi-Siavash sagt, Zionisten hätten am Holocaust mitgewirkt – dafür kennt die Geschichtsforschung keinen Beleg; geplant und ausgeführt wurde er vom NS-Regime, seinen Verbündeten und Kollaborateuren.",
        "**Buch und Streitpunkt:** Anlass ist das Buch „Endlich Frieden“ mit 100 Autoren. Ob ein Palantir-Investor wie Philip Hopf darin stehen darf: Der Gastgeber spricht von aktiver Kriegsfinanzierung, Schrang von Vergebung und Dialog."]
DAZU = [("Rettungsboot", "Militärpersonal"), ("Uranmunition, Frieder Wagner", "Militärausgaben 2024"),
        ("Vaterland, Markt", "Verteidigungsausgaben"), ("Ohne Armee", "Verteidigungsausgaben 2")]
marken('realtalk', 'schrang', M, TOP, THEMA, KURZ, DAZU, Q=Q)

# ---------- Dirk Pohlmann, RAF und Geheimdienste (19 Punkte) ----------
M = {
 "Gastgeber: Gladio als Teil": "g",          # Bundesregierung 2013: Lager und Übungen in Berlin
 "Urbach sei „überführt“": "g",              # 1971 enttarnt
 "58.000 Amerikaner": "g",                   # 58.220 US-Gefallene
 "Die ersten Sprengstoffe": "t",             # Urbach lieferte Waffen und Molotowcocktails; „die ersten“ und Springer-Blockade nicht geprüft
 "BKA: erster Chef Dickopf": "t",            # drei Viertel NSDAP, zwei Drittel SS; Dickopf erst ab 1965 Präsident
 "Ein für die Verfolgung": "t",              # Josef Ochs belegt; Leitung eines Referats nicht ausdrücklich genannt
 "Verena Becker sei": "g",                   # OLG Stuttgart: Informationen gegen Geld Anfang der 1980er
 "Schleyer: SS-Mann": "t",                   # SS und Prag belegt; „heruntergespielt“ ist Deutung
 "Die Toten von Stammheim": "u",             # amtlich Suizid; Wiederaufnahme 2012 abgelehnt
 "Gastgeber: Bei Klette": "t",               # Waffen belegt; „Panzerfaust-Attrappe“ statt Granate
 "Pohlmann: Von der dritten": "t",           # Anklage gegen Klette, kein Urteil; Gesamtübersicht nicht geprüft
 "Ohnesorg sei „hingerichtet“": "t",         # Freispruch und Stasi-IM belegt; kein Stasi-Auftrag gefunden
 "Gladio als Netz": "t",                     # EP-Entschließung 1990; Stärke in Italien und Türkei nicht geprüft
 "Der Regisseur der BBC-Serie": "t",         # Tod im Zollbereich belegt; Gift-Behauptung ohne Quelle
 "Gastgeber: Fake-Angriff": "t",             # Angriff vom 4.8.1964 gab es nicht, den vom 2.8. schon
 "MKUltra: fast alle Akten": "t",            # Vernichtung 1973 belegt; „10 %“ nicht genannt
 "MKUltra sei „hochoffiziell“": "t",         # Turner 1977 bestätigt; Kinder nicht genannt
 "Lookout Mountain": "t",                    # über 6.500 Filme, viele geheim; Hollywood-Produktionen nicht genannt
 "Gastgeber: Die NPD sei": "t",              # V-Leute in Vorständen belegt, unter 15 % (1990er/2000er); Gründungszeit nicht geprüft
}
TOP = ["Die ersten Sprengstoffe", "BKA: erster Chef Dickopf", "Verena Becker sei", "Ohnesorg sei „hingerichtet“",
       "Gladio als Netz", "Pohlmann: Von der dritten", "MKUltra sei „hochoffiziell“", "Schleyer: SS-Mann"]
THEMA = {"Gastgeber: Gladio als Teil": "Geheimdienste & Unterwanderung", "Urbach sei „überführt“": "Geheimdienste & Unterwanderung",
         "Ohnesorg sei „hingerichtet“": "68er, Schah & Ohnesorg", "Gastgeber: Fake-Angriff": "Vietnam & Ho Chi Minh",
         "MKUltra: fast alle Akten": "LSD, MKUltra & Rituale", "MKUltra sei „hochoffiziell“": "LSD, MKUltra & Rituale",
         "Gastgeber: Die NPD sei": "Geheimdienste & Unterwanderung"}
KURZ = ["**Ausgangspunkt:** Schahbesuch 1967 und der Tod Benno Ohnesorgs. Der Schütze Kurras wurde freigesprochen und 2009 als inoffizieller Stasi-Mitarbeiter bekannt; einen Stasi-Auftrag für den Schuss fanden die Ermittler nicht.",
        "**V-Leute:** Peter Urbach, die Wohnung Volker Weingrabers und Verena Becker stehen für seine These, dass der Staat die Szene früh durchdrang und nutzte [seine Sicht]. Urbach als V-Mann mit Waffenlieferungen und Becker als bezahlte Quelle sind amtlich belegt.",
        "**Hippies, Okkultes und Italien:** Der Gastgeber bringt Laurel Canyon, Manson und MKUltra ein, Pohlmann spricht über LSD und Rituale; MKUltra bestätigte der CIA-Direktor 1977. Den Mord an Aldo Moro sieht Pohlmann nach demselben Muster wie die Schleyer-Entführung [seine Sicht].",
        "**RAF heute:** Drei Generationen, Stammheim, Schleyers SS-Vergangenheit, Klette; Pohlmann fordert eine Wahrheitskommission. Schleyers SS-Mitgliedschaft ist belegt; der Tod in Stammheim ist amtlich als Suizid eingestuft."]
DAZU = [("Adenauer-Staat und das BKA", "BKA-Führung"), ("58.000 gegen drei Millionen", "US-Gefallene"),
        ("Lookout Mountain, MKUltra", "MKUltra")]
marken('realtalk', 'pohlmannraf', M, TOP, THEMA, KURZ, DAZU, Q=Q)

# ---------- Dirk Pohlmann: Geheimdienste, Epstein und Helmut Schmidt (20 Punkte) ----------
M = {
 "Ausstieg 2015": "t",                  # Preis und Ende 2015 belegt; Umschnitt nur seine Darstellung, keine Stellungnahme gefunden
 "Eine Pipeline sei": "t",              # Weiss und „Farewell“ belegt; Explosion nur bei Journalisten, keine amtliche Bestätigung
 "Weiss sei aus": "t",                  # Tod am Watergate belegt; Gerichtsmediziner: Suizid, Deutung der Kollegen nicht geprüft
 "Schmidt wurde über": "t",             # Votum 256 zu 235 belegt; US-Geld ohne Quelle
 "Das Geld der Flick": "o",             # Flick-Ausschuss belegt, US-Herkunft nicht genannt
 "Erdgas-Röhren-Geschäft": "t",         # Vertrag und Embargo belegt; Volumen nicht genannt
 "USA rüsteten": "u",                   # SIPRI: USA 5,2–6,8 %, Bundesrepublik rund 3 %
 "Palme „musste": "o",                  # Mord belegt; Täter nicht beweisbar, keine Feststellung zu Auftraggebern
 "Free21": "g",                         # Chefredakteur 2019–2025
 "Ex-CIA-Chef Colby": "t",              # Unfall belegt; Entfernung nicht genannt, Motiv ohne Quelle
 "Gastgeber: „gestern“": "t",           # Kundgebung 14.03.2026 belegt; Schirmherrschaft nicht genannt
 "Das FBI habe": "g",                   # Church Committee: anonymer FBI-Brief 1964
 "Gastgeber: Das Justizministerium": "t",  # Dokumente zurückgehalten/offline belegt; keine Vernichtung, Zahl nicht geprüft
 "Epstein sei kein": "t",               # Maxwell verurteilt; weitere Verurteilungen nicht geprüft
 "Epsteins Tod": "o",                   # Generalinspekteur: Versäumnisse, keine Belege gegen Suizid; Frage selbst nicht prüfbar
 "Der Iran-Krieg habe": "t",            # Treffer auf Mädchenschule am ersten Tag belegt; Verantwortung nicht amtlich festgestellt
 "Gastgeber: Ali Khamenei": "t",        # Tod beim Angriff belegt; Einordnung ist seine Sicht
 "Im iranischen Parlament": "u",        # IPU 2025: Iran 4,9 %, USA 28,9 %
 "Die USA lägen": "u",                  # USA laut WPPL auf Platz eins; Nordkorea ohne Zahlen
 "KI-Steckbrief falsch": "g",           # Geburtsdatum und Studium in Mainz wie bei Wikipedia
}
TOP = ["Schmidt wurde über", "Erdgas-Röhren-Geschäft", "Ausstieg 2015", "Eine Pipeline sei", "USA rüsteten",
       "Epstein sei kein", "Der Iran-Krieg habe"]
THEMA = {"KI-Steckbrief falsch": "Medien & Journalismus",
         "Free21": "Medien & Journalismus",
         "Gastgeber: Das Justizministerium": "Netzwerke: Wall Street, Skull & Bones, Epstein",
         "Epstein sei kein": "Netzwerke: Wall Street, Skull & Bones, Epstein",
         "Epsteins Tod": "Netzwerke: Wall Street, Skull & Bones, Epstein"}
KURZ = ["**Schmidt 1982:** Ein UPI-Korrespondent habe Pohlmann erzählt, die USA hätten Kanzler Schmidt über Geld an die gespaltene FDP gestürzt – wegen des Erdgas-Röhren-Geschäfts mit Moskau [seine Sicht]. Belegt sind Votum (256 zu 235) und Embargo-Streit; für US-Geld fand sich keine Quelle.",
        "**Sender und Kalter Krieg:** Interviews mit Beteiligten seien ihm verwehrt, Filme ohne ihn gekürzt worden; nach einem Preis in St. Petersburg stieg er 2015 aus. Dazu erzählt er vom Kalten Krieg, etwa einem Pipeline-Anschlag mit manipulierten Chips – eine amtliche Bestätigung dafür fand sich nicht.",
        "**Souveränität und Netzwerke:** Deutschland und Europa seien außenpolitisch nicht souverän [seine Sicht]. Wall Street und Hitler, Skull & Bones und das „Epstein-Imperium“ stellt der Gastgeber zur Diskussion, Pohlmann gewichtet.",
        "**Iran 2026:** Beide verurteilen den Angriff auf eine Mädchenschule; Pohlmann sieht Indizien Richtung US-Luftwaffe [seine Sicht], ein amtliches Ergebnis zur Verantwortung fand sich nicht. Er plädiert für Wandel durch Annäherung nach dem Vorbild Palmes."]
DAZU = [("Helmut Schmidt aus dem Amt", "Misstrauensvotum vom 1."), ("Das Erdgas-Röhren-Geschäft", "Militärausgaben USA"),
        ("Iran, 1989", "Gefangene je 100.000"), ("Schah, SAVAK und 1953", "Militärausgaben Irans")]
marken('realtalk', 'pohlmannschmidt', M, TOP, THEMA, KURZ, DAZU, Q=Q)

# ---------- Ricardo Leppe: der geheime Lehrplan (22 Punkte) ----------
M = {
 "Gastgeber: Mehr Scheidungen": "g",     # 0,9 (1960) gegenüber 1,7 (2021) je 1.000
 "Gastgeber: Schwarze US-Familien": "o", # nicht geprüft
 "In Österreich sei Homeschooling": "t", # Unterrichtspflicht belegt; Prüfungsweise nicht im Einzelnen genannt
 "Mit Lerntechniken": "t",              # Studienlage: bildhafte Techniken gering nützlich; 50–90 % nicht belegt
 "Linke Hirnhälfte": "t",               # Teilweise Lateralisierung belegt; diese Aufteilung nicht
 "Gegen Fingerrechnen": "t",            # gemischte Studienlage; ein Verbot wird nicht gestützt
 "Indien und Südkorea": "t",            # Südkorea 527 Punkte; Indien 2009 nahe am Tabellenende
 "Zahlwörter bis 10.000": "o",          # keine unabhängige Untersuchung gefunden
 "Werner Schlager": "t",                # Weltmeister 2003 belegt; Waldner 1997 ebenfalls Europäer
 "Ross Edgley": "t",                    # 157 Tage – gut fünf Monate
 "„Neun von zehn Kinder“": "o",         # keine repräsentative Zahl geprüft
 "Studie: 25-Jährige": "o",             # Studie nicht gefunden
 "Das deutsche Schulgesetz": "t",       # Reichsschulpflichtgesetz 1938 belegt; heute eigene Landesgesetze
 "Schule diene seit jeher": "o",        # Geschichte der Schulpflicht genannt; Deutung weder gestützt noch widerlegt
 "Das Schulsystem sei": "u",            # Grundgesetz: Aufsicht des Staates
 "Ein „Sesselfurzer": "t",              # Bildung ist Ländersache; Aussage über Minister nicht prüfbar
 "Rockefeller-Familie": "t",            # General Education Board belegt; Einfluss auf deutsche Lehrpläne nicht
 "„Wir haben Steuergeld": "t",          # Ausgaben steigen; „bringe wenig“ ist Deutung
 "Leppe: Wer Kleinkindern": "t",        # WHO/UNICEF: keine Maskenpflicht bis fünf Jahre; Wertung seine Sicht
 "Ob man in Deutschland": "o",          # Frage; Schulpflicht genannt
 "Corona-Homeschooling sei": "t",       # IQB 2021: mehr Viertklässler unter Mindeststandard; Ursache nicht zugeordnet
 "Das Gespräch ist Gunnar Kaiser": "o", # nur Hinweis zur Person
}
TOP = ["Schule diene seit jeher", "Studie: 25-Jährige", "Mit Lerntechniken", "Linke Hirnhälfte", "In Österreich sei Homeschooling",
       "Leppe: Wer Kleinkindern", "Ob man in Deutschland", "Corona-Homeschooling sei"]
THEMA = {"Das Gespräch ist Gunnar Kaiser": "Freie Bildung & Alternativen",
         "In Österreich sei Homeschooling": "Freie Bildung & Alternativen"}
KURZ = ["**Kernthese:** Schule sei historisch auf Gehorsam angelegt („Arbeiter und Soldaten“), es gebe einen „unsichtbaren Lehrplan“, und der meiste Stoff werde vergessen [seine Sicht]. PISA und IQB zeigen sinkende Leistungen in Deutschland; die genannte Studie zum Restwissen ließ sich nicht finden.",
        "**Lernen anders:** Bildhaft, lustig, emotional, verknüpft, dazu Fingertricks fürs Einmaleins – so lasse sich Stoff 50–90 % schneller lernen [seine Sicht]. Eine Übersichtsarbeit stuft bildhafte Merktechniken als gering nützlich ein; die Zeitersparnis ist dort nicht belegt.",
        "**Vorwürfe:** MDR-Bericht, Ausladung in der Schweiz neben Daniele Ganser, Antisemitismus- und Rassismus-Vorwürfe – Leppe bestreitet sie und nennt seine Masken-Aussage als einzigen belegten Punkt.",
        "**Ziele:** Dezentrale Bildung, freie Bildungsentscheidung und kostenlose Basisbildung [seine Sicht]. Heimunterricht ist in Österreich erlaubt, in Deutschland durch die Schulpflicht ausgeschlossen (BVerfG, EGMR)."]
DAZU = [("Rollenbild der Mutter", "Ehescheidungen"), ("Instagram-Umfrage", "PISA Lesen"), ("Abschluss bei Bedarf", "Frühe Schul-"),
        ("Fingerrechnen erlaubt?", "PISA Mathematik"), ("Was die Angriffe mit ihm machten", "Ausgaben je Schüler/in"),
        ("Corona-Homeschooling: Katastrophe", "Häuslicher Unterricht")]
marken('realtalk', 'leppe', M, TOP, THEMA, KURZ, DAZU, Q=Q)

# ---------- Heiko Schöning: Epstein, 9/11 und Pandemie (23 Punkte) ----------
M = {
 "Österreich habe": "g",                 # Impfpflicht am 07.07.2022 abgeschafft
 "WTC 7: 180 m": "t",                   # Phase von 2,25 s im freien Fall belegt; Zeit und Ursache laut NIST anders
 "Hulsey-Studie": "t",                  # Studie: Feuer nicht die Ursache; NIST hält an seiner Erklärung fest
 "Shanksville": "u",                    # AP: alle 40 Menschen identifiziert, Wrack gelagert
 "Heritage Foundation": "t",            # Kommission und Tubb belegt; Meese nicht auf der Liste
 "Die Kriege nach 9/11": "g",           # Costs of War: mindestens 4,5–4,7 Mio.
 "Anthrax-Briefe 2001": "g",            # fünf Tote, FBI: Ivins alleiniger Täter
 "Ivins sei nicht": "u",                # FBI: alleiniger Täter, Suizid vor Anklage
 "Er habe den Fall": "o",               # National Academies prüften die FBI-Methoden, nicht seine Arbeit
 "Edwin Meese habe": "o",               # keine Feststellung gefunden
 "Zwei Senatoren": "t",                 # Briefe an Leahy und Daschle belegt; Zusammenhang mit Abstimmung nicht
 "Tubb habe am 11.09.": "t",            # Cipro an Bord belegt, laut Tubb „eine Woche“; Vorwissen nicht festgestellt
 "Tubb sei Wissenschaftsvorstand": "o", # Tätigkeit und Kauf nicht gefunden
 "Medicagos Impfstoff": "t",            # Zulassung 2022 und Schließung 2023 belegt; Verkauf nicht
 "Jerome Hauer sei": "t",               # Quellen uneinheitlich zur OEM-Leitung; Abtransport ohne Beleg
 "Hauer sei Direktor": "g",             # langjähriges Verwaltungsratsmitglied
 "Emergent sei die eigentliche": "t",   # Verträge mit J&J und AstraZeneca belegt; Pfizer/Moderna nicht genannt
 "Die Trump-Regierung": "t",            # über 3 Mio. Seiten belegt; Zurückhalten mit Gründen, „alles geschwärzt“ nicht
 "Röper, Lipp und Baud": "t",           # Baud vom Rat (nicht Kommission) gelistet, ohne Gerichtsurteil; Röper/Lipp nicht geprüft
 "Hauer sei Teilnehmer": "g",           # spielte bei „Dark Winter“ den FEMA-Direktor
 "IMEC solle": "o",                     # Memorandum nennt Gaza nicht; Absicht nicht prüfbar
 "Kushner habe": "t",                   # Davos-Plan mit Seehafen belegt; Bahn/Gas nicht erwähnt
 "Ohne Handel mit China": "t",          # China größter Handelspartner 2025; Folge ist Deutung
}
TOP = ["Ivins sei nicht", "Tubb habe am 11.09.", "Heritage Foundation", "Jerome Hauer sei", "WTC 7: 180 m", "Shanksville",
       "Die Trump-Regierung", "IMEC solle"]
THEMA = {"Heritage Foundation": "Akteure: Tubb, Hauer, Emergent",
         "Hauer sei Teilnehmer": "Akteure: Tubb, Hauer, Emergent"}
KURZ = ["**Vorhersage:** Schöning sagt, er habe im Dezember 2018 bei KenFM eine für 2020 geplante weltweite Pandemie angekündigt [seine Sicht]; der Gastgeber nennt das keine direkte Vorhersage, aber „sehr nah“.",
        "**Anthrax und 9/11:** Die Anthrax-Briefe von 2001 gehörten zu 9/11, Bruce Ivins sei nicht der Täter gewesen [seine Sicht]; das FBI sieht Ivins als alleinigen Täter. Zu WTC 7 und Shanksville stellen Gast und Gastgeber die offizielle Darstellung infrage; NIST fand keine Hinweise auf Sprengungen.",
        "**Personen:** Richard Tubb und Jerome Hauer seien die Verbindung zu Corona [seine Sicht]. Belegt sind Tubbs Sitz in der Heritage-Kommission 2020 und Hauers Rolle bei „Dark Winter“ und Emergent BioSolutions; eine behördliche Feststellung zu Vorwissen ist nicht bekannt.",
        "**Epstein und Geopolitik:** Die freigegebenen Millionen Seiten Epstein-Akten seien Ablenkung; in Gaza gehe es um einen Hafen für den Korridor IMEC gegen Chinas Seidenstraße [seine Sicht] – das IMEC-Memorandum nennt Gaza nicht. Deutschland sei der Schlüssel zu Europa."]
DAZU = [("Hulsey-Studie, Afghanistan", "Tote der Kriege"), ("Dark Winter, „Limited Hangout“", "Deutschlands größte"),
        ("Pipeline, Syrien und zwei Fraktionen", "Tote in bewaffneten")]
marken('realtalk', 'schoening', M, TOP, THEMA, KURZ, DAZU, Q=Q)

# ---------- Corona 2.0: Heiko Schöning und Dr. Nina (30 Punkte; Gesundheitsthema, zurückhaltend markiert) ----------
M = {
 "Schöning empfiehlt Whitney": "t",      # Eitan bei Eichmann-Festnahme und AfD-Lob 2018 belegt; deutsche Ausgabe nicht belegt
 "Nachrichtenblock des Gastgebers": "t", # Knesset, Reuters, Libanon belegt; „100.000 Giftgas-Tote“ nicht belegt, Diesel 2,327 €
 "Schöning: In England": "t",            # zwei Todesfälle, 12.837 Dosen und 9.611 Impfungen bis 22.03.; in den ersten Tagen 700 Dosen
 "Schöning: Dieselbe Panik": "t",        # Fälle in Frankreich und Neuseeland belegt; Tagesspiegel/NYT nicht gefunden
 "Schöning: Antibiotika vorbeugend": "t",# RKI/STIKO: Chemoprophylaxe für alle engen Kontakte; UKHSA warnt vor breiter Prophylaxe ohne geschlossenes Netzwerk
 "Schöning: In Deutschland gebe": "g",   # 342 (2024) und 318 (2025) Fälle, 3,8 je Million; CDC: etwa 1 von 10 Träger
 "Gastgeber: Ein Arzt": "u",             # STIKO/ECDC: MenB-Impfung zielt auf den in Europa häufigsten Erreger
 "Schöning: Epstein und": "t",           # Spenden, 1-Mrd.-Erweiterung, Befragung im Anwesen belegt; Vorplanung ohne Beleg
 "Schöning: Die WHO habe": "t",          # Notlage 2022 erklärt und 2023 beendet; Grund ist seine Deutung
 "Dr. Nina: rund 2 kg": "t",             # 150-mal mehr Gene und Hadza-Vielfalt belegt; 0,2 kg und ähnliche Zellzahl statt 2 kg/99,999 %
 "Dr. Nina: Ein gestörtes": "t",         # Zusammenhang bei Depression gefunden, Ursache offen; Mäuse verlieren Scheu, beim Menschen nur Hinweise
 "Dr. Nina und Schöning: Natürliche": "t",  # Studie zur Übertragung belegt; Kaiserschnitt 33,4 %, nicht fast alle
 "Dr. Nina: Der Friedensforscher": "t",  # Altmann-Buch belegt; Papier von MOD/Bundeswehr nennt Mikrobiom zur Leistungssteigerung, nicht als Waffe
 "Schöning: mRNA-Präparate": "t",        # Antibiotika in England/Frankreich belegt; mRNA gegen Bakterien nur in Forschung, nicht zugelassen
 "Schöning nennt mRNA-Impfstoffe": "u",  # PEI: kein Eingriff ins Erbgut; EU-Recht: kein Gentherapeutikum; Partikel 0,05–0,1 µm
 "Schöning: Die Massenabgabe": "t",      # WHO: Übergebrauch treibt Resistenzen; Abfolge Lockdown/mRNA ist seine Sicht
 "Dr. Nina: Chlordioxid": "u",           # BfR und BfArM raten von jeder Einnahme ab, auch von einer kurzzeitigen
 "Dr. Nina: Ein Erreger": "o",           # Übertragungsweg und Ausbruchszahlen genannt; Aussage weder gestützt noch widerlegt
 "Schöning: Der Iran sei": "t",          # Impfung Chameneis 2021 belegt; früher Ausbruch nicht belegt
 "Dr. Nina: Der Arte-Film": "t",         # Film belegt (2018); Klonfirma Sooam ist südkoreanisch, Zitat nicht geprüft
 "Schöning: Die „3 Millionen“": "t",     # über 3 Mio. Seiten belegt; „Ablenkung“ ist seine Sicht
 "Schöning: Er habe im Bundestag": "t",  # Fall Witzschel belegt; Veranstaltung und Polizeimaßnahme nicht gefunden
 "Schöning: Am 5.12.2020": "o",          # Versammlungsverbot und Polizeieinsatz belegt; sein Gewahrsam nicht erwähnt
 "Dr. Nina: Ein Krankenhaus": "o",       # nicht belegt gefunden
 "Schöning: Laut einer Studie": "t",     # Uppsala-Studie: Spuren noch Jahre später; 60 Stämme nicht geprüft
 "Schöning: Therapeuten sollten": "t",   # Leitlinie und Nestlé-Übernahme belegt; Vergleich der Nebenwirkungen nicht geprüft
 "Beide Gäste: bunt": "t",               # kleine Studie: Fermentiertes steigerte Vielfalt, Ballaststoffe nicht; Langzeitfolgen offen
 "Dr. Nina: Kinder im Dreck": "t",       # Bauernhof-Studien: weniger Asthma; Beobachtung aus Lima nicht geprüft
 "Dr. Nina: In der Schweiz": "t",        # Microbiota Vault (Pilot) belegt; Deutung ihre Sicht
 "Gastgeber und Schöning: Schöning habe": "o",  # Datum und Ort der Erstveröffentlichung nicht belegt
}
TOP = ["Schöning: In England", "Schöning: Antibiotika vorbeugend", "Dr. Nina: rund 2 kg", "Schöning: Epstein und",
       "Schöning: Die Massenabgabe", "Schöning nennt mRNA-Impfstoffe", "Schöning: Er habe im Bundestag", "Beide Gäste: bunt"]
THEMA = {"Gastgeber und Schöning: Schöning habe": "Bundestag & Verfolgung",
         "Schöning: Epstein und": "Akteure: Wexner, Epstein",
         "Dr. Nina: Der Friedensforscher": "mRNA, Nano & Biowaffen"}
KURZ = ["**Ausbruch in England:** Nach einer Häufung von Meningokokken-Erkrankungen in Canterbury nennt Schöning die Antibiotika-Abgabe an viele Gesunde „Corona 2.0“ und eine „gefälschte Pandemie“ [seine Sicht]. Laut Gesundheitsminister gab es zwei Todesfälle; Antibiotika und Impfungen wurden abgegrenzten Gruppen angeboten.",
        "**Plan und Akteure:** Er sieht dahinter einen Plan in Phasen – Resistenzen, Lockdown, dann mRNA – und nennt Jeffrey Epstein, Leslie Wexner und das Wexner Medical Center [seine Sicht]. Ein zugelassener mRNA-Impfstoff gegen Bakterien wurde nicht gefunden.",
        "**Mikrobiom und mRNA:** Dr. Nina erklärt das Mikrobiom, hält vorbeugende Antibiotika für falsch, bei echter Infektion aber für lebensrettend, und äußert Bedenken zu mRNA und Nanopartikeln [ihre Sicht]. Nach RKI/STIKO erhalten enge Kontaktpersonen eine Chemoprophylaxe; laut PEI verändern mRNA-Impfstoffe das Erbgut nicht.",
        "**Persönliches und Schluss:** Schöning erzählt von seiner Meningokokken-Erkrankung mit 19, einem Auftritt im Bundestag und einem Gewahrsam in Bremen 2020; Veranstaltung und Gewahrsam ließen sich nicht belegen. Zum Schluss sprechen beide über Natur, vielfältiges Essen und Fermentiertes fürs Mikrobiom [ihre Sicht]."]
DAZU = [("Wie groß ist die Gefahr?", "Gemeldete invasive"), ("zur Meningokokken-Impfung", "Serogruppen invasiver"),
        ("mRNA gegen Bakterien?", "Ambulante"), ("Geburt und Muttermilch", "Kaiserschnittrate")]
marken('realtalk', 'corona2', M, TOP, THEMA, KURZ, DAZU, Q=Q)
