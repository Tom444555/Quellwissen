# Auftrag: Marken an den Abgleich-Punkten nachtragen (Kompendium „Quellwissen“)

Du bekommst ein Paket von Video-Folgen. Zu jeder Folge gibt es einen Auszug unter `/home/claude/scratch/dumps/<autor>_<k>.txt`.
Ergebnis: ein lauffähiges Python-Skript je genannter Datei, das mit `werkzeug/vorlagen/marken_lib.py` die Marken setzt, plus ein kurzer Bericht.

## Was du liest
- den Auszug jeder Folge **vollständig** (jeden Punkt einzeln),
- einmal das Muster `/home/claude/quellwissen/werkzeug/gen/lausen/marken_lausen.py` und `/home/claude/quellwissen/werkzeug/vorlagen/marken_lib.py`.

Aufbau eines Auszugs: `THEMEN` (Namen der Themenkarten) · `IN KÜRZE` (bisherige Kurzfassung) · `KERNAUSSAGEN` · `ABSCHNITTE` (Titel im Reiter „Gespräch“, getrennt durch ‖) · `TAFELN` (Diagramme: „Name“ (Art) → Titel · Bezug) · `PUNKTE`.
Ein Punkt: `Nr [Thema] Fundstelle | Aussage aus dem Video`, darunter `→` was Daten, Fachstellen oder die gängige Darstellung dazu sagen.

## Die Marke je Punkt
Sie sagt nur, ob Aussage (links) und Daten (rechts) übereinstimmen. **Kein Urteil, wer Recht hat.**
- `g` deckt sich – der Sachkern der Aussage stimmt mit den genannten Daten überein (Zahl, Datum, Vorgang belegt), auch wenn der Sprecher wertend formuliert.
- `t` teils – ein Teil ist belegt, ein anderer weicht ab oder ist nicht geprüft; Größenordnung stimmt, Einzelheit nicht; Datenlage uneinheitlich; Vorgang belegt, Deutung nicht.
- `u` Unterschied – Daten oder Fachstellen sagen etwas anderes (andere Zahl, anderes Datum, anderes Ergebnis; „keine amtliche Untersuchung stellte das fest“).
- `o` offen – nicht geprüft, nicht prüfbar oder kein Beleg gefunden (rechts steht meist ❓ und es gibt keinen belegten Teil); auch: rechts steht nur ein Hinweis, der die Aussage weder stützt noch ihr widerspricht.
- **Im Zweifel `t` oder `o`, nie `g` oder `u`.**
- Geurteilt wird **nur nach dem Text des Punkts**. Kein eigenes Wissen, keine Recherche, keine Websuche.

Beispiele aus fertigen Folgen:
- „2020 kamen in Deutschland 2,5 Millionen Fälle weniger in die Krankenhäuser“ → Destatis bestätigt die Größenordnung: `g`
- „Spahn sagte, bei der Impfung sei es nie um Fremdschutz gegangen“ → Berichte geben ihn so wieder: `g` (bewertet wird, ob er es sagte)
- „Der AI Act sei 2020 beschlossen worden“ → Verordnung vom 13.06.2024: `u`
- „Die CIA habe Kennedy 1963 getötet“ → keine amtliche Untersuchung stellte das fest: `u`
- „Die Maßnahmen waren das größte Problem, nicht die Erkrankung“ → Analyse der Fachbehörde kommt zum gegenteiligen Schluss: `u`
- „Gekündigte Säle in zwei Städten“ → eine Stadt belegt, die andere nicht gefunden: `t`
- „Die Mobilität war vor dem Lockdown um 40 % gesunken; danach stieg sie wieder“ → Rückgang belegt, Anstieg nicht geprüft: `t`
- „X sei dement“ → keine Diagnose; ein Bericht nennt schlechtes Gedächtnis, der Arzt nennt ihn amtsfähig: `t`
- „N. N. sagte 2015 …“ → Auftritt belegt, Wortlaut nicht geprüft: `o`
- „Eine Modellierung durfte nicht veröffentlicht werden“ → ❓ keine Quelle gefunden: `o`
- „Besuchsverbote kosteten tausende Leben“ → keine amtliche Zahl, Daten wurden nicht erhoben: `o`

