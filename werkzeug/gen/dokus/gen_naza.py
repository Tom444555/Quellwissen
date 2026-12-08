"""A-16 Dokumentarfilme – „NAZA“ (The Guardian, 2026; Regie Yuval Abraham und Rachel Szor), vier Reiter im neuen Aufbau.
Besonderheit (Wunsch vom 08.12.2026): der Verlauf Interview für Interview (naza_ab.py) und die Zahlen im Verhältnis (naza_fakten.py: VERH).
Aufruf aus dem Repo-Hauptordner:  python3 werkzeug/gen/dokus/gen_naza.py     (wiederholbar; danach rahmen_dokus.py)
Vorher einmal:  python3 werkzeug/zeichnung_einbauen.py werkzeug/gen/dokus/z_naza.js
Andere Quelle zum Testen:  QW_Q=<pfad>/test.html python3 …/gen_naza.py
Transkript (deutsche Untertitel, abgerufen 08.12.2026) und Recherche-Notizen liegen nicht im Repo."""
import json, os, re, sys
sys.path.insert(0, 'werkzeug'); sys.path.insert(0, 'werkzeug/gen/dokus')
from bausteine import *
from naza_q import *
import naza_fakten as FA
from naza_ab import AB as ROH

K = "naza"; G = "NAZA"; AUTOR = "dokus"
P = FA.P; TH = FA.TH; D = FA.D
_m = lambda f: int(f.split(":")[0]) * 60 + int(f.split(":")[1])
zaehl = lambda th: {k: sum(1 for p in P if p["th"] == th and p["st"] == k) for k in "gtuo"}
klapp = lambda t, u, *b: {"typ": "klapp", "titel": t, "unter": u, "bloecke": list(b)}
ABG = "{{a:dokus-nazaabgleich|Abgleich}}"
# Die Bilanz zeigt `th` so an, wie es dasteht (Zwischenüberschrift, Marke je Punkt) – deshalb dort kurze Namen statt der Kürzel.
KURZ = {"begriff": "NAZA und Freigaben", "vor": "Überwachung, 7. Oktober", "ki": "KI-Zielauswahl", "haus": "Zuhause treffen", "faelle": "Angriffe, Opferzahlen",
        "zerst": "Zerstörung, Vertreibung", "zone": "Zone, Essensausgabe", "selbst": "Völkermord-Frage", "polit": "Politik, Den Haag", "r": "Rahmen des Films"}
PB = [dict(p, th=KURZ[p["th"]]) for p in P]

# ---------- Reiter 2: Interviews (zuerst, damit die Minuten je Thema feststehen) ----------
def A(titel, von, bis, th, liste, dazu=None):
    b = {"typ": "abschnitt", "titel": "%s [%s–%s]" % (titel, von, bis), "th": th, "liste": list(liste)}
    if dazu: b["dazu"] = [D[dazu]]
    return b
AB = [A(*x) for x in ROH]
T = [(v, b, re.sub(r"^\S+\s", "", t), th) for t, v, b, th, l, d in ROH]
MIN = {}
for a, b, t, th in T: MIN[th] = MIN.get(th, 0) + _m(b) - _m(a)
NGES = sum(1 for x in ROH if x[0].startswith("🎙"))
r2 = R(K + "ab", G + ": Interviews",
    txt("**Der Film Gespräch für Gespräch**, in der Reihenfolge des Films. Jeder Abschnitt nennt, wer spricht (soweit erkennbar), dann Frage und Antwort in indirekter Rede. Antippen öffnet den Abschnitt, die Zeitmarke springt ins Video. 📌 Kernaussage · 📚 Ergänzung von mir · 🔗 Verweis auf den Abgleich · ❓ unklar oder offen."),
    hin("Die Befragten sind unkenntlich gemacht, die Untertitel nennen keine Namen. Die %d nummerierten Gespräche sind deshalb Abschnitte des Films, nicht %d einzelne Personen – wo ein Abschnitt mehrere Stimmen enthält, steht das dabei. Alles ist nach den deutschen Untertiteln in eigenen Worten wiedergegeben; in Anführungszeichen stehen nur einzelne Begriffe aus dem Film." % (NGES, NGES)),
    {"typ": "gespraech", "dauer": "1:17", "themen": TH, "teile": [{"von": a, "bis": b, "t": t, "th": th} for a, b, t, th in T]},
    *AB)

