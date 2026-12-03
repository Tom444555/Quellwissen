# Bericht – Mausfeld / KenFM Classics („Warum schweigen die Lämmer“), Kürzel kenfm, A-14

## Rückmeldung
- **Veröffentlichungsdatum:** nicht gefunden → „2018 ❓“. Laut Gesprächsinhalt wurde es kurz nach Chemnitz (Ende Aug. 2018) und zur Zeit der „Sammelbewegung“ aufgenommen, also wohl im Sept. 2018. Das Datum der Neuveröffentlichung bei KenFM Classics ist unbekannt. Das erste KenFM-Gespräch mit Mausfeld ist auf den 05.08.2016 datiert (Abschrift TU München).
- **Gastgeber:** Ken Jebsen
- **Umfang:** 24 Abschnitte · 24 Abgleich-Punkte (g 7 / t 9 / u 2 / o 6), davon 8 als top · 7 Diagramme (5 × groessen, 2 × kurs: Medienvertrauen 2008–2019, Union+SPD und Wahlbeteiligung 1949–2025)
- **Prüfstand:** 3 Staat-Zeilen (Bankenrettung, Griechenland 2015, große Vermögen), 2 Datenlücken, 3 Fragen. Er ist bewusst kurz gehalten, weil nur wenig Amtliches zum Gespräch passt.
- **Offen (❓):** Video-Datum; Reichweite „1,5 Mio.“; 45-Personen-Zahl (amtlich keine gesicherten Daten); Guardian-Bericht zu Schäuble (nur die Bundesregierung geöffnet); Merkel „60 Jahre CDU“; John-Jay-Zitat; Netzwerkstudien zu Vorstandsämtern; USA 1917/Lasswell; Drohnen- und Waffenexport-Rekorde Obamas; Gesamtzahl der Abschiebungen je Präsident; MLK-Bilder; Trumps Kriegsbilanz; „Democracy“ im Namen von Think Tanks; Bedeutung der „250 Mrd.“; Steuerhinterziehung; „15 % Vorurteile“; Strauß-Zitat; Tolstoi-Zitat; Namen zum Kongress für kulturelle Freiheit [0:22–0:23].
- **Weggelassen:** Unbelegte Vorwürfe gegen namentlich genannte Privatpersonen kommen nicht vor. Nicht genannt werden die Namen von Opfer und Tatverdächtigen in Chemnitz [1:09] (auch im Video ohne Namen) und der Name der Zeugin von 1990 [0:57]. Die Andeutung, einzelne Intellektuelle (Untertitel: „Böllen“, „Hanne Arend“) seien über den Kongress für kulturelle Freiheit „eingeseift“ worden [0:22–0:23], steht nur als ❓ ohne Namen.
- **Nicht zu öffnen:** DNB-Katalog (Anubis-Sperre), DHS-Jahrbuch Tabelle 39, MediaPost (Cannes), upenn-Repositorium (ohne Zahlen; stattdessen Kopie des Berichts bei unav.edu), Brown-Startseite (Weiterleitung; Unterseite „economic“ genutzt), Rest der Berliner-Zeitung-Kolumne (Bezahlschranke).

## Personen-Angaben, die offen blieben (Teil 2)
- Geburtsdatum und -ort: Belegt ist nur das Jahr 1949 (Uni Kiel). „22.12.1949, Iserlohn“ steht nur in der Wikipedia und ist daher nicht übernommen.
- Jahr der Emeritierung: ❓
- DNB/GND-Eintrag: nicht abrufbar. Die Bücher sind über Perlentaucher und den Westend-Katalog belegt; „Angst und Macht“ (2019) ist nur über die Westend-Autorenzeile belegt, ohne eigene Verlagsseite.
- Eine Antwort Mausfelds auf Kritik: nicht gefunden (in der Tabelle „Stimmen“ als ❓).
- Stimmen: nur 4 belegte Stimmen (Peglau: Zustimmung und Einwand; SZ/Schultz über Perlentaucher; Andrick/Berliner Zeitung). Weitere Kritik aus großen Medien wurde nicht gefunden: Der zfsed-Artikel und der taz-Artikel handeln nicht von Mausfeld.