## Das Skript (je Folge ein Block, Muster: marken_lausen.py)
Kopf der Datei:
```python
"""<Sammelstelle>: Marken an den Abgleich-Punkten der Folgen … (04.12.2026).
Jeder Punkt einzeln gelesen; im Zweifel „teils“ oder „offen“. Kein Urteil, wer Recht hat.
Aufruf aus dem Repo-Hauptordner (wiederholbar):  python3 werkzeug/gen/<autor>/<datei>.py"""
import sys; sys.path.insert(0, 'werkzeug/vorlagen'); from marken_lib import marken
Q = sys.argv[1] if len(sys.argv) > 1 else 'quelle/gruenwissen.html'
```
Je Folge:
- `M = {...}` – **eindeutiger Anfang der Aussage** → Marke, dahinter als Kommentar der Grund in wenigen Wörtern. Jeder Punkt braucht genau einen Schlüssel (`aussage.startswith(schlüssel)`), jeder Schlüssel genau einen Punkt. Typografische Zeichen („ “ – …) genau übernehmen.
- `TOP = [...]` – sechs bis acht Schlüssel der **wichtigsten** Aussagen: nach den Kernaussagen der Folge, über die Themen verteilt, nicht nach der Marke ausgesucht.
- `THEMA = {...}` – Schlüssel → exakter Themen-Name aus `THEMEN`, **nur** wo ein Punkt inhaltlich klar im falschen Thema steht. Pflicht für Punkte mit dem Thema „Weitere Punkte“. Sonst `None`.
- `KURZ = [...]` – **genau vier** Zeilen für „In 30 Sekunden“, jede beginnt mit `**Stichwort:** `. Gekürzt aus `IN KÜRZE` und den Kernaussagen, **nichts Neues**. Deutungen kennzeichnen mit `[seine Sicht]` bzw. `[ihre Sicht]`. Wo es passt, in einem Halbsatz sagen, was die Daten dazu sagen – nur aus den Punkten der Folge. Neutral, keine Wertungswörter (nicht „umstritten“, „falsch“, „Verschwörung“ …), keine Empfehlung, bei Gesundheitsthemen keine Dosis.
- `DAZU = [...]` – Paare `(eindeutiger Teil eines Abschnitt-Titels, exakter Tafel-Name)`: das Diagramm kommt in den Abschnitt, auf den sich die Tafel laut „Bezug“ bezieht (Fundstelle der Tafel liegt in der Zeitspanne des Abschnitts). Höchstens eine Tafel je Abschnitt; die Tafel „Zahlen im Vergleich“ nie; lieber weglassen als unpassend.
- Abschluss: `marken('<autor>', '<k>', M, TOP, THEMA, KURZ, DAZU, Q=Q)`

## Testen (Pflicht)
```bash
mkdir -p <dein Ordner> && cp /home/claude/quellwissen/quelle/gruenwissen.html <dein Ordner>/kopie.html
cd /home/claude/quellwissen && python3 <dein Ordner>/<datei>.py <dein Ordner>/kopie.html
```
Je Folge muss eine Zeile `… Punkte {…} · top n · dazu m` erscheinen; zweimal laufen lassen (wiederholbar). Bricht die Bibliothek ab, nennt sie den Punkt („ohne Marke“, „mehrdeutig“, „Marken ohne Punkt“, „Thema unbekannt“, „Abschnitt“).

## Regeln
- **Nichts** unter `/home/claude/quellwissen` ändern, kein git, keine Websuche, kein WebFetch, keine Downloads, keine weiteren Helfer.
- Folge für Folge arbeiten und das Skript nach jeder Folge speichern, damit ein Zwischenstand bleibt.
- Du gibst keine Aussagen wieder und bewertest keine Person; du ordnest nur zu, ob linke und rechte Seite übereinstimmen. Kannst oder willst du einen Teil nicht bearbeiten, lass ihn aus und nenne ihn im Bericht.
- Bericht nach `<dein Ordner>/bericht.md`: je Folge die Zählung (g/t/u/o), die Zweifelsfälle (Anfang der Aussage, gewählte Marke, ein Satz warum), auffällige Fehler in den Texten.
- Deine letzte Nachricht: höchstens fünf Zeilen – Dateien, Zählung je Folge, ob der Test zweimal durchlief.