# ---------- Reiter 1: Überblick ----------
NDIA = 8
kopf = {"typ": "folge", "k": K, "kompakt": True, "art": "Dokumentarfilm", "kanal": "The Guardian", "titel": "NAZA",
    "gast": "24 anonyme Befragte aus Geheimdienst und Armee Israels", "rolle": "Regie: Yuval Abraham und Rachel Szor",
    "datum": "online seit 07.12.2026", "dauer": "1 Std. 17 Min.", "url": URL,
    "thema": "Wie im Gaza-Krieg Ziele ausgewählt und angegriffen wurden – erzählt von Beteiligten. „NAZA“ ist ihr Wort für die vorab eingerechnete Zahl ziviler Toter.",
    "kacheln": [[str(len(TH) - 1), "Themen"], [str(len(P)), "Abgleich-Punkte"], [str(NDIA), "Diagramme"], [str(NGES), "Gespräche"]],
    "wege": [[K + "ab", "📖", "Interviews", "der Film Gespräch für Gespräch"], [K + "zeit", "🗓", "Zeitachse", "Ereignisse, Personen, Begriffe, Zahlen"],
             [K + "abgleich", "⚖️", "Abgleich", "Zahlen im Verhältnis, Daten und Gegenseite"]]}
warn = hin("⚠️ **Der Film schildert Gewalt gegen Zivilisten sehr direkt.** Diese Auswertung gibt die Aussagen nüchtern und ohne Bilder wieder. Sie sind Schilderungen der Befragten – was davon belegt, bestritten oder offen ist, steht im " + ABG + ".")
kurz = abs_("⚡ In 30 Sekunden", [
    "**Worum es geht:** 24 anonyme Angehörige von Israels Militärgeheimdienst und Armee schildern, wie im Gaza-Krieg Ziele ausgewählt und angegriffen wurden. „NAZA“ ist ihr Wort für die vorab eingerechnete Zahl ziviler Toter.",
    "**Was die Befragten sagen:** Ein KI-System habe Zehntausende Telefonnummern markiert; Zielpersonen seien bewusst nachts zu Hause getroffen worden; 20 zivile Tote je rangniedrigem Mitglied seien zur Regel geworden, im Einzelfall Hunderte. Dazu: eingeebnete Viertel, Sperrzonen, Schüsse an Essensausgaben.",
    "**Die andere Seite:** Die israelische Armee nennt das Bild des Films falsch und irreführend, bestreitet Freigaben mit Hunderten erwarteten zivilen Toten und verweist auf Vorsichtsmaßnahmen und das Völkerrecht. Im Film steht das nur auf der Schlusstafel.",
    "**Abgleich:** Zahlen zu Toten, Zerstörung und Vertreibung decken sich mit Angaben der Vereinten Nationen und des Gesundheitsministeriums; viele Einzelschilderungen kann von außen niemand prüfen ❓. Ob Völkermord vorliegt, ist rechtlich nicht entschieden."])

def laeufe(k):
    L = []
    for a, b, t, th in T:
        if th != k: continue
        if L and L[-1][1] == a: L[-1][1] = b
        else: L.append([a, b])
    return L
def F(k, i, n, satz, kern):
    L = laeufe(k)
    f = {"k": k, "n": n, "i": i, "von": L[0][0], "bis": L[-1][1], "min": MIN.get(k, 0), "satz": satz, "kern": kern, "st": zaehl(k)}
    if len(L) > 1: f["zeiten"] = L
    return f
