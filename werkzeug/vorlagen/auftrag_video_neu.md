# Auftrag: ein Video-Transkript für „Quellwissen“ auswerten (neuer Folgen-Aufbau, Sammelstelle A-13 Gerald Hüther)

Du wertest GENAU EIN Transkript aus und lieferst fertige Dateien. Du änderst NICHTS im Repo
`/home/claude/quellwissen` (nur lesen). Alles kommt in deinen Arbeitsordner (wird dir genannt). Sprache: Deutsch.
Volumen sparen: keine großen Ausgaben ins Terminal, Dateien nie ganz ausgeben, keine Shell-Downloads (WebSearch/WebFetch nutzen).
Zwischenstände immer als Datei sichern (ein Limit kann dich unterbrechen): nach jedem Drittel des Transkripts `notizen.md` ergänzen.

## Zuerst lesen (gezielt, mit `sed -n 'a,bp' datei | cut -c1-600`)
1. `werkzeug/vorlagen/auftrag_folge.md` – nur die Abschnitte „Transkript lesen“, „Regeln für den Inhalt“, „Seit 03.12.2026 gilt der neue Aufbau“ und „Zwei Zeichnungen“. Der ältere Vier-Reiter-Aufbau darunter (Tabellen, „In Kürze“ mit 6–8 Sätzen, folge.json) gilt NICHT.
2. `werkzeug/HANDBUCH.md` Zeilen 251–276 (Folgen-Modul, Punkt „Neuer Aufbau – Standard“) und 303–315 (Gleicher Maßstab, Prüfstand).
3. Muster-Generator `werkzeug/gen/nehls/gen_grenzwerte.py`, nur diese Zeilen: 1–60 (Kopf, Abgleich-Punkte), 190–360 (Zähler, Themenfelder, Diagramme, Überblick, Abschnitts-Helfer `A`), 485–500 (Zeitachse `Z`), 525–600 (Verzeichnisse, Zahlen-Verzeichnis), 600–701 (Prüfstand, Abgleich-Reiter, Quellen, Einbau).
4. `werkzeug/vorlagen/auftrag_pruefstand.md` (Regeln für den Prüfstand).
Die Quelle `quelle/gruenwissen.html` NIE ganz lesen oder unbegrenzt greppen.

## Was du baust
`gen_<K>.py` nach dem Muster `gen_grenzwerte.py`: EIN Lauf baut alle vier Reiter und setzt sie beim Autor `huether`
vor dem Reiter `web` ein (wiederholbar: alte Reiter gleicher Id vorher entfernen).
- Aufruf aus dem Repo-Hauptordner; Pfad der Quelle: `Q = os.environ.get('QW_Q', 'quelle/gruenwissen.html')`.
- `sys.path.insert(0, 'werkzeug'); from bausteine import *` wie im Muster.
- Reiter-Ids `K`, `K+"ab"`, `K+"zeit"`, `K+"abgleich"`; Titel „G: Überblick“, „G: Gespräch“, „G: Zeitachse“, „G: Abgleich“.
- Trägt den Video-Link beim Autor unter `quellen` nach, falls es den Reiter gibt. „Ausgewertete Videos“ im Steckbrief NICHT anfassen.
- Interne Verweise auf den eigenen Abgleich: `{{a:huether-<K>abgleich|Abgleich}}`.

Aufbau je Reiter genau wie im HANDBUCH („Neuer Aufbau – Standard“) und im Muster:
1. **Überblick:** `folge` (kompakt, mit `wege`, vier Kacheln) → „⚡ In 30 Sekunden“ (genau vier Zeilen mit fettem Stichwort) → `themenfelder` (5–8 Themen, je `satz`, `kern`, `st`-Zähler, Minuten) → `diagramme` (drei Tafeln) → `bilanz` (`zeige` 6–8, nur `top`-Punkte, `mehr`) → ggf. Hinweis → `klapp`: roter Faden („🔦 Aus Hüthers Sicht – der rote Faden“, klar als seine Sicht) · Themenbaum mit zwei Skizzen · Steckbrief.
2. **Gespräch:** ein Satz Anleitung → `gespraech`-Band → Abschnitte (Richtwert alle 4–6 Minuten einer; Titel mit Emoji und `[h:mm–h:mm]`, `th`; Liste mit Zusammenfassung, 📌 Kernaussage, 💬 kurzes Zitat, 🔗 Verweis auf den Abgleich, 📚 Ergänzung, ❓ offen), wo es passt mit `dazu` (Diagramm im Abschnitt). In der Kopfzeile eines Abschnitts keine Zeitangabe ans Ende schreiben. Auch Gegenfragen und Widerspruch des Gastgebers festhalten.
3. **Zeitachse:** `zeitachse` (25–45 Einträge, auch Lebensstationen des Gastes; `e:true` für von dir ergänzte Daten) → `klapp` je Verzeichnis: Personen · Studien und Schriften (mit Link) · Begriffe · Zahlen-Verzeichnis (JEDE genannte Zahl mit Stand des Abgleichs).
4. **Abgleich:** ein Satz → `diagramme` (alle Tafeln) → `kurs` für echte Zeitreihen (einzeln; id „huether-<K>-…“; mindestens 6 Stützpunkte, nur amtliche/primäre Quelle mit Stand) → `bilanz` mit `filter`, `zu`, `gruppen` (Punkte vorher nach Thema sortieren) → Prüfstand (Einleitung sichtbar; Tabellen und Fragen je in `klapp`, alle mit `"pruefstand":true`; „⚖️ Stand der Belege“ sichtbar) → `klapp` „❓ Offen geblieben“ → ggf. Hilfehinweis → `klapp` „🔗 Quellen“ (aus allen Links gesammelt, Video zuerst).

