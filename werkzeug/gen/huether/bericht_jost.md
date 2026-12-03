# Bericht jost – Hüther bei PETER SAMUEL JOST

## Rückmeldung (kurz)
- **Veröffentlichungsdatum:** nicht gefunden ❓ (YouTube-Seite nicht abrufbar, Suchen ohne Treffer). Das Buch „Wir informieren uns zu Tode“ (Herder 2022) wird als „das neueste Werk“ vorgestellt, daher in der Kopfkarte „2022 oder später ❓“.
- **Gastgeber:** sein Name fällt im Transkript nicht. Er ist vermutlich der Kanalinhaber Peter Samuel Jost (so mit ❓ eingetragen). Format: Gespräch, kein Vortrag. Aufgenommen in den Räumen der Akademie für Potentialentfaltung.
- **Umfang:** 27 Abschnitte · 23 Abgleich-Punkte (g 5 / t 10 / u 4 / o 4, davon 8 mit top) · 6 Diagramme (5 × groessen, 1 kurs „Internetnutzung 2010–2020“, Destatis) · 33 Einträge auf der Zeitachse.
- **Offen (❓):** Datum; Name des Gastgebers; „über 30 Bücher“; wann und wie Hüther die DDR verließ; neuroplastische Botenstoffe als „Dünger“ (wie schon bei Schmidt); „Reptilienhirn“ (Angriff, Flucht, Erstarrung); Liebe als Gegenmittel zur Angst (von Hüther selbst als Vermutung genannt); Beginn der Sesshaftwerdung vor 10.000 Jahren; spätere ideologische Nutzung Darwins; Hüthers Rolle im Zukunftsdialog („einer von sechs Kernexperten“, Gruppe „Lernen“; belegt ist nur, dass er im Expertenverzeichnis steht); welches Thüringer Radteam beim Race Across America gemeint ist.
- **Weggelassen:** nichts nötig. Es gibt keine Vorwürfe gegen Privatpersonen und nichts zum Privatleben Dritter. Trump [0:31] und Merkel [1:23] stehen kurz als Beispiele aus seiner Sicht.
- **Nicht geöffnet:** YouTube-Videoseite (Fehler beim Abruf). Im Bericht zum Expertendialog (738.000 Zeichen) habe ich nur den Anfang und das Expertenverzeichnis gelesen, nicht die Kapitel zum Lernen.
- **Prüfstand:** absichtlich kurz, weil das Gespräch den Staat kaum berührt: 1 Punkt (Expertendialog), 2 Datenlücken (keine amtliche Erhebung zur Nachrichtennutzung; die Destatis-Zeitreihe endet 2020), 2 Fragen. Belegte Versäumnisse von Behörden gab es nicht. Ich habe nichts erfunden.

## Verweise statt neuer Recherche
- Gehirn spart Energie und Botenstoffe → Abgleich im Schmidt-Gespräch (`huether-schmidtabgleich`)
- Kant „selbstverschuldete Unmündigkeit“ → Abgleich im Schmidt-Gespräch
- Zwei Grundbedürfnisse → Abgleich im Matze-Gespräch (`huether-matzeabgleich`): Selbstbestimmungstheorie mit drei Bedürfnissen

## Hörfehler berichtigt
Hüter → Hüther, „Burdi“ → Robert Burdy, „amyktal“ → Amygdala, „Matte“ → Mathe, „Potenzialentfaltung“ → Potentialentfaltung (so heißt die Akademie), „atenstärben“ → Artensterben.

## Quellen (geöffnet ja/nein)
| Quelle | geöffnet |
|---|---|
| Video https://www.youtube.com/watch?v=3lHqGTo4Hm4 | nein (Abruf fehlgeschlagen) |
| Leipziger Internet Zeitung 23.09.2022 (Buch, Burdy, Herder 2022) | ja |
| Kurzvita Hüther (handwerk.de) | ja |
| Baldwin & Schultz 1983, Science (PubMed 17815197, doi 10.1126/science.221.4607.277) | ja (Zusammenfassung über PubMed) |
| Portugal u. a. 2014, Nature (PubMed 24429637, doi 10.1038/nature12939) | ja (Zusammenfassung über PubMed) |
| Arnsten 2009, Nat Rev Neurosci (PubMed 19455173, doi 10.1038/nrn2648) | ja (Zusammenfassung über PubMed) |
| Hublin u. a. 2017, Nature (PubMed 28593953, doi 10.1038/nature22336) | ja (Zusammenfassung über PubMed) |
| Schofield u. a. 2018, Primates (PMC5843669) | ja (Volltext) |
| Guess u. a. 2023, Science (PubMed 37498999, doi 10.1126/science.abp9364) | ja (Zusammenfassung über PubMed) |
| BioNumbers 112055 (7.000 Synapsen, nach Pakkenberg 2003) | ja |
| darwin-online, Origin 1859, Kapitel III | ja |
| Leibniz-HBI, Digital News Report 2025 (Pressemitteilung) | ja |
| Leibniz-HBI, Arbeitspapier 72 (DNR 2024) | ja |
| Destatis, IKT-Zeitvergleich 2010–2020 | ja |
| Bundesregierung, Bericht Expertendialog 2012 | ja (nur teilweise) |
| IAB-Kurzbericht 5/2024 (doku.iab.de) | ja |
| UEFA, „EURO’s biggest shocks“ | ja |
| Tour-Magazin 26.06.2013 (RAAM, rund 5.000 km) | ja |
| Lebenslauf Hartmut Rosa (Uni Erfurt) | ja |
| Abschrift von IAB 5/2024 auf thadeus-roth.de | ja, nicht verwendet (stattdessen das IAB-Original) |

Etwa 22 Suchen und Abrufe sowie 8 Abfragen bei PubMed.

## Test
`QW_Q=/home/claude/scratch/hue_jost/test.html python3 /home/claude/scratch/hue_jost/gen_jost.py` lief zweimal ohne Fehler (wiederholbar). Die vier Reiter stehen vor `web`, und der Video-Link wurde unter `quellen` nachgetragen. Geprüft: Das Daten-JSON lädt. Jede `teile`-Zeile hat einen passenden Abschnitt, und die Abschnitte schließen lückenlos aneinander an. Alle `th` stehen in den Themen. Die `kurs`-Punkte steigen auf. Die illu-Ids stimmen mit den Funktionsnamen überein. Im Baum steht kein `{{…}}`. Kein Tafelname ist länger als 24 Zeichen, und es kommt kein „µ“ vor. Die Zeichnungen habe ich mit `node` und Ersatz-Helfern getestet: gültiges SVG, als PNG gerendert und angesehen.

Hinweis: In der Testkopie liegt schon ein Reiterblock `summit…` (von einem anderen Helfer). Er stört nicht.