themen = {"typ": "themenfelder", "k": K, "titel": "🧭 Worum es geht – neun Themen und der Rahmen",
    "text": "Die Balken zeigen, wie viele Minuten der Film einem Thema gibt. Karte antippen: Kernaussagen, Sprung ins Video, Stand des Abgleichs.",
    "felder": [
     F("begriff", "🧮", "„NAZA“: Begriff, Werte, Freigaben", "„NAZA“ nennen die Befragten die vorab eingerechnete Zahl ziviler Toter eines Angriffs.",
       ["Gesagt wird „15 NAZA“, nicht „15 Menschen“ [0:04]", "20 NAZA wurden zum Richtwert für jeden auf der Liste [0:31]", "Einmal seien 500 freigegeben worden – die Armee bestreitet das [0:29]", "Ein Baby zählt als 1 NAZA; nachgezählt wurde nie [0:29]"]),
     F("vor", "📡", "Überwachung und 7. Oktober", "Lückenlose Überwachung als Ausgangslage, dann der Schock des 7. Oktober und die Stimmung danach.",
       ["Jedes Telefonat, jede Nachricht, jeder Standort werde erfasst [0:05]", "Rund 1.200 Tote am 7. Oktober; Wut und der Wunsch, die Hamas zu vernichten [0:08]", "„Keine Unschuldigen“ – die Ansicht habe sich in der Armee verbreitet [0:09]", "Gaza als „Fabrik für Ziele“ [0:10]"]),
     F("ki", "🤖", "KI-Zielauswahl „Lavender“", "Ein Rechnersystem habe aus Handy-Mustern Zehntausende mögliche Ziele vorgeschlagen.",
       ["Suche in der ganzen Bevölkerung; Punkte je Merkmal [0:12]", "60.000 bis 70.000 markierte Telefonnummern [0:14]", "15 % Irrtum seien in Kauf genommen worden [0:15]", "Der Entwickler sieht sich als „kleines Rädchen“ [0:16]"]),
     F("haus", "🏠", "Zuhause treffen", "Zielpersonen seien bewusst nachts in ihren Wohnungen angegriffen worden – mit ihren Familien.",
       ["Entscheidung für nächtliche Angriffe wegen der höheren Erfolgsaussicht [0:17]", "„Nachtlokalisierung“: Wohnorte aus den Signalen der Telefone [0:18]", "„Where's Daddy“ meldet die Heimkehr; Familien wurden abgehört [0:20]", "Schutzschild-Vorwurf: laut einem Befragten bei Privathäusern abwegig [0:21]"]),
     F("faelle", "🕯️", "Einzelne Angriffe, Opferzahlen", "Vier geschilderte Angriffe, bei denen vor allem Angehörige starben; dazu die Tafel mit über 73.000 Toten.",
       ["Alle Kompaniechefs in einer Nacht – getötet wurden nur die Familien [0:23]", "Zwei Mädchen, drei und sechs Jahre alt [0:25]", "Ein Mann, der längst kein aktives Mitglied mehr war [0:27]", "Ein Haus mit etwa fünf Familien; der Offizier rät, dem System zu vertrauen [1:09]"]),
     F("zerst", "🏚️", "Zerstörung und Vertreibung", "Ganze Viertel seien eingeebnet und niedergebrannt worden, damit niemand zurückkehrt.",
       ["Zerstören, bevor die internationale Legitimität schwindet [0:39]", "Häuser niedergebrannt; Bevölkerung nach Süden gedrängt [0:40]", "Karte der Quadrate: bombardiert, wo noch 25 % der Bewohner waren [0:43]", "Rechnung im Film: 320 Bewohner, 80 Tote in einem Viertel [0:46]"]),
     F("zone", "🚧", "Zone, Drohnen, Essensausgabe", "Wer eine gedachte Linie überschritt oder zur Essensausgabe lief, sei erschossen worden.",
       ["Linie ohne Markierung; 140 Getötete, keiner bewaffnet [0:48]", "Die Toten blieben liegen; Massengräber [0:49]", "Kein Essen im Norden als Druckmittel [0:52]", "Schüsse auf dem Weg zur Ausgabe: 16, 20, an manchen Tagen sechs Tote [0:54]"]),
     F("selbst", "🪞", "Selbstbild und Völkermord-Frage", "Zwischen Stolz auf die Einheit, Pflichterfüllung und der Frage, was man getan hat.",
       ["„Keine Araberhasser“ – man erfülle den Auftrag [0:33]", "Mittagspause in Tel Aviv zwischen den Angriffen [0:35]", "„Was bin dann ich?“ [0:57]", "Einer verteidigt die Regeln, ein anderer nennt es Völkermord [0:58], [1:00]", "„Es macht Spaß“ – mehrere Tausend Tote bei den eigenen Einsätzen [1:01]"]),
     F("polit", "🏛️", "Politische Abteilung, Den Haag", "Eine Abteilung habe für den Premierminister Kläger in Den Haag ausgespäht.",
       ["Haftbefehle gegen Netanjahu [1:04]", "Kläger seien mit ihrem Privatleben belastet, Fälle zurückgezogen worden [1:06]", "Intern: „Friedensvereitelung“ [1:07]", "Archiv von 1986: Netanjahus Definition von Terrorismus [1:08]"]),
     F("r", "🎬", "Vorspann, Rückblenden, Schluss", "Schutz der Befragten, Geschichte von Tel Aviv und Gaza, am Ende die Antwort der Armee.",
       ["Gesichter und Stimmen sind verändert [0:00]", "Gaza und Tel Aviv: 60 km an derselben Küste [0:38]", "Schlussbilder aus Gaza, Herbst 2023 [1:11]", "Armee: Der Film zeichne ein falsches und irreführendes Bild [1:15]"])]}
