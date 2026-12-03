# Bericht – Hüther, „KI und die Menschwerdung des Affen“ (Summit 2026), Kürzel `summit`

## Rückmeldung (kurz)
- **Veröffentlichungsdatum:** nicht gefunden → „2026 ❓“. Anlass laut Veranstalter: Entrepreneurship Summit 16.–18.10.2026, Berlin (Henry-Ford-Bau); Hüther spricht vom „Sonntagmorgen“ → wohl 18.10.2026 ❓.
- **Gastgeber:** Moderatorin des Summits (Fragerunde ab 0:42); ihr Name fällt im Transkript nicht und wurde nicht gefunden ❓.
- **Umfang:** 15 Abschnitte · 18 Abgleich-Punkte (g 3 / t 10 / u 0 / o 5; 8 mit `top`) · 5 Diagramme (4 `groessen` + 1 `kurs` Japan 1987–2010, zwei Reihen, je 6 Punkte).
- **Offen (❓):** Kopplung Haut-/Hirnreifung über das Ektoderm; Bonobos „vorn nackt“; Botenstoffe „wie Dünger“, Plastizität, körpereigene Opiate; Affenfalle als echte Jagdweise; VR-Finanzierung durch die Pornoindustrie; VR als Ursache in Japan; Japan-Werte 2015/2021 (amtlich); „In Regensburg“ [0:15] in den Untertiteln; Name der Moderatorin; Inhalt der Korrektur zu Gerlich 2025.
- **Weggelassen / umschrieben:** Die veraltete, abwertende Bezeichnung für Menschen in Afrika [0:16–0:17] ist nicht übernommen, sondern als „Jäger in Teilen Afrikas“ wiedergegeben (im Steckbrief vermerkt). Sexualität nur knapp als Argument (Partnerwahl, VR, Japan). Keine Vorwürfe gegen Privatpersonen; der ungenannte VR-Entwickler bleibt ungenannt.
- **Nicht geöffnet werden konnte:** NCBI Bookshelf (NBK10080), PMC-Seiten von Ghaznavi (PMC6452514) und Diamond (PMC4084861) – jeweils Browser-Prüfung (Captcha); IPSS-CSV der 16. Erhebung (2021) – Fehler der Seite; IPSS-Übersichtsseite der 16. Erhebung enthielt keine Zahlen.

## Dateien
`gen_summit.py`, `z_summit.js` (summit_stufen, summit_ektoderm; Seeds 7500/7501), `neu.json`, `notizen.md`, `test.html` (Testkopie).

## Tests
- `QW_Q=…/test.html python3 gen_summit.py` zweimal gelaufen, Ergebnis gleich (wiederholbar); Reiter `summit`, `summitab` („Summit: Vortrag“), `summitzeit`, `summitabgleich` vor `web`; Video-Link einmal unter `quellen`.
- Geprüft: Daten-JSON lädt; jede `teile`-Zeile hat einen Abschnitt mit gleicher Spanne; alle `th` in den Themen; `kurs`-Punkte aufsteigend (≥ 6); illu-Ids = Funktionsnamen; kein `{{…}}` im Baum; Tafel-Namen ≤ 24 Zeichen; Wurzel „Vom Affen zum Menschen“ (22 Zeichen).
- Zeichnungen mit `node` und Ersatz-Helfern gerendert, SVG gültig, als PNG angesehen (nichts abgeschnitten).
- Hinweis: Im Repo-Stand steht beim Autor bereits ein Satz `matze…`; die neuen Reiter kommen dahinter, vor `web`.

## Quellen (geöffnet ja/nein)
| Quelle | geöffnet |
|---|---|
| Wikipedia EN: The Part Played by Labour … (Engels) | ja |
| Projekt Gutenberg: Engels, Anteil der Arbeit … (Volltext) | ja |
| Wikipedia EN: The Naked Ape | ja |
| Sutou 2012, Genes to Cells (PMC3510307) | ja |
| Pagel & Bodmer 2003 (Seite Univ. Oxford, DOI 10.1098/rsbl.2003.0041) | ja |
| UNSW Embryology: Ectoderm | ja |
| NCBI Bookshelf NBK10080 (Gilbert) | nein (Captcha) |
| Clay & Zuberbühler 2012, Scientific Reports | ja |
| BMC Public Health: Ghaznavi u. a. 2019 | ja |
| PMC6452514 (dieselbe Studie) | nein (Captcha) |
| IPSS doukou14_s.pdf (Tab. 2-2, 1987–2010) | ja |
| IPSS 16. Erhebung, Übersicht (doukou16_gaiyo) | ja (keine Zahlen) |
| IPSS 16. Erhebung, Basisdaten-Seite | ja (nur Linkliste) |
| IPSS CSV houkokuFigure2_4_1 | nein (Fehler der Seite) |
| ESRI/Kabinettsamt Folien 221004 | ja (keine passenden Zahlen; nicht verwendet) |
| Wikipedia EN: The Boy and the Filberts (Affenfalle) | ja |
| bpb: DDR 1961–1971 | ja |
| GHDI: Die Welt 30.07.1970 | ja |
| Wikipedia EN: Know thyself | ja |
| Annual Reviews: Diamond 2013 | ja (Abstract) |
| PMC4084861 (Diamond) | nein (Captcha) |
| BioNumbers 108621 | ja |
| Max-Planck-Gesellschaft 10.09.2009 | ja |
| MPI EVA: Homo sapiens 07.06.2017 | ja |
| MDPI Societies: Gerlich 2025 | ja |
| RKI edoc: BURDEN 2020 | ja |
| GHI: Kant 1784 | ja |
| Deutsche Biographie: Hüther | ja |
| entrepreneurship.de: Summit 26 | ja |

Suchen/Abrufe: rund 35, mehr als der Richtwert, weil die amtlichen Japan-Daten mehrere Anläufe brauchten.

## Prüfstand
Kurz gehalten: 1 belegter Punkt beim Staat (DDR-Losung, bpb und „Welt“ 1970), 2 Datenlücken (Langzeitdaten zu KI und Denken; Ursachen von Rückenschmerz), 2 Fragen. Mehr Belegtes gibt der Vortrag nicht her; zu „kriegstüchtig“ und Schule wurde nichts recherchiert.

## Zum Merken für die Hauptsitzung
- Entrepreneurship Summit 2026 fand am 16.–18.10.2026 in Berlin statt (Quelle: entrepreneurship.de, in dieser Sitzung geöffnet).
- PMC und NCBI Bookshelf zeigten in dieser Sitzung wieder nur eine Browser-Prüfung; die Verlagsseiten (BMC, Annual Reviews, MDPI, Nature) ließen sich öffnen.