## Dateien
- `gen_kenfm.py` – baut die 4 Reiter bei `mausfeld` vor `web`, ist wiederholbar und übernimmt `QW_Q`.
- `rahmen_mausfeld.py` – A-14 mit person/sicht/folgen/web/quellen, Gruppe `ids:['huether','mausfeld']`, „Was ist neu“ (`#a-mausfeld`, Autor), wiederholbar, `QW_Q`.
- `z_kenfm.js` – Skizzen `mkenfm_blocker` (Seed 7800, schematisch laut Mausfeld) und `mkenfm_militaer` (Seed 7801, belegte Werte).
- `z_mausfeldp.js` – Skizzen `mausfeldp_hirte` (Seed 7850, schematisch) und `mausfeldp_stationen` (Seed 7851, belegte Jahre).
- `neu.json`, `notizen.md`, `test.html` (Testkopie), `testz.js` (Ersatz-Helfer für den node-Test).
- Einbau ins Repo (Vorschlag): Dateien nach `werkzeug/gen/mausfeld/`. Dann `python3 werkzeug/zeichnung_einbauen.py` für beide JS-Dateien, danach `rahmen_mausfeld.py` → `gen_kenfm.py` → `rahmen_mausfeld.py`.

## Tests (auf der Kopie)
Folgende Prüfungen sind auf der Kopie bestanden:
- Skizzen wurden in die Kopie eingesetzt. node liefert für alle 4 Skizzen gültiges SVG, eine Sichtprüfung als PNG zeigt keine Überlappungen mehr.
- Die Läufe rahmen → gen → gen → rahmen → rahmen gingen fehlerfrei durch, ohne Dubletten.
- Das Daten-JSON lädt.
- Jede `teile`-Zeile hat einen Abschnitt mit gleicher Zeitspanne, und alle `th` sind in den Themen enthalten.
- `kurs`-Punkte sind aufsteigend, je mindestens 6, Kurs-Ids sind eindeutig.
- illu-Ids entsprechen den Funktionsnamen.
- Kein `{{…}}` im Baum, keine Zeitangabe am Ende der Kopfzeilen, höchstens 2 Zitate je Abschnitt.
- Tafelnamen haben höchstens 23 Zeichen.
- `node --check` meldet für alle JS-Skripte der Kopie OK.
- „Seine Sicht“ wird im 2. Rahmen-Lauf gefüllt.

## Quellen (geöffnet ja/nein)
| Quelle | geöffnet |
|---|---|
| Video/Transkript (Upload) | ja |
| Uni Kiel GSHDL (Lebenslauf) | ja |
| Leopoldina Mitgliederseite | ja |
| Westend Vorschau Herbst 2023 (PDF) | ja |
| Perlentaucher (Buch, SZ-Rezension) | ja |
| Peglau-Rezension (PDF) | ja |
| Berliner Zeitung, Andrick 2025 | ja (nur Anfang, Bezahlschranke) |
| Wikipedia en „Rainer Mausfeld“ | ja (nur als Hinweis, nicht als Beleg genutzt) |
| TU München, Abschrift KenFM 2016 | ja |
| Bundestag Drs. 19/4682 | ja |
| Bundestag Drs. 19/5018 | ja |
| Bundestag hib 19.09.2018 (Bankenrettung) | ja |
| Bundesregierung 29.01.2015 (Schäuble) | ja |
| CFR, Bomben 2016 | ja |
| Brown, Costs of War (economic) | ja |
| SIPRI Fact Sheet 2017 | ja |
| NATO Defence Expenditure 2010–2017 | ja |
| Böll-Stiftung, Leipziger Studie 2018 | ja |
| Uni Mainz, Medienvertrauen 2019 (PDF) | ja (Werte aus Grafik gelesen) |
| Bundeswahlleiterin, frühere Wahlen | ja |
| CRS R43892 (Abschiebungen) | ja |
| Go To Think Tank Index 2018 (Kopie unav.edu) | ja |
| ABC News (Cannes 2009) | ja |
| Voice of America 06.12.2016 | ja |
| MERIP 1992 (Brutkasten) | ja |
| Stanford FSI (Scheidel) | ja |
| US-Außenministerium FRUS (Nixon) | ja |
| bpb APuZ 31/1968 (Jaspers) | ja |
| EUI Cadmus (Katz/Mair) | ja |
| DNB-Katalog | nein (gesperrt) |
| DHS Tabelle 39 | nein (Fehler) |
| MediaPost Cannes | nein (Fehler) |
| Guardian (Schäuble/Varoufakis) | nein (nicht gefunden) |
| zfsed FU Berlin, taz 2022 | ja, aber nicht zum Thema – nicht verwendet |

Mehr Abrufe als der Richtwert (rund 45 Suchen und Abrufe), weil Person, Stimmen und Prüfstand dazukamen.