verh_kurz = abs_("🧮 Die Zahlen im Verhältnis – das Wichtigste", FA.VERH_KURZ)
diagramme = {"typ": "diagramme", "titel": "📊 Die Zahlen auf einen Blick", "text": "Dunkelgrau: im Film genannt. Farbig: Daten und Recherchen mit Quelle.",
    "tafeln": [{"n": "NAZA-Werte", "b": D["nazawerte"]}, {"n": "Markierte und Kämpfer", "b": D["markierte"]}, {"n": "Wer sind die Toten?", "b": D["tote"]}, {"n": "Gleicher Maßstab", "b": D["massstab"]}]}
BT_TEXT = "Hier steht nur, ob Gesagtes und Daten übereinstimmen – kein Urteil darüber, wer Recht hat. „Unterschied“ heißt: Die Armee oder eine Fachstelle sagt ausdrücklich etwas anderes. Punkt antippen: Stand und Quelle."
bilanz = {"typ": "bilanz", "k": K, "titel": "⚖️ Abgleich auf einen Blick", "text": BT_TEXT, "punkte": PB, "zeige": 8, "mehr": "Alle %d Punkte mit Quellen" % len(P)}
faden = abs_("So ist der Film gebaut", [
    "**Vom Wort zum Verfahren:** Am Anfang steht ein Wort – NAZA. Dann zeigt der Film Schritt für Schritt, wie daraus laut den Befragten ein Ablauf wurde: überwachen, markieren, orten, freigeben, angreifen.",
    "**Vom Bildschirm ins Haus:** Auf die Technik (Lavender, Nachtlokalisierung, „Where's Daddy“) folgen einzelne Angriffe, bei denen Familien starben.",
    "**Von der Zahl zur Regel:** 4, 13, 20 – dann 200, 300, 500. Die Filmemacher rechnen mit: 20 je Mitglied mal Zehntausende.",
    "**Zwei Städte:** Tel Aviv – Hauptquartier, Mittagspause, Stadtgeschichte – steht Gaza gegenüber, 60 Kilometer entfernt.",
    "**Vom Bomben zum Einebnen:** zerstörte Viertel, Vertreibung nach Süden, Sperrzonen, Essensausgaben.",
    "**Die Frage nach der eigenen Rolle:** Stolz, Pflicht, Spaß, Zweifel – bis zur offenen Frage nach Völkermord.",
    "**Die Politik dahinter:** Haftbefehle, die „politische“ Abteilung, Netanjahus alte Definition von Terrorismus.",
    "**Die Gegenstimme am Ende:** Die Armee weist das Bild zurück – der Film zeigt das als Schlusstafel.",
    "📚 [Ergänzung] Der Film erzählt aus der Sicht der Befragten und übernimmt ihre Deutung; ein Gespräch mit jemandem, der die Vorwürfe bestreitet, enthält er nicht. Was belegt, bestritten oder offen ist: " + ABG + "."])
