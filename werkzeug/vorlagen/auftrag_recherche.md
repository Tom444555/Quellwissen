# Auftrag: offene ❓-Punkte nachrecherchieren (Kompendium „Quellwissen“)

In den Video-Auswertungen steht je Aussage ein Abgleich-Punkt: links die Aussage aus dem Video (`a`), rechts was Daten oder Fachstellen dazu sagen (`s`), dazu die Quelle (`q`) und eine Marke (`st`). Punkte mit `st="o"` sind offen, weil am 03.12. Quellen nicht erreichbar waren. Du recherchierst diese Punkte nach.

## Arbeitsweise
1. Kopiere die genannten Generatoren aus `/home/claude/quellwissen/werkzeug/gen/<autor>/gen_<K>.py` in deinen Ordner. **Bearbeite nur die Kopien.** Nichts unter `/home/claude/quellwissen` ändern, kein git, keine weiteren Helfer.
2. Die offenen Punkte deines Pakets stehen mit Text in `/home/claude/scratch/offen_neu.txt` (Abschnitte `##### <autor>/<k>`). Im Generator stehen sie in der Liste `P = [ dict(th=…, f=…, st="o", a=…, s=…, q=…) ]`.
3. Je Punkt höchstens zwei bis drei gezielte Suchen. Erst einschätzen, ob der Punkt überhaupt prüfbar ist: Persönliche Erlebnisse, Vermutungen und reine Deutungen bleiben offen – dafür keine Suche.
   - Werkzeuge: WebSearch; WebFetch zum Öffnen einer gefundenen Seite; für Studien die PubMed-Werkzeuge (mit ToolSearch laden: `select:mcp__PubMed__search_articles,mcp__PubMed__get_article_metadata`).
   - Verlangt ein Werkzeug eine Freigabe, ist es gesperrt oder schlägt ein Abruf fehl: nicht wiederholen, mit den anderen Werkzeugen weiterarbeiten.
   - Gute Quellen: Originaldokumente, Behörden, Statistikämter, Parlamente, begutachtete Fachzeitschriften (mit DOI), Ärzteblatt, große Nachschlagewerke, seriöse Presse. Nicht: Foren, Blogs als einzige Quelle, Wikipedia als einzige Quelle, Archivkopien oder Spiegel-Seiten für Angaben über lebende Personen.
   - **„geöffnet: ja“** nur, wenn du die Seite selbst geöffnet und die Stelle gelesen hast (WebFetch oder PubMed-Eintrag). Ein Suchtreffer mit Textauszug ist **„geöffnet: nein“**.
4. Punkt im Generator aktualisieren – **nur wenn mindestens eine geöffnete Quelle die Sache klärt** (ganz oder zum Teil):
   - `s` neu schreiben: zwei bis vier Sätze, was die Quelle sagt (mit Jahr oder Stand), sachlich, ohne Wertungswörter (nicht „falsch“, „Mythos“, „umstritten“). Deutungen des Sprechers bleiben `[seine Sicht]`. ❓ nur noch bei einem Teil, der offen bleibt.
   - `st`: `g` deckt sich · `t` teils · `u` Unterschied – Regeln und Beispiele in `/home/claude/scratch/AUFTRAG_MARKEN.md`, Abschnitt „Die Marke je Punkt“. Im Zweifel `t`. Ist nur eine nicht geöffnete Quelle da: `st="o"` lassen; du darfst den Hinweis in `s` ergänzen („Laut Suchtreffer … – Seite nicht geöffnet ❓“).
   - `q`: Quelle als Link, so wie es die anderen Punkte im selben Generator machen (`L("Titel, Jahr", KONSTANTE)`, mehrere mit ` · ` verbunden); die Adresse als Konstante oben im Generator ergänzen.
   - Liste `offen` („❓ Offen geblieben“) weiter unten im Generator: den Eintrag streichen oder kürzen, wenn der Punkt geklärt ist.
   - Gesundheit: keine Dosis, keine Empfehlung; nur was die Fachquelle sagt.
5. Sonst nichts ändern: keine anderen Punkte, keine Texte, keine Skizzen, keine Reihenfolge.
6. Test je Generator (vom Repo-Hauptordner aus, mit einer Kopie der Quelle):
   ```bash
   cp /home/claude/quellwissen/quelle/gruenwissen.html <dein Ordner>/kopie.html
   cd /home/claude/quellwissen && QW_Q=<dein Ordner>/kopie.html python3 <dein Ordner>/gen_<K>.py
   ```
   Muss ohne Fehler durchlaufen („eingebaut: …“).
7. Bericht `<dein Ordner>/bericht.md`, je offenem Punkt eine Zeile: Anfang der Aussage · `o → g/t/u` oder „bleibt offen: warum“ · Quellen mit **geöffnet ja/nein** und der belegenden Stelle in einem Satz.
8. Speichere nach jedem Generator. Deine letzte Nachricht: höchstens sechs Zeilen – Dateien, wie viele Punkte geklärt und wie viele offen blieben, ob die Tests liefen, welche Werkzeuge gesperrt waren.