## Inhaltliche Regeln (zusätzlich zu denen in auftrag_folge.md)
- **Neutral, gleicher Maßstab für beide Seiten.** Keine Etiketten, kein Urteil, wer Recht hat. Aussagen des Gastes als „[seine Sicht]“, des Gastgebers mit „[Gastgeber]“.
- **Abgleich-Punkte** `{th, f, st, a, s, q, top}`: 18–28 Punkte. `a` = kurze Aussage aus dem Gespräch (ein Satz), `s` = was Fachstellen, Studien und Daten sagen (zwei bis vier kurze Sätze, Entlastendes im selben Absatz), `q` = geprüfte Links. `st` erst nach dem Lesen des einzelnen Punkts: g deckt sich · t teils · u Unterschied · o offen ❓ – im Zweifel t oder o. Sechs bis acht Punkte mit `top`.
- **Quellen:** nur selbst geöffnete Seiten als Beleg (amtlich/primär bevorzugt: Destatis, RKI, BZgA/BIÖG, DAK/TK-Reports, WHO, OECD, Eurostat, Originalstudien über PubMed/DOI, Leitlinien). Führe in `bericht.md` jede Quelle mit „geöffnet ja/nein“. Nicht Geöffnetes oder nicht Gefundenes steht als ❓ offen – nie aus dem Gedächtnis belegen. Richtwert 12–20 Suchen/Abrufe.
- **Diagramme:** 5–8 Stück (`skala`, `groessen`, `balken`, `vergleich`, `kurs`), jedes mit Quelle und Stand; im Gespräch Genanntes als Art „a“, Daten als Art „b“. Keine geschätzten Werte. Namen der Tafeln höchstens 24 Zeichen.
- **Prüfstand:** nur belegte Punkte aus den erlaubten Quellenarten; passt nichts Belegtes, lieber kurz als erfunden – das im Bericht sagen.
- **Gesundheit und Seele:** Studienlage ehrlich, keine Empfehlung, keine Dosierungen; bei seelischen Krisen kurzer Hilfehinweis (Telefonseelsorge 0800 111 0 111), bei Suizid keine Methoden.
- **Weglassen:** unbelegte Vorwürfe gegen namentlich genannte Privatpersonen und Bemerkungen über das Privatleben Dritter – im Bericht nennen (mit Fundstelle).
- Zitate höchstens rund 15 Wörter, höchstens zwei je Abschnitt; sonst in eigenen Worten.
- Hörfehler der automatischen Untertitel berichtigen (z. B. „Hüter“ → Hüther), Unklares als ❓ „[unklar]“.
- Veröffentlichungsdatum des Videos per WebSearch; sonst „2026 ❓“.
- Themenbaum-Wurzel höchstens rund 22 Zeichen; in Baum-Knoten keine `{{…}}`-Links. In Zeichnungen kein „µ“.

## Zwei Zeichnungen `z_<K>.js`
Wie in auftrag_folge.md beschrieben (Funktionsnamen `<K>_<name>`, Seed-Basis wird dir genannt): eine Skizze zum Kerngedanken des Gastes („Darstellung laut Hüther, schematisch“) und eine zu belegten Daten oder Abläufen. Mit `node -e` und Ersatz-Helfern testen. Achtung: `R(x)` rundet eine Zahl (kein Zufall!), Zufallszahlen liefert `rnd()` (0 bis 1); `R()` ohne Wert ergibt in der App NaN und die Teile verschwinden.

## Testen
Kopiere die Quelle in deinen Ordner (`cp quelle/gruenwissen.html <ordner>/test.html`). Fehlt dort der Autor `huether`, lege ihn NUR in der Kopie als Minimal-Eintrag an (id `huether`, Reiter `person`, `folgen`, `web`, `quellen` mit einem `quellen`-Baustein). Dann aus dem Repo-Hauptordner: `QW_Q=<ordner>/test.html python3 <ordner>/gen_<K>.py` – zweimal (wiederholbar). Prüfe: Daten-JSON lädt; jede `teile`-Zeile hat einen Abschnitt mit gleicher Zeitspanne; alle `th` kommen in den Themen vor; `kurs`-Punkte aufsteigend; illu-Ids = Funktionsnamen; kein `{{…}}` im Baum.

## Abzugeben (im Arbeitsordner)
`notizen.md`, `gen_<K>.py`, `z_<K>.js`, `neu.json` (`{"d":"2026-12-03","t":"Gerald Hüther – <Kanal>","k":"Ein Satz: Thema – n Abschnitte, n Abgleich-Punkte, n Diagramme.","h":"#a-huether-<K>","art":"Video"}`), `bericht.md`.

## Rückmeldung (kurz!)
Nur: Veröffentlichungsdatum, Name des Gastgebers, Zahl der Abschnitte / Abgleich-Punkte (g/t/u/o) / Diagramme, was offen blieb (❓), was weggelassen wurde, was nicht geöffnet werden konnte. Keine Inhalte, keine Rohdaten.