baum = {"typ": "baum", "titel": "🌳 Themenbaum des Films", "wurzel": "NAZA", "unter": "Dokumentarfilm, 2026",
    "knoten": [
     {"t": "Begriff und Freigaben", "k": [{"t": "Zahl statt Menschen [0:04]"}, {"t": "20 als Richtwert [0:31]"}, {"t": "bis zu 500 [0:29]"}]},
     {"t": "Überwachung, 7. Oktober", "k": [{"t": "alles wird erfasst [0:05]"}, {"t": "der Angriff der Hamas [0:07]"}, {"t": "„keine Unschuldigen“ [0:09]"}]},
     {"t": "KI-Zielauswahl", "k": [{"t": "Lavender [0:12]"}, {"t": "60.000–70.000 Nummern [0:14]"}, {"t": "15 % Irrtum [0:15]"}]},
     {"t": "Zuhause treffen", "k": [{"t": "nachts, mit Familie [0:17]"}, {"t": "Nachtlokalisierung [0:18]"}, {"t": "Where's Daddy [0:20]"}]},
     {"t": "Einzelne Angriffe", "k": [{"t": "13 NAZA [0:23]"}, {"t": "zwei Töchter [0:25]"}, {"t": "fünf Familien [1:09]"}]},
     {"t": "Zerstörung, Vertreibung", "k": [{"t": "Viertel eingeebnet [0:39]"}, {"t": "Häuser verbrannt [0:41]"}, {"t": "Karte der Quadrate [0:43]"}]},
     {"t": "Zone und Essensausgabe", "k": [{"t": "gedachte Linie [0:47]"}, {"t": "kein Essen im Norden [0:52]"}, {"t": "Scharfschützen [0:53]"}]},
     {"t": "Selbstbild", "k": [{"t": "Auftrag erfüllen [0:34]"}, {"t": "„Was bin ich?“ [0:57]"}, {"t": "Völkermord-Frage [1:00]"}]},
     {"t": "Politik und Den Haag", "k": [{"t": "Haftbefehle [1:04]"}, {"t": "„Bibis Abteilung“ [1:05]"}, {"t": "Definition 1986 [1:08]"}]}]}
steck = tab(["🗂 Steckbrief", ""],
    ["Titel", "NAZA"], ["Art", "Dokumentarfilm, 80 Minuten laut Verleih; die Fassung auf YouTube läuft rund 77 Minuten"],
    ["Regie", "Yuval Abraham und Rachel Szor (beide Mitregisseure von „No Other Land“, Oscar 2025)"],
    ["Produktion", "The Guardian; Co-Produzent James Wilson, Executive Producer Jonathan Glazer"],
    ["Premiere", "Filmfestspiele Venedig, September 2026 – Spezialpreis der Jury"],
    ["Weitere Preise", "Publikumspreis für den besten europäischen Film in San Sebastián; Critics Choice Documentary Award für den besten politischen Dokumentarfilm"],
    ["Online", "seit 07.12.2026 kostenlos beim Guardian und auf YouTube, Untertitel in über 20 Sprachen"],
    ["Befragte", "24 israelische Nachrichtendienstoffiziere und Soldaten, anonym; Gespräche über knapp drei Jahre, nachts auf Dächern in Tel Aviv"],
    ["Grundlage", "Recherchen von +972 Magazine, Local Call und Guardian aus den Jahren 2023 bis 2025"],
    ["Antwort der Armee", "Stellungnahme vom 01.10.2026: Der Film zeichne ein falsches und irreführendes Bild"],
    ["Reaktionen in Israel", "Netanjahu ordnete an, die Befragten zu ermitteln und zu verfolgen; der Kulturminister forderte den Entzug der Staatsbürgerschaft der Regisseure; über 1.500 Filmschaffende stellten sich hinter sie. In Israel wurde der Film bis Dezember 2026 nicht gezeigt."],
    ["Ausgewertet nach", "den deutschen Untertiteln (von Hand erstellt), abgerufen am 08.12.2026"],
    ["Quelle der Angaben", NATIONAL + " · " + FILMSEITE])
r1 = R(K, G + ": Überblick", kopf, warn, kurz, themen, verh_kurz, diagramme, bilanz,
    klapp("🔦 Der rote Faden", "wie der Film aufgebaut ist", faden),
    klapp("🌳 Themenbaum und Skizzen", "die Themen als Baum, dazu zwei Zeichnungen", baum,
          {"typ": "illu", "id": "naza_ablauf", "titel": "Skizze: Von der Telefonnummer zum Angriff – der Ablauf, wie ihn die Befragten schildern (schematisch; die Armee bestreitet diese Darstellung)"},
          D["rechnung"]),
    klapp("🗂 Steckbrief", "Regie, Preise, Entstehung, Reaktionen", steck))

# ---------- Reiter 3: Zeitachse ----------
zeit = {"typ": "zeitachse", "titel": "🗓 Zeitachse – was der Film nennt und was dazugehört", "eintraege": FA.ZEIT}
r3 = R(K + "zeit", G + ": Zeitachse",
    txt("Ereignisse in zeitlicher Reihenfolge. Was im Film vorkommt, hat eine Zeitmarke; 📚 ergänzt sind Daten aus dem Abgleich, die zum Verständnis gehören."),
    zeit,
    klapp("👤 Personen", "Befragte, Macher und wer im Abgleich vorkommt", FA.PERSONEN),
    klapp("📚 Recherchen und Berichte", "worauf sich Film und Abgleich stützen, mit Link", FA.SCHRIFTEN),
    klapp("📖 Begriffe", "von NAZA bis UNOSAT", FA.BEGRIFFE),
    klapp("📊 Zahlen-Verzeichnis", "jede im Film genannte Zahl mit dem Stand des Abgleichs", FA.ZAHLEN))

# ---------- Reiter 4: Abgleich ----------
PS = dict(pruefstand=True)
diagr4 = {"typ": "diagramme", "titel": "📊 Diagramme", "text": "Dunkelgrau: im Film genannt. Farbig: Daten und Recherchen mit Quelle.",
    "tafeln": [{"n": "NAZA-Werte", "b": D["nazawerte"]}, {"n": "Markierte und Kämpfer", "b": D["markierte"]}, {"n": "Wer sind die Toten?", "b": D["tote"]}, {"n": "Gleicher Maßstab", "b": D["massstab"]},
               {"n": "Suche nach Essen", "b": D["essen"]}, {"n": "Zerstörte Bauten", "b": D["bauten"]}, {"n": "Gaza in Anteilen", "b": D["anteile"]}]}
verh_kopf = abs_("🧮 Zahlen im Verhältnis", [
    "Jede wichtige Zahl aus dem Film steht hier neben einer Bezugsgröße mit Quelle. Die dritte Spalte ist **eigene Rechnung** – sie zeigt Größenordnungen, sie beweist nichts über Absichten.",
    "Gleicher Maßstab für beide Seiten: Die Toten des 7. Oktober und die Toten in Gaza sind jeweils in absoluten Zahlen und als Anteil an der Bevölkerung angegeben."])
ganser = txt("**Sicht Ganser:** Daniele Ganser spricht beim Krieg in Gaza von Genozid – siehe {{a:ganser-gigantenabgleich|Kampf der Giganten: Abgleich}} und {{w:kriege|Kriege (W-03), Reiter „Sicht Ganser“}}. Derselbe UN-Bericht vom 16.09.2025 steht dort und hier im Punkt zur Völkermord-Frage.")
ps_text = dict(txt("**Gleicher Maßstab für beide Seiten.** Oben steht, was Daten und andere Stellen zu den Aussagen im Film sagen. Hier steht, was über die Beteiligten selbst belegt ist: die israelische Armee und Regierung, die Hamas, das Gesundheitsministerium in Gaza, die Gerichte – und den Film. Nur Punkte mit Quelle; die Bewertung bleibt bei dir."), **PS)
ps_fragen = abs_("Fragen", FA.PS_FRAGEN)
ps_stand = dict(abs_("⚖️ Stand der Belege", FA.PS_STAND), **PS)
offen = abs_("❓ Offen geblieben", FA.OFFEN)
grundlage = hin("**Worauf dieser Abgleich beruht:** Ganz gelesen wurde der Bericht von The National (06.12.2026). Alle anderen Angaben stammen aus Auszügen der verlinkten Seiten, abgerufen am 08.12.2026 – die Links führen zur Quelle, damit du nachlesen kannst. Die New York Times und Haaretz sind über Berichte anderer Medien wiedergegeben, die Stellungnahme der Armee vom 01.10.2026 nach der Schlusstafel des Films.")
def _links(*objs):
    s = json.dumps(objs, ensure_ascii=False); aus = []; ges = set()
    for t, u in re.findall(r'\[([^\]\[]+)\]\((https?://[^)\s"]+)\)', s):
        if u not in ges: ges.add(u); aus.append([t, u])
    return aus
quellen4 = {"typ": "quellen", "eintraege": [VIDEO_Q] + _links(P, FA.VERH, diagr4, FA.KURS, FA.PS_STAAT, FA.PS_FILM, FA.PS_DATEN, FA.SCHRIFTEN, steck)}
r4 = R(K + "abgleich", G + ": Abgleich",
    txt("Was im Film gesagt wird – neben dem, was Daten, andere Redaktionen und die israelische Armee dazu sagen. Stand je Punkt: deckt sich · teils · Unterschied · offen ❓. **Kein Urteil, wer Recht hat.**"),
    grundlage, verh_kopf, FA.VERH, diagr4, FA.KURS,
    {"typ": "bilanz", "k": K, "titel": "⚖️ Alle Punkte", "text": BT_TEXT, "punkte": PB, "filter": True, "zu": True, "gruppen": True},
    ganser, ps_text,
    dict(klapp("🏛️ Staat und Institutionen im Prüfstand", "Armee, Regierung, Hamas, Ministerium, Gerichte", dict(FA.PS_STAAT, **PS)), **PS),
    dict(klapp("🎬 Der Film im Prüfstand", "Anonymität, eigene Recherchen, Gegenseite", dict(FA.PS_FILM, **PS)), **PS),
    dict(klapp("📉 Daten, die fehlen", "was nicht erhoben oder nicht veröffentlicht wurde", dict(FA.PS_DATEN, **PS)), **PS),
    dict(klapp("❓ Offene Fragen an die Beteiligten", "aus den Zeilen oben abgeleitet", dict(ps_fragen, **PS)), **PS),
    ps_stand,
    klapp("❓ Offen geblieben", "was sich nicht klären ließ", offen),
    klapp("🔗 Quellen", "alle Links dieses Abgleichs", quellen4))

# ---------- Einbau vor „web“ (wiederholbar) ----------
Q = os.environ.get('QW_Q', 'quelle/gruenwissen.html'); h = open(Q).read()
m = re.search(r'(<script type="application/json" id="daten">)(.*?)(</script>)', h, re.S); d = json.loads(m.group(2))
U = next(x for x in d['autoren'] if x['id'] == AUTOR); neu = [r1, r2, r3, r4]; ids = [r['id'] for r in neu]
U['reiter'] = [r for r in U['reiter'] if r['id'] not in ids]
i = next((n for n, r in enumerate(U['reiter']) if r['id'] == 'web'), len(U['reiter'])); U['reiter'][i:i] = neu
# W-03 Kriege: Stand der Toten in Gaza nachziehen (nur die Zahl und die Quelle)
W = next((x for x in d.get('welt', []) if x['id'] == 'kriege'), None)
if W is not None:
    s = json.dumps(W, ensure_ascii=False); alt = "laut Gesundheitsbehörde in Gaza über 60.000 Tote (Stand 2025)"
    if alt in s:
        W2 = json.loads(s.replace(alt, "laut Gesundheitsbehörde in Gaza 74.808 Tote (Stand 02.12.2026)")); W.clear(); W.update(W2)
        qb = next((b for r in W['reiter'] if r['id'] == 'quellen' for b in r['bloecke'] if b.get('typ') == 'quellen'), None)
        t, u = re.match(r'\[(.+)\]\((.+)\)$', T_LT).groups()
        if qb is not None and not any(e[1] == u for e in qb['eintraege']): qb['eintraege'].append(["Zahl der Toten in Gaza – " + t, u])
h = h[:m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + h[m.end(2):]
open(Q, 'w').write(h)
print('eingebaut:', ids, '· Punkte', len(P), {k: sum(1 for p in P if p["st"] == k) for k in "gtuo"}, '· Abschnitte', len(AB), '· Gespräche', NGES, '· Minuten je Thema', MIN)
