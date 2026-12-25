# Quellwissen – Handbuch für Claude

Nachschlagewerk zum Skill `quellwissen`. **Nie ganz lesen** – nur den gerade nötigen Abschnitt:
`grep -n '^## ' werkzeug/HANDBUCH.md`, dann `sed -n 'START,ENDEp'`.

## Struktur und Werkzeuge
- `quelle/gruenwissen.html` – **die Quelle** (nur diese bearbeiten). Sie ist zugleich die Artefakt-Datei.
- `index.html` – gebaut von `werkzeug/build.sh`. Nie direkt bearbeiten.
- `manifest.webmanifest`, `sw.js`, Icons, `fotos/`, `lib/` (three.js offline).
- `werkzeug/`:
  - `bausteine.py` – Python-Helfer für Kapiteldaten
  - `einbauen.py <bereich> <json> [nach_id]` – Eintrag einsetzen/ersetzen (Bereiche: pflanzen, selbstversorgung, getreide, biochemie, rezepte, autoren, welt)
  - `welt.js` – Weltkarten-Modul; `welt_einbauen.py` bettet Daten (`welt_daten/welt_basis.json`, `relief.jpg`) und Modul ein
  - `minis_bauen.js` – PNG-Vorschaubilder für die Startseite (`#minibilder`), macht sie auf Tablets schnell
  - `zeichnung_einbauen.py datei.js` – Zeichenfunktionen einsetzen
  - `pruefen.py` – Links, Zeichnungs-IDs und JS-Syntax prüfen
  - `alles.sh` – Realismus-Modul, plus_einbauen, welt_einbauen, minis_bauen (`NODE_PATH=$(npm root -g)`), pruefen, build (muss „OK“ melden)
  - `foto.js` – Screenshot: `node werkzeug/foto.js "#a-ganser-video" bild.png` (schreibt Zeichnungs-Ausschnitte `bild_z0.png`)
  - Karten-Screenshot: kleines Playwright-Skript, das `#welt` mit `window.QW_STANDBILD=true` öffnet und z. B. `QWWELT.grund('de_su')`, `QWWELT.bl('SN')`, `QWWELT.flieg(lon,lat,zoom)` ausführt
  - `foto3d.js` – 3D-Standbild
- Eigene Generator-Skripte (`gen_*.py`) und Zwischendateien gehören in den Scratchpad, nicht ins Repo.

## Startseite: Gruppen in Teil S

In `uebersicht()` hat Teil S feste Gruppen (`SG`). Neues S-Kapitel dort eintragen, sonst landet es unter „Weitere“. Autoren und Teil W erscheinen automatisch.
- Garten & Boden: huegelbeet, boden, mischkultur, mulch
- Anbau: aussaat, tabak, hanf
- Sammeln & Küche: knospen, blueten, kueche, hefe, einfrieren, wildgruen
- Hausapotheke: tinkturen, faktencheck
- Haus & Hof: heizen, waschmittel
- Pilze: pilze
- Ernährung & Körper: energie, fette, proteine, kohlenhydrate, abnehmen, naehrwerte, mikronaehrstoffe

## Weitere Fehlerquellen

- Auch `...]))` am Ende von `tab(...)` innerhalb einer Liste prüfen, bevor das Skript läuft.
- Rezepte im Text als Klartext nennen (kein `{{r:…}}`).
- Ids von W-Kapiteln z. B. `dgeschichte`, nicht `deutschland-politik`.

## Datenmodell

Daten stehen in `<script type="application/json" id="daten">` mit den Arrays `pflanzen` (P), `selbstversorgung` (S), `getreide` (G), `biochemie` (B), `rezepte` (R), `autoren` (A) und `welt` (W). Zurückschreiben:
```python
s=json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
open(Q,'w').write(h[:m.start(2)]+s+h[m.end(2):])   # m = re.search(r'(<script type="application/json" id="daten">)(.*?)(</script>)',h,re.S)
```

**Pflanze** (`id` `p01`…, `nr` `P-01`):
- Felder: `name`, `botan`, `volksnamen[]`, `illu`, `fotos[]`, `kurz`, `steckbrief[[k,v]]`, `reiter[]`.
- Standard-Reiter: botanik (mit `standort`-Block), inhaltsstoffe, wirkung, heilkunde, rezepte, selbstversorgung, sicherheit, quellen. Dazu nach Bedarf Tradition & Storl.

**Kapitel S/G** (`id` frei, `nr` `S-08`…):
- Felder: `titel`, `illu`, `fotos[]`, `text`, `stichworte[]`, `pflanzen[]` (Links wie `"p03#rezepte"`), `kurz`, `steckbrief`, `reiter[]`.
- Einträge ohne `reiter` sind kurze Verfahren und erscheinen nur in der Übersicht.

**Welt** (`w`, `nr` `W-01`…): wie Kapitel S. Route `#w-<id>-<reiter>`, Link `{{w:id|Text}}`. **Ids ohne Bindestrich** (sonst bricht die Route). Titel von Teil W steht im Objekt mit `W:['Teil W',…]`; kein `&` im Titel (wird doppelt maskiert).

**Biochemie** (`b`): `id`, `titel`, `text`, `stichworte`, `pflanzen`, optional `reiter`.

**Rezepte** (`r`, `nr` `R-01`…): wie Kapitel, mit Zutaten, Schritten (Tabelle), Bildleiste (`rezept_leiste`) und Tipps. Kleinere Rezepte können auch als `karten("rezept",[rez(…)])` in einem Kapitel-Reiter stehen (z. B. S-17 Pilze).

**Autoren** (`a`, `nr` `A-01`…): Felder `id`, `nr`, `name`, `botan` (Beruf), `volksnamen[]`, `kurz`, `steckbrief[[k,v]]`, `reiter[]`.
- Bestand: A-01 nehls, A-02 storl, A-03 krall, A-04 ganser, A-05 goethe, A-06 kowallik, A-07 wolff (Christian Wolf, More Nutrition), A-08 ungeskriptet (Podcast-Sammeleintrag: Reiter kanal, folgen, dann je Folge vier Reiter mit Gast-Kürzel, z. B. gudwis, gudwisab, gudwiszeit, gudwisabgleich; Generator-Vorlage gen_ungeskriptet.py; Transkripte holt Tom mit transkript.py in a-Shell) (mit Werkverzeichnis, Politik & Weltbild, Zitate, Reisen auf der Karte).
- **Einheitliche Reiter** (jeder Autor bekommt alle, die es hergibt):
  1. `person` – Werdegang, Kurz zusammengefasst
  2. `buecher` – `karten` mit `art:"buch"` (id, titel, kat "alle", jahr, verlag, kurz, zutaten = Eckdaten, schritte = Kernpunkte); Jahre der Erstausgabe als [Ergänzung]
  3. `kernideen` – 5–6 nummerierte Abschnitte
  4. `praxis` – Tabelle „Empfehlung | So beschreibt X es | Fundstelle“ (keine W/T/A-Kürzel, die werten), optional Umsetzungsschritte
  5. Video-Reiter (siehe unten)
  6. `einordnung` mit Titel **„Abgleich“** bzw. `pruefung` „Video: Abgleich & offene Fragen“
  7. `web` – „Web & Videos“: Tabelle 🌐 Kanal | Link (Webseite, YouTube, Podcast, Telegram …) und Tabelle ▶️ Video | Art/Kanal | [ansehen](url). Nur geprüfte Links (Webseite per WebFetch, Videos per WebSearch mit `allowed_domains:["youtube.com"]`).
  8. `quellen` – `q([titel,url],…)` plus Textzeile zur Grundlage

**Blocktypen** in `reiter[].bloecke[]`:

| typ | Felder |
|---|---|
| text | text |
| hinweis | text, optional storl:true |
| abschnitt | titel, liste[] oder nummern[] |
| tabelle | kopf[], zeilen[[...]] |
| karten | art (anwendung/rezept/buch), filter[[k,label]], eintraege[] (id, titel, kat, beleg W/T/A, teil, kurz, zutaten[], schritte[], hinweis, tipp; rezept: menge, zeit; buch: jahr, verlag) |
| quellen | eintraege[[titel,url]] – Einträge ohne URL werden als Klartext gezeigt |
| illu | id (Zeichnungsname), titel |
| standort | licht, wasser, naehrstoffe (1–5), ph, boden, ellenberg, hinweis |
| baum | titel, wurzel, unter, knoten[{t, h?, i?, k:[…]}] – Ast-Titel dürfen mit Emoji beginnen (Abzeichen nimmt `Array.from(t)[0]`, Emoji wird im Label entfernt) |
| schichten, nachbarcheck | Spezialblöcke |
| naehrdiagramm | titel, start (k/e/f/s/c/b/ed/mix oder Mikro ca/mg/ka/fe/zn/jo/va/vd/ve/vk/vc/fo/b12), daten[] (nur in S-25 Reiter `naehrliste`) oder quelle:"naehrliste" |
| karten art:"naehrstoff" | wie anwendung, zusätzlich ref (Referenzwert in der Kopfzeile); Labels „Auf einen Blick“/„Im Detail“ |
| kurs | Verlauf im Börsenkurs-Stil (nur echte Zeitreihen über Jahre, keine Kategorienvergleiche): id (Speicherschlüssel), titel, reihen[{name, kurz?, einheit, dez?, farbe?, hoeherGut? (true/false/null), punkte[[jahr,wert],…] – optional dritter Wert als Anzeige-Text, `[2024.03, 23708, "12.01.2024"]`, für Stichtage innerhalb eines Jahres}], hoeherGut (Standard für alle Reihen; false = Anstieg rot), zeitraum[] (Jahre, sonst automatisch z. B. 10/25/50 + Max), schnitt (gleitender Ø in Jahren, Knopf „Ø n J.“), vergleich:false (schaltet „Vergleichen“ = Index Start = 100 ab), quelle, hinweis. Lücken in den Jahren werden gestrichelt. Beispiel: W-04 `verlauf` |
| energierechner | titel (Eingaben in localStorage `qw-energie`, Tagesziel für naehrrechner) |
| naehrrechner | titel, quelle:"naehrliste", vorlagen[{n,z:[[name,g]]}] (gespeichert in `qw-mahlzeiten`) |

**bausteine.py:** `tab(kopf,*zeilen)`, `txt`, `hin`, `abs_(titel, liste=/nummern=)`, `illu`, `std(...)`, `karten`, `anw(id,titel,kat,beleg,teil,kurz,zut,schr,hinweis,tipp)`, `rez(id,titel,kat,menge,zeit,kurz,zut,schr,tipp,hinweis)`, `q(...)`, `R(id,titel,*bloecke)`. Für Themenbäume im Generator: `baum(t,w,u,kn)` und `n(t,*k)` selbst definieren (Vorlage `gen_goethe.py`).

**Belegstufen:** W = wissenschaftlich/amtlich, T = traditionell, A = alternative Quelle (nur bei Pflanzen-Anwendungen; bei Autoren-Aussagen weglassen).

**Inline-Text:** `**fett**`, Markdown-Links `[Titel](url)`, interne Links `{{p:p03|Löwenzahn}}`, `{{p:p02#rezepte-pesto|Pesto}}`, `{{s:…}}`, `{{b:…}}`, `{{g:…}}`, `{{w:…}}`, `{{a:krall-video|…}}`.

**Hash-Routen:** `#p05`, `#p05-rezepte`, `#s-hanf-licht`, `#g-brot`, `#b-lithium-nehls`, `#r-<id>`, `#a-<id>-<reiter>`, `#w-<id>-<reiter>`, `#teil-S`, `#welt`, `#welt-<ebene>` (z. B. `#welt-de_su`, `#welt-staat`, `#welt-goethe`).

**Bestand (Stand 26.10.2026 – aktuellen Stand immer per Python aus dem Daten-JSON ermitteln):**
- Pflanzen p01–p24 (u. a. Brennnessel … Hanf, p23 Aloe vera, p24 Rainfarn).
- Selbstversorgung S-01–S-17: huegelbeet, boden, mischkultur, knospen, tabak, hanf, blueten, tinkturen, aussaat, kueche, einfrieren, wildgruen, mulch, faktencheck, heizen (Obstbaumholz), hefe, pilze. Verfahren: jauche, auszug, trocknen, einfrieren, samen.
- Getreide: brot, mais, bier. Rezepte R-01–R-25 (… Aufstriche, R-15 Baumstriezel, R-22 bis R-24 nach Bildschirmfotos, R-25 Weihnachtsplätzchen nach Rezeptzettel); die aktuelle Liste liefert das Daten-JSON.
- Biochemie: rund 55 Stoffe (u. a. lithium, lignin, gaerung, pilzgifte).
- Autoren A-01–A-05.
- Welt W-01–W-11: geld, erfindungen, kriege (mit Sicht Ganser), suizid, demenz, kriminalitaet, deutschland (Deutschland in Zahlen), politik (Staatsformen), dgeschichte (politische Geschichte & System), grundgesetz, partei (Partei gründen).

## Videos und Transkripte auswerten

- **Ohne Transkript nichts auswerten.** YouTube liefert in der Sandbox weder Transkript noch Untertitel (WebFetch nur Titel, Kanal, Datum, Kapitel; pip/YouTube gesperrt). Eckdaten holen, dann den Nutzer um das Transkript als Datei bitten (YouTube-App: „…“ → „Transkript anzeigen“).
- **Transkript verdichten** (spart Lesevolumen): Zeilen `[hh:mm:ss] Text` in 3-Minuten-Blöcke zusammenfassen und die Datei komplett lesen, bevor geschrieben wird:
  ```python
  for l in L: m=re.match(r'\[(\d+):(\d+):(\d+)\] ?(.*)',l); s=int(m[1])*3600+int(m[2])*60+int(m[3]); B.setdefault(s//180,[]).append(m[4])
  ```
- **Aufbau beim Autor** (Vorbild `gen_krall.py` / `gen_ganser.py`):
  - Reiter `video` „Video: <Originaltitel>“: Einleitungstext (Titel, Kanal, Datum, Dauer, Kennzeichnung) + A 🧭 Steckbrief (Thema in einem Satz, Titel, Format inkl. Werbeblöcke, Sprecher, Dauer, Datum, Kapitel, Grundton, Hinweis) + B 🌳 `baum` (Wurzel = Videotitel, `unter` = Gast · Kanal · Datum · Dauer, Äste mit Emoji und Fundstellen) + Piktogramm-Legende + C 🎯 Kernaussagen (# | Aussage | Begründung | Fundstelle | ★–★★★) + I 🗂️ Ein-Seiten-Zusammenfassung.
  - Reiter `abschnitte` „Video: Abschnitte“: D je Abschnitt `ab(titel, zusammenfassung, zitate, aussagen, bezug, ergaenzungen)` → Zusammenfassung, 💬 Zitate, 📌 Fakt/Behauptung/Meinung/Beispiel, 🔗 Bezüge, 📚 Ergänzungen. Fundstellen `[h:mm]`.
  - Reiter `zeitleiste` „Video: Zeitleiste & Verzeichnisse“: E Zeitleiste (📚 für ergänzte Daten), F1 👤 Personen, F2 🗺️ Orte, F3 📖 Begriffe – jeweils mit Fundstelle.
  - Reiter `pruefung` „Video: Abgleich & offene Fragen“: neutraler Satz + Tabelle „Aussage | Gängige Darstellung (Mainstream) / Daten 📚 | Quelle“, 🧩 Spannungen im Gespräch (Gegenfragen des Gastgebers), 💡 Was man mitnehmen kann, ❓ Offen, 🔎 Weiter recherchieren.
  - Quellen: Video-Link mit Originaltitel und Kanal zuerst.
- Bei Autoren ohne Zeitstempel (Nehls, Storl) diese Teile als Abschnitte im Reiter `videos` (Steckbrief, Kernaussagen, Zusammenfassung, Zeitleiste, Verzeichnis, Offen) und vermerken, dass Fundstellen fehlen.
- Neuer Autor: Generator schreibt `a_<id>.json`, dann `python3 werkzeug/einbauen.py autoren a_<id>.json <vorheriger_autor>`.

## Zeichnungen (Modul `IL`, Objekt `Z`)

Jede Zeichnung ist eine Funktion `name(){ seed=…; let g=''; …; return {vb:'0 0 B H', breit:true, leg:[], svg:g}; },`. Sie wird über `illu`-Blöcke oder das `illu`-Feld eines Kapitels eingebunden.

**Helfer:**
- `blatt(x,y,len,breit,winkel,{teeth,heart,fill,deep})`, `stiel(pfad,breite,farbe)`
- `korb`, `stern`, `jblute`, `fieder`, `hblatt`, `kolben`, `pfahl`, `rhizom`, `trieb`, `haare`, `fasern`, `erde`
- `rot(punkte,cx,cy,winkel)`, `R()` (runden), `rnd()` (mit `seed` gesetzt)
- `mk(x,y,n)` (Nummernkreis), `lbl`/`lbl2`/`wrap` (Beschriftung)
- `vign(i,titel,inner)` (150 px breite Felder mit Untertitel), `rahmen`
- **Rezept-Bildleiste:** `rezept_leiste([[icon,titel,opts]])` mit Icons schuessel, kneten, warm, kalt, topf, kasten, ofen (opts: inhalt topf/kasten, kalt, t), mixer, kartoffel, einweichen, pinsel, teilen (n, t), kerne, gitter. Seit 06.12.2026 für Plätzchen: waffeleisen, wolf (Fleischwolf), blech (`form:'spritz'|'kipferl'`), waelzen, dose, rost; ofen mit `inhalt:'blech'`; kalt mit `ruhe:true` (Teig ruht, ohne Aufgeh-Bewegung); Teigfarbe `f` bei kalt, teilen, kneten. Einbau-Skript `werkzeug/gen/rezepte/leiste_plaetzchen.py` (bricht ab, wenn schon eingebaut).
- **Kalender:** `ak_tafel(rows, titel, sd)` – Monatsbalken mit Marker für den aktuellen Monat (Aussaatkalender).
- Vor dem Einsetzen testen: `node -e` mit Ersatz-Helfern (`lg`, `shade`, `rnd`) die Funktionen aufrufen und `vb` ausgeben.

**Stil:**
- `lg(c0,c1,winkel)` und `vg(farbe)` liefern Verlaufs-URLs; `shade(farbe,±x)` hellt auf oder dunkelt ab – Werte als Bruch (z. B. `-0.3`), nicht ganzzahlig.
- Der Nachbearbeiter `stil()` macht aus jeder Hex-Füllung einen Verlauf und ergänzt dunkle Konturen. Große Figuren bekommen einen Bleistift-Filter. Darum einfach mit natürlichen Hex-Farben zeichnen.

Beschriftungen bekommen genug linken Rand und kurze Texte; nach dem Screenshot abgeschnittene oder überlappende Beschriftungen durch Verschieben/Kürzen beheben (z. B. Beschriftungen abwechselnd oben/unten in mehreren Höhen). Texte mit `paint-order:stroke;stroke:var(--surface)` lesbar halten. Farben für Text: `var(--ink)`, `var(--muted)`, `var(--line)`.

## Statistik-Diagramme

Balken- und Säulendiagramme als Zeichnungsfunktionen (Vorlage `werkzeug/z_stat.js`, `z_stat2.js`): horizontale Länder-Balken mit Bundesdurchschnitt als gestrichelte Linie (hinter den Balken), gestapelte Säulen (Männer/Frauen), runde Achsenschritte (`[1,1.5,2,2.5,3,4,5,6,7.5,8,10]`), Achse bei Bedarf nicht ab 0 (`b0`), Balken wachsen per `<animate>`. Weitere Vorlagen: `z_politik.js` (Zeitleiste Staatsformen, Kanzler-Balken, Bundestag-Halbkreis, Welt-Zeitstrahl), `z_gg.js` (Aufbau Grundgesetz), `z_partei.js` (Schritt-Kacheln), `z_pilze.js` (Pilzaufbau, Hutunterseiten, Doppelgänger), `z_welt.js` (Geld- und Erfindungs-Zeitstrahl).

## Weltkarte (`werkzeug/welt.js`, Objekt `window.QWWELT`)

- Dunkles Dashboard: Canvas-Globus (orthografisch) oder flache Karte, Zoom bis 40, Relief-Textur pixelweise (inkl. **Meerestiefen** aus Natural-Earth-Bathymetrie), Beschriftung mit Kollisionsprüfung (`text()`/`frei()`), Info-Karte rechts, Legende unten links.
- **Grundkarten** in `GRUND` (Gruppen Natur, Menschen, Wirtschaft, Politik, Deutschland): Werte-Ebenen mit `p` (Palette), `s` (Skala 0–1), `lg` (Legende); Raster-Ebenen `r`; Kategorie-Ebene `kat` (Staatsform, `STAAT`-Listen nach ISO3); Bundesländer-Ebenen `de:1` mit `q` (Quelle) und `l` (Kapitel-Link) – Daten `DE`, `DEX`, Werte über `deWert(code,key)`, Info mit Rangliste `balken()`; beim Wählen fliegt die Karte nach Deutschland.
- **Overlays** `S.ov`: namen, staedte, grenzen, innen (Bundesstaaten/Provinzen), fluesse, landschaft, gipfel, natur (Gletscher, Schelfeis, Salzpfannen, Riffe), tiefen, nacht, kriege, wander, erf, geld, goethe, Getreide, Rohstoffe (ROH), pfl, rez, aut; Verkehr & Siedlung (Standard aus): strassen, bahn, haefen, flug, stadtfl (bebaute Flächen), zonen (Zeitzonen). Jede Ebene ist auch per Route einschaltbar (`#welt-bahn`).
- **Daten:** Natural Earth (Länder, Städte, Flüsse, Seen, Regionen, Gipfel, admin_1 für Bundesländer, Bathymetrie), OWID (Bevölkerung, Energie, Gesellschaft), eigene kuratierte Listen in `welt.js` (KRIEGE, GANSER, WANDER, ERF, GELD, GOETHE, TIEFEN …). Aufbereitung im Scratchpad mit `dash/prep2.py` → `welt_daten/` (Natural-Earth-Repo per sparse checkout von GitHub, npm ist gesperrt).
- **Feindaten** `welt_daten/welt_fein.json` (eingebettet als `#weltfein`, Aufbereitung `welt_daten/prep/welt_fein_prep.py <rohdaten>`): Natural Earth 50m Land/Seen, 10m Flüsse und Landgrenzen als Base64-Varint-Ringe (1/100 Grad, delta-kodiert; `feinRinge()`, `feinLinien()`), Seenamen `seeN`, Meerengen/Kaps/Inseln `marken`, ~6.000 weitere Städte (10m, `min_zoom` als Stufe, deutsche Namen über `DE_NAMEN`). `hoehe.jpg` ist jetzt 4096×2048 (Land aus NASA-Bump, Meerestiefen aus dem alten 2k-Bild; 128 = Meeresspiegel).
- **Detaildaten** `welt_daten/welt_detail.json` (≈2,3 MB, eingebettet als `#weltdetail`, erst beim Hineinzoomen bzw. Einschalten einer Ebene gelesen; `detail()`): ~33.000 weitere Orte aus GeoNames (ab 15.000 Ew., D/A/CH/LI/LU/NL/BE/DK/PL/CZ/FR ab 5.000; Dubletten zu den Natural-Earth-Städten entfernt; Einwohner, Land, Hauptstadt), Natural Earth 10m: Land, kleine Inseln, Seen (+ Europa/Nordamerika), Gletscher, Schelfeis, Salzpfannen, Riffe, Zusatzflüsse Europa/Nordamerika/Australien, ~2.000 Flussnamen mit Laufrichtung, ~1.700 Seenamen, ~1.150 Landschafts-/Meeresnamen (`geo`, Art g/w/e/h/i/k/m/b/s, ggf. Winkel), ~560 Gipfel mit Höhe, Gliedstaaten-Grenzen und -Namen (`a1`, `a1N`, deutsch über `name_de`), umstrittene Linien, Straßen (Rang ≤ 4), Bahnen (Rang ≤ 6), Häfen, Flughäfen, bebaute Flächen (≥ 50 km²), Zeitzonen. Aufbereitung: `python3 werkzeug/welt_daten/prep/welt_detail_prep.py <natural-earth-geojson-ordner> <cities5000.json> <countries.json>` (Natural Earth per `raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/…`, GeoNames aus dem PyPI-Paket `geonamescache`; Rohdaten nicht einchecken). Format: Ringe/Linien Base64, Startpunkt relativ zum Ende der vorigen Linie, Schritte bis ±7 Einheiten in einem Byte, sonst Escape 225 + Varints (`detDek()`, Quantisierung `q[k]`, sonst 1/100 Grad); Orte als Namensliste + Varint-Strom in 2°-Zellen (`orte()`).
- **Zeichenwege Detail:** Sichtbox je Bild `vb()`, `imBlick()`/`vis()` (+ `winzig()` überspringt Unter-Pixel-Ringe), `detStriche()`/`detFlaechen()`, `verkehr()`, `detailNamen()` (Reihenfolge: Zeitzonen, Gliedstaaten, kleine Seen, Flüsse, Flughäfen/Häfen, GeoNames-Orte); Beschriftungs-Kollision über Raster `boxAdd()`/`frei()` (48 px); gedrehte Namen `textR()` mit `bildWinkel()`. Ort antippen → `infoOrt()` (Name, Land, Einwohner mit Quelle, Koordinaten); die Suche findet auch GeoNames-Orte. Test-API: `QWWELT.orte()` (gezeichnete Orte mit Bildposition), `QWWELT.felder()` (belegte Beschriftungsfelder).
- **Feine Küste im Ausschnitt (WebGL):** ab Zoom 2,6 zeichnet `glDetailBau()` 10m-Land, Inseln und Seen für den Sichtbereich (+ Rand, bis 4096 px) in eine eigene Textur; der Shader nutzt sie im Fenster `uDet` (u0, v0, Breite, Höhe) statt der Weltmaske (`glKueBind()`); Neuaufbau verzögert, wenn der Ausschnitt das Fenster verlässt oder die Auflösung nicht mehr passt (`glDetail()`). Canvas-Rückfall: 10m-Küstenlinie ab Zoom 3.
- **Küsten-Maske:** `glKueste()` zeichnet Land/Seen einmalig in eine 4096er-Textur (`tKue`, R Land, G Seen) plus 1024er (`tKueW`, G weich für Flachwasser); der Shader entscheidet Land/Wasser daraus mit `fwidth` (Kante 1–2 px, heller Küstensaum). Beim Hineinzoomen Detailrelief (`rid()`, periodisch 256 → keine Naht am 180°-Meridian), feine Küstenlinie ab Zoom 2,4, im Canvas-Rückfall Küste + Seen als Vektor.
- **Präzision:** Schalter `netz` (Gradnetz mit Gradzahlen, Abstand nach Zoom) und `kreise` (Äquator, Wende-/Polarkreise, Nullmeridian, 180°; `null` = automatisch an in der Scheibe); Statusfeld oben links (`status()`: Maßstab, Zoom, Bildbreite, angetippte Koordinaten); Koordinaten auch in der Info-Karte.
- **Scheibe (2D):** wird mit `scheibeMass()` über der Legende eingepasst (`SCHR`, `SCHY`); Außenring mit Längengraden und 24-h-Ring (`scheibenRing()`), Eiswall mit Kliffkante/Schatten, Eisberge, Sonnen-/Mondbahn des Tages (`mond()` vereinfachte Bahnformel), Lichtkegel, Kompassrose (Norden zur Mitte).
- **API:** `QWWELT.oeffne(root,ebene)`, `waehle(iso)`, `flieg(lon,lat,z)`, `hist(art,i)`, `grund(k)`, `bl(code)`, `zustand`, `zeichne()`, `legende()`.
- Neue Ebene: Daten + `GRUND`-Eintrag + ggf. Info/Legende ergänzen, `welt_einbauen.py` (läuft in `alles.sh`), Screenshot prüfen.
- **Themen-Ebenen** (31 Datensätze, Gruppen Natur · Himmel · Deutschland · Menschen · Geschichte · Wirtschaft · Politik): Datei `welt_daten/welt_themen.json` (≈ 780 KB), gebaut mit `python3 -I werkzeug/welt_daten/prep/themen_holen.py` (ohne Angaben: `welt_daten/themen/a|b/fertig` und `welt_daten/themen/roh/ne_10m_admin_0_disputed_areas.geojson`; sonst `<ordner-a> <ordner-b> [geojson]`) aus den Ebenen-Dateien (Kopf `{id,name,gruppe,typ,einheit,legende,quellen,hinweis,daten}`); nur die Form wird kompakt gemacht (Linien/Ringe Base64-Varint 1/100 Grad als `{_l}`, Objektlisten als `{_r,d}`), Inhalte bleiben unverändert. `welt_einbauen.py` bettet `index` + `strittig` als `#weltthemen-index` (beim Start gelesen) und die Ebenen als `#weltthemen` ein (erst beim Einschalten gelesen, `th(id)` dekodiert einmalig).
- **Themen-Maschine** in `welt.js` (Abschnitt „Themen-Ebenen“): `thInit()` baut aus dem Index die Schalter `THS` – Überlagerungen als `S.ov[id]`, Landes-/Raster-Ebenen als `GRUND[id]` (`th`, `thw` Werte, `thk` Kategorien, `thl` Listen wie Bündnisse/Reiche mit Auswahl `S.thw[id]`, `thr` Raster, `kre` Landkreise). Typen: `punkte` (`thPunkte`), `linien` (`thLinien`, verdichtet auf ≤ 2°), `flaechen` (Windgürtel), `raster` (`thRasterBild`, pixelweise wie das Relief), `land-wert`/`land-kat`/`land-liste` (`thFarbe`, `thLandExtra`), `kreise`, `himmel` (`thHimmelHinten` = Himmel hinter dem Globus, `thHimmelOben` = Zenitpunkte auf Karte/Scheibe). Antippen: `thAn()` → `infoThema()`; Landes-Ebenen ergänzen die Länder-Info (`thLandBlock`), ohne Land `thUebersicht`. Legende `thLegende()`/`thLegGrund()`, Quellenzeile `thQuelle()`. Auswahl-Tafel `.qwk-th` (Desktop neben den Ebenen, Handy als Blatt) mit Suche, Gruppen, „An:“-Leiste, „alle aus“. Route `#welt-<schalter>` (z. B. `#welt-vulkane`, `#welt-kreise`, `#welt-klima_kalt`). Test-API: `QWWELT.themen()`, `QWWELT.thema(k,an)`, `QWWELT.thTreffer()`.
- **Neue Themen-Ebene:** Datei mit Ebenen-Kopf in einen der Eingangsordner, Hol-Skript laufen lassen; ohne Eintrag erscheint sie mit Standardzeichen. Für eigene Darstellung einen Eintrag in `THK` (nur Zeichen, Farbzuordnung, Zoom-Staffel `rz`/`nz`, Info-Aufbau – keine Inhalte), ggf. `teile` für mehrere Schalter aus einer Datei. Danach `alles.sh` und Bildschirmfotos (WebGL und `?canvas`).
- **Umstrittene Gebiete:** `strittig` im Index (Natural Earth Admin-0 Disputed Areas; `NOTE_BRK` → „verwaltet von … · beansprucht von …“, ohne Angabe „Status laut Quelle umstritten“; übrige Vermerke und englische Gebietsnamen über die Tabellen `VERMERK`/`NAME_KORR` im Hol-Skript eingedeutscht – ein unbekannter Vermerk bricht den Lauf ab; UN-Zonen und ganze Staatsflächen Israel/Belize ausgelassen), Schraffur `strZeichnen()`, Info `infoStrittig()`, Schalter `strittig` (Standard an, nur mit Grenzen).
- **Feinheiten:** Auswahl auch für Überlagerungen über `THK[id].wahl` (Kraftwerke nach Art, Stützpunkte nach Betreiber; Wert in `S.thw[id]`); Erdbeben/Vulkane folgen dem Jahres-Regler (`thJR()`: Regler < 2023 → Beben bis zum Jahr, Jahrzehnt weiß umrandet); Subduktions-Zähne aus PB2002 (erste Platte links der Linie, „/“ = zweite taucht ab, „\\“ = erste; an 7 bekannten Gräben geprüft); Himmelsnamen auf Karte/Scheibe werden nach allen Kartennamen gesetzt (`thSpaet()`), am Globus nur außerhalb der Erdscheibe; volle Legende aller Themen per „+ n weitere“ / „Ganze Legende der Themen“ (`thLegVoll()`).
- **Sonnenstand:** `sonne()` rechnet nach NOAA/Spencer (mit Zeitgleichung); Schalter `sonnenstand` zeigt den Zenitpunkt mit Tagesbahn.
- **3D-Scheibe** (`scheibe3d()` in `welt.js`, Route `#welt-scheibe3d`, three.js erst beim Klick): Eisklippe (Schichtung, Hohlkehle, Spalten, Schneekrone, Textur `eisT`), Tafeleisberge/Treibeis (instanziert), Sockel; Kamera-Sprünge Von oben / Am Eisrand / Von außen / Rundflug; Beschriftung über `schild()` mit Mindest-/Höchstgröße und Überlappungsprüfung `ordnen()`.
- **Varianten „Hinter der Eiswand“:** Kuppelrand (Firmament mit Sternen nach Deklination, Polarstern über dem Nordpol), Wasser über der Feste, Weitere Länder (frei erzeugt, namenlos, äußerer Eisring), Endloses Eis (Gebirge, Spalten, Polarlicht), Säulen. Neue Variante: Text in `AUSSEN` (Paar „Nach Darstellung mancher Vertreter …“ / „Gängige Darstellung: …“), Bau-Funktion + Kamera/Nebel in `VAR` – wird beim ersten Aufruf gebaut.
- Qualitätsstufe `Q` (0 sparsam … 2 Desktop, `?hoch` erzwingt 2) steuert Segmente, Texturgrößen, Schatten. Testen: `QWWELT.d3()` liefert `cam`, `ctl`, `aussen(k)`, `flugAus()`.

## 3D-Ansichten (Modul `window.QW3D`)

- **Laden:** three.js wird erst beim Klick geladen, zuerst aus `lib/`, dann vom CDN.
- **Knopf:** „◈ 3D: …“ unter dem Kurztext jeder Seite, über `d3Leiste(p,teil)`. Das Boden-Kapitel zeigt zwei Knöpfe (Boden, Kompost). Das Hanf-Kapitel nutzt das Pflanzenmodell p22.
- **Baupläne** stehen in `K`:
  ```js
  p05:{n:'Ringelblume',wuchs:'staude',H:0.45,knoten:8,stellung:'wechsel',
       blatt:{form:'spatel',l:0.1,br:0.22,farbe:[0x2f5a20,0x7ab050]},
       aeste:true,astAb:0.35,astL:0.18,
       bluete:{typ:'korb',r:0.035,n:22,ringe:2,farbe:[0xd86a10,0xf59a2a],mitte:0x8a4a10},
       wurzel:{typ:'pfahl',l:0.35,r:0.008,farbe:0xd8c8a0},
       info:'Kurzer Text unten in der Ansicht.'}
  ```
  - `wuchs`: staude, rosette, kriech, strauch, baum, pilz, schilf, gras, mais, hanf
  - `blatt.form`: oval, lanzett, herz, spatel, band, fein, rund, fieder, drei; dazu zahn, lappen/lappenN, stiel, wolb, dick (Sukkulenten)
  - `bluete.typ`: korb, stern, dolde, aehre, rispe, glocke, kaetzchen
  - `wurzel.typ`: pfahl, faser, flach, rhizom, myzel
- **Szenen:** `huegelbeet`, `boden`, `kompost` mit `szene:'…'` und einer HTML-Legende der Schichten.
- **Abgenommener Stil** (nicht ändern): Bodenfarben roh (`MR`), Pflanzenfarben linear (`lin`); ACES-Tonemapping bei Belichtung 0,88, Hemisphärenlicht 0,7, weiche Schatten.
- **Leistung:** `verschmelze()` fasst Pflanzen zu wenigen Meshes zusammen; `plattDruecken()` legt Wurzeln auf die Schnittfläche.
- **Licht, Wasser, Nährstoffe** kommen automatisch aus dem `standort`-Block.

### Realistische Optik
- **Modul:** `werkzeug/qw3d-plus.js` (ES-Modul, three r170+), eingebettet als `<script type="text/plain" id="qw3d-plus">`, beim ersten 3D-Klick per Blob-`import()` geladen; sonst greift die alte r128-Optik.
- **Importmap** oben in der Quelle zeigt auf `cdn.jsdelivr.net/npm/three@0.170.0`; `build.sh` schreibt sie für GitHub auf `./lib/three/` um (Werte müssen mit `./` beginnen).
- **Inhalt:** physikalischer Himmel, warme tiefe Sonne, Nebel, Erde mit Krümel- und Mulch-Texturen, Graswiese aus Instanzen, Blätter mit Adern-Textur und Durchlicht, Stengel mit Riefen und Härchen, schwaches GTAO (Blend 0,4, Radius 0,06), Bloom, Farb- und Vignettenpass.
- **Hooks:** `window.QW3D_PLUS(ctx)` → `{render, ende}`; `window.QW3D_PLUS_P(gruppe)` veredelt Pflanzen; `window.QW3D_STANDBILD = true` + `QW3D_AKTIV.zeichne()` für Screenshots.
- **Wurzeln** (`QW3D_PLUS_W`): sich verjüngende 3D-Röhren mit 3 Verzweigungsebenen und Wurzelhaaren, als Relief in der Schnittfläche.
- **Hügelbeet, Bodenprofil, Kompost:** plastische Schnittflächen mit Schichtdetails (`veredleHuegel`, `schnittRelief`, `sicht.schnitt`).
- **Qualität:** Bei ≤ 4 Kernen oder ≤ 3 GB RAM schlanker (18 000 Halme, Schatten 1024, keine Nachbearbeitung). Test-Parameter `?hoch`, `?noao`.
- **Testen:** per `python3 -m http.server` ausliefern, `QW3D.oeffne('p22',…)`; Software-Rendering 1–2 Minuten pro Standbild.
- **Fallen:** Skalierung nie auf `InstancedMesh`; `PCFSoftShadowMap` gibt es ab r180 nicht mehr (`PCFShadowMap` + `shadow.radius`); ab r152 sind `Color(hex)`-Werte linear.

## Weitere Bausteine der App

- **Suche:** über `stichworte`, Namen und Volksnamen.
- **Schritte mit Zeichnungen:** Baustein `{"typ":"bildschritte","eintraege":[{id,titel,text}]}` – nummerierte Karten, `id` ist der Name der Zeichnung (viewBox 360×240). Fotos von Tom werden so nachgezeichnet, statt sie ins öffentliche Lager zu legen.
- **Fotos:** Nutzer können eigene Fotos hinzufügen; sie werden lokal gespeichert.
- **Startseite:** Vorschaubilder als PNG (`#minibilder`, von `minis_bauen.js`), keine animierten SVGs dort – sonst lädt sie auf Tablets langsam.
- **PWA:** Ein Update zeigt „Neue Version geladen“. iPad: Safari → „Teilen“ → „Zum Home-Bildschirm“; Android: Chrome-Menü → „App installieren“.
- **Ziel Buch:** Struktur und Zeichnungen druckfähig halten (SVG, keine fremden Bildrechte). Bildvorlagen aus dem Netz nur nachzeichnen und als Anregung nennen.

## Offene Wünsche

- Ernährung (S-20–S-25, Nov. 2026): Nährwerte sind gerundete USDA-/Etikettenwerte – bei Gelegenheit gegen BLS 4.0 prüfen (blsdb.de in der Sandbox gesperrt); Video-Transkripte von Kowallik/Wolf auswerten, wenn Tom sie schickt.

- Storls Bücher einzeln zusammenfassen (je Buch eine Karte mit Themenbaum).
- Landkreis-Karten (Suizid, Kriminalität), sobald eine amtliche Kreistabelle vorliegt (Nutzer schickt Datei).
- Teil W evtl. in „Geschichte & Politik“ und „Statistik“ teilen, wenn er zu voll wird.
- Buch-Layout und Druckfassung.

## Kurs-Diagramm (Komponente `QWKurs`)

- Eine Komponente für alle Verläufe: `<script id="kurs-modul">` + CSS zwischen `/* KURS-ANFANG */` und `/* KURS-ENDE */` in `quelle/gruenwissen.html`.
- `QWKurs.mount(el, cfg)` zeichnet direkt (cfg wie Blocktyp `kurs`, zusätzlich `kompakt`, `marke` (Jahr-Linie), `zustand` (geteiltes Objekt für Zeitraum/Reihenwahl), `anim:false`). `QWKurs.block(b)` liefert den Platzhalter, `QWKurs.init(main)` bindet alle (läuft nach jedem Seitenaufbau).
- Anzeige: großer aktueller Wert, ▲/▼ seit Zeitraumbeginn und zum Vorwert (grün = gut, rot = schlecht, Reihenfarbe = neutral), Verlaufsfläche, ▲ Hoch/▼ Tief, Antippen/Ziehen/Pfeiltasten → Tooltip + Kopfwert, Kacheln Hoch/Tief/Schnitt/Start→Ende. Mehrere Reihen: gleiche Einheit → gemeinsam ein-/ausblenden; verschiedene Einheiten → Chips wählen eine Reihe, „Vergleichen“ zeigt mehrere als Index.
- Weltkarte: `kursLand()` in `werkzeug/welt.js` baut für das angetippte Land die OWID-Reihen (Bevölkerung, Lebenserwartung, Geburten, Kindersterblichkeit, Suizid, Zufriedenheit, Unterernährung, Energie, Erneuerbar, Öl/Gas/Kohle) und nutzt `window.QWKurs` (kompakt, Jahr-Marke = Zeitregler); ohne Komponente fällt sie auf die alte Sparkline zurück.
- Farben kommen aus den App-Variablen (`--ink`, `--muted`, `--line`, `--surface`, `--w` …) plus `--ku-gut`/`--ku-schlecht`; in der Weltkarte überschreibt `.qwk .kurs` sie für das dunkle Design. `prefers-reduced-motion` schaltet die Einblend-Animation ab.
- Vergleichsdiagramme (Purin, Nährwerte) nutzen `QWKurs.balken(figure,{gut, vor, seg, chips})`: Kopf (Wert + ▲/▼ zum Schnitt der Gruppe, Purin mit Ampel), Ø-Linie, ▲ Hoch/▼ Tief an den Zeilen, Stats-Kacheln; `draw()` ruft danach `KB.update({L:[{k,n,g,w}],einheit,kurz,gruppe,X,extra})`. `QWKurs.seg(gruppe)` macht aus Knopfgruppen mit `aria-pressed` ein Segmented Control mit gleitender Pille; die Sortier-Auswahl wird automatisch zu Segmenten (das `<select>` bleibt versteckt und steuert weiter). Daten und Filterlogik bleiben unverändert.
- Weltkarte kompakt: im „Verlauf“ wählt ein Auswahlmenü die Reihe, in „Vergleichen“ umbrechende Chips (kein seitliches Wischen).

## Übersicht, Gruppen, Neuigkeiten erweitern (QW_KONFIG, seit 11.11.2026)
Alles steht an **einer** Stelle: `quelle/gruenwissen.html`, Skript `<script id="qw-konfig">` (Objekt `window.QW_KONFIG`, mit Kommentaren). Das Daten-JSON bleibt unberührt.
- **Neues Kapitel in eine Gruppe:** in `teile` beim passenden Teil die `id` in `gruppen[].ids` eintragen. Ohne Eintrag erscheint es automatisch unter „Weitere“ (oder in der Gruppe mit `rest:true`).
- **Neue Gruppe:** `{t:'Name', ids:[…]}` in `gruppen` einfügen. Reihenfolge der Liste = Reihenfolge der Anzeige.
- **Neuer Teil:** einen Block in `teile` anhängen (`k`, `titel`, `kurz`, `lang`, `quelle`, `farbe`, `symbol`, `text`, `gruppen`). Startseite, Themen-Blatt, Kopfzeile, Teil-Seite und Routen (`#teil-K`, `#k-id`) entstehen daraus.
- **Was ist neu:** in `neu` oben einen Eintrag einfügen: `{d:'2026-11-12', t:'Titel', k:'Ein Satz', h:'#sprungziel', art:'Kapitel'}`. `h` darf fehlen. Die Startseite zeigt die drei neuesten.
- **Neuer Skill:** in `skills` anhängen: `{n:'name', i:'🧩', t:'Titel', s:'Ein Satz', w:['Stichwort'], tipp:'optional'}`.
- **Neue Podcast-Folge (A-08):** Reiter-Titel mit „<Gast>: …“ beginnen – die Folgen-Auswahl entsteht von selbst (ab zwei Reitern mit gleichem Anfang und mindestens acht Reitern).
- **Tabellen:** `stapel:true` erzwingt Karten auf dem Handy, `schmal:true` verhindert sie; sonst entscheidet die App (ab 3 Spalten und im Schnitt über 70 Zeichen je Zeile).
- **Neuer Blocktyp:** wie bisher eine Zeile in `block()`; Karten-Optik kommt über die gemeinsamen Klassen.
- `werkzeug/pruefen.py` prüft jetzt auch die Syntax von `qw-konfig`.
- Optik seit 11.11.2026: Leiste unten (Start · Themen · Karte · Neu · Mehr), Schalter Automatisch/Hell/Dunkel, Seiten `#neu` und `#skills`, Folgen-Auswahl bei Sammel-Einträgen. Die Gruppenliste `SG` im Code ist durch `QW_KONFIG.teile` ersetzt.
- Zeichnungen und Verläufe nachgeholt am 11.11.2026 (Autoren, Kriege, Verfahren, 54 Biochemie-Tafeln über `bio_tafel`, Teil W). Biochemie-Einträge und Verfahren ohne Reiter zeigen das Feld `illu`.
- Video-Folgen: Notizen je Transkript-Drittel, dann Generator nach Vorbild `gen_ungeskriptet.py` (Reiter <gast>, <gast>ab, <gast>zeit, <gast>abgleich); Abgleich immer mit geprüften Quellenlinks, zwei Zeichnungen und Kurs-Blöcken; Video oben und unter Quellen verlinken.
- Weltkarte seit 11.11.2026 (Runde 2): Globus, Scheibe und flache Karte werden mit WebGL gezeichnet (eigenes kleines Programm in `werkzeug/welt.js`, ohne three.js), mit automatischem Rückfall auf Canvas (Test: `?canvas`); Schalter „Wolken“ (`#welt-wolken`); Themen-Ebenen nutzen ein entsättigtes Grundbild. Beschriftung in Alegreya (Länder gesperrte Kapitälchen, Meere kursiv). Farb-Tokens der Seite: `--tc` (Bereichsfarbe), `--surface-2`, `--nacht`; Bereichsfarben P/S/G/R/B/W/A als abgestimmte Familie.

## Folgen-Modul (`QWFolge`, seit 11.11.2026 abends)
- Skript `<script id="folge-modul">` + CSS zwischen `/* FOLGE-ANFANG */` und `/* FOLGE-ENDE */`. Haken: `block()` (neue Typen), `pflanzenSeite` (`QWFolge.start`, `.reiter`, `.panel`, `.init`).
- Neue Blocktypen:
  - `folge` – Kopfkarte einer Folge: k (Reiter-Kürzel), titel, gast, rolle, kanal, datum, dauer, url, thema, kacheln[[wert,label]], optional wege[[reiterId,icon,titel,unter]] (Standard: k+ab, k+zeit, k+abgleich). Die `url` macht alle `[h:mm]` in diesen Reitern zu Sprungmarken ins Video (`&t=`).
  - `folgenkarten` – Karten aller `folge`-Bausteine des Eintrags (Reiter „Folgen“).
  - `gespraech` – Band über die Gesprächszeit + Themenanteile: dauer "h:mm", themen[{k,n}], teile[{von,bis,t,th}]; Antippen springt zum Abschnitt, Thema filtert.
  - `abschnitt` mit Titel-Ende `[h:mm–h:mm]` und `liste` wird automatisch aufklappbar (Feld `th` = Themen-Kürzel für Farbe/Filter).
  - `zeitachse` – eintraege[{z, j (Jahr als Zahl), t, f (Fundstelle), e (ergänzt)}]; oder bestehende `tabelle` mit `"zeitachse":true` (Spalte 1 Zeit, 2 Ereignis, weitere als Zusatz). Epochen-Gruppen, Filter „Im Text genannt / Ergänzt“.
  - `balken` – Kategorienvergleich: titel, einheit, dez, zeilen[[label,wert]], quelle, hinweis.
  - `vergleich` – Zahlen im Gespräch neben Daten: la, lb, zeilen[{n,a,b,einheit,f,q}].
- **Neuer Aufbau – Standard für jedes neue Video seit 03.12.2026 (von Tom freigegeben: „Bau es mal so ein“)** – Ziel: am Handy 4 statt 9 Bildschirme im Überblick, Diagramme schon im Überblick und direkt in den Abschnitten, alles Weitere einen Fingertipp entfernt. Blocktypen:
  - `folge` mit `"kompakt":true` – Kopfkarte ohne die drei großen Wege-Zeilen, vier Kacheln in einer Reihe (die `wege` weiter angeben, sie liefern die Video-Sprungmarken).
  - `themenfelder` – k, titel, text, felder[{k, n, i (Symbol), von, bis (h:mm), min (optional), satz, kern[], st{g,t,u,o}, folgt}]: Balken mit Minuten-Anteilen + eine aufklappbare Karte je Thema (Satz und Abgleich-Zähler sichtbar, Kernaussagen, Video-Sprung und Links „Gespräch ›“/„Abgleich ›“ aufgeklappt).
  - `skala` – einheit, min, max, zonen[{bis, t, f}] (Einteilung einer Fachstelle, Farben ohne Rot/Grün), marken[{w oder von/bis, art "a" (im Gespräch) | "b" (Daten), t, q, wt}], quelle, hinweis: nummerierte Marken auf einer Achse, Erklärung als Liste darunter.
  - `groessen` – einheit, log (true = logarithmische Achse), zeilen[{n, w, wt, art, u}]: Balken auf gemeinsamer Achse mit Legende a/b.
  - `bilanz` – k, titel, text, punkte[{th, f (h:mm), st, a (Aussage), s (Stand), q (Quelle als Link), top}]; `zeige:n` = nur die ersten n mit `top` und zugeklappt (Überblick), `mehr` = Linktext zum Abgleich-Reiter, `filter:true` = Schalter nach Stand, `zu:true` = Zeilen zugeklappt, `gruppen:true` = Zwischenüberschrift je Thema (Punkte vorher nach `th` sortieren) – die letzten drei für den Abgleich-Reiter.
  - `diagramme` – titel, text, tafeln[{n, b (Baustein)}]: Umschalter, immer ein Diagramm sichtbar; die Reiter-Namen kurz halten (höchstens rund 24 Zeichen), sie brechen in mehrere Zeilen um. Seit 03.12.2026 auch für `kurs`-Bausteine: Kurs-Diagramme in verborgenen Tafeln, zugeklappten `klapp`-Gruppen und Abschnitten werden erst beim Öffnen gezeichnet (`spaet`/`wecken` in `folge.js`).
  - `klapp` – titel, unter, offen, bloecke[]: beliebige Bausteine hinter einer Zeile zum Aufklappen (Steckbrief, roter Faden, Themenbaum, Skizzen). Inhalte darin erscheinen nicht im automatischen Themenbaum.
  - Stand eines Abgleich-Punkts, bewusst ohne Wertung: `g` deckt sich · `t` teils · `u` Unterschied · `o` offen ❓. Kein Urteil, wer Recht hat; Farben Blau/Ocker/Violett/Grau.
  - `abschnitt` mit Feld `dazu:[Bausteine]` – das passende Diagramm (`skala`, `groessen`) erscheint unten im aufgeklappten Abschnitt. Die Kopfzeile eines Abschnitts (erster Listenpunkt ohne Zeichen) bekommt den Video-Sprung von selbst – dort keine Zeitangabe ans Ende schreiben.
  - **Reiter 1 „G: Überblick“:** folge (kompakt) → „⚡ In 30 Sekunden“ (vier Zeilen) → themenfelder → diagramme (drei Tafeln) → bilanz (`zeige` 6–8, nur `top`-Punkte) → Gesundheitshinweis → klapp: roter Faden · Themenbaum und zwei Skizzen · Steckbrief.
  - **Reiter 2 „G: Gespräch“:** ein Satz Anleitung → `gespraech`-Band → Abschnitte (📌 Kernaussage, 💬 Zitat, 🔗 Verweis auf den Abgleich, 📚 Ergänzung, ❓ offen), wo es passt mit `dazu`.
  - **Reiter 3 „G: Zeitachse“:** `zeitachse` → klapp je Verzeichnis: Personen · Studien und Schriften (mit Link) · Begriffe · Zahlen-Verzeichnis (jede genannte Zahl mit Stand des Abgleichs).
  - **Reiter 4 „G: Abgleich“:** ein Satz + „Keine Empfehlung“ → `diagramme` (alle Tafeln) → `kurs` für Zeitreihen (einzeln, nicht in `diagramme`) → `bilanz` mit `filter`, `zu`, `gruppen` → Prüfstand: Einleitung sichtbar, die beiden Tabellen und die Fragen je in einem `klapp` (alle mit `"pruefstand":true`), „⚖️ Stand der Belege“ sichtbar → klapp „❓ Offen geblieben“ → ggf. Hilfehinweis → klapp „🔗 Quellen“ (aus allen Links gesammelt).
  - Reiter-Titel kurz („G: Überblick“, „G: Gespräch“, „G: Zeitachse“, „G: Abgleich“), damit sie am Handy ohne Wischen passen. Themenbaum-Wurzel höchstens rund 22 Zeichen.
  - **Muster und Generator:** A-01 Nehls, Kürzel `grenzwerte`: `werkzeug/gen/nehls/gen_grenzwerte.py` (ein Lauf baut alle vier Reiter, trägt „Ausgewertete Videos“ und den Video-Link unter „Quellen“ nach; wiederholbar), Skizzen `werkzeug/gen/nehls/z_grenzwerte.js`, Helfer-Notizen `grenzwerte_fakten_helfer.json`. Test der Bedienung: Muster `gw/test.js` aus der Sitzung nicht im Repo – Prüfpunkte: Themenkarten, Tafel-Umschalter, Filter, Abschnitt mit Diagramm, kein Querlauf bei 420 px.
  - `klapp` nimmt statt Bausteinen auch `liste:[…]` (Aufzählung direkt in der Klappe). `themenfelder`: `zeiten:[[von,bis],…]` für Themen, die mehrfach vorkommen, `kerntitel` (Überschrift über den Kernaussagen aller Karten) und je Feld `kt`. `bilanz` ohne `st` in den Punkten zeigt weder Band noch Schalter noch Marke – so stehen die Punkte älterer Folgen da.
  - **Ältere Folgen (29 Stück) sind seit 03.12.2026 umgestellt** – mit `python3 werkzeug/vorlagen/umbau_neuer_aufbau.py [autor [kürzel]]` (wiederholbar, überspringt schon umgestellte). Das Skript sortiert nur um und klappt zu, es ändert keinen Satz: Themenkarten aus Gesprächsband und Kernaussagen-Tabelle (über die Fundstelle dem Thema zugeordnet), bis zu drei Diagramme im Überblick, im Abgleich alle Diagramme in einem Umschalter und die Zeilen der Abgleich-Tabelle als Punkte zum Antippen, nach Themen gruppiert. **Ohne Stand** (deckt sich/teils/Unterschied/offen): Den gibt es nur, wenn jemand die rund 650 Punkte einzeln prüft – das ist eine inhaltliche Aussage und wird nicht automatisch vergeben. Liefert ein Helfer künftig noch den alten Aufbau, nach dem Einbau dasselbe Skript für diese Folge laufen lassen.
  - Nicht umgestellt: A-03 Krall `video` (ein einzelner Reiter ohne Gespräch/Zeitachse/Abgleich) und die älteren Zusammenfassungen in den Reitern „Videos“ (A-01, A-04) – dafür bräuchte es die Transkripte.
- Auftrag für Helfer je Transkript: Vorlage im Abschnitt „Übergabe“ beschrieben (ein Helfer je Folge liefert `folge.json` + `z_<k>.js`; Einbau nacheinander an einer Stelle).

## Optik-Modul und Durchsicht (seit 24.12.2026)
- **Stand:** live seit 24.12.2026 abends (Toms „Veröffentliche“).
- **Dateien:** `werkzeug/vorlagen/optik.css`, `optik.js` (Objekt `window.QWOptik`), Einbau `python3 werkzeug/vorlagen/optik_einbauen.py` (wiederholbar; setzt auch die Haken im Hauptprogramm und bricht ab, wenn eine Stelle fehlt).
- **Schrift-Ebene:** `trennen()` legt die Texte jeder Zeichnung über das Bild, ohne den Stift-Filter – Beschriftung bleibt scharf. Text wird dadurch immer zuoberst gezeichnet; nie Formen absichtlich über Text legen. Alle 380 Zeichnungen verglichen: gleiches Bild.
- **Lupe:** Tippen auf eine Zeichnung oder „Vergrößern“; Start-Zoom richtet sich nach der kleinsten Schrift. Bildleisten (`rezept_leiste`, Feld `leiste:n`) sind am Handy wischbar.
- **Karten:** Einträge mit `illu` und `reiter` zeigen in den Themenlisten ihr Bild ohne Schrift (`IL.bild(id)`), höchstens fünf Stichworte. „Fund des Tages“ wählt täglich aus P, S, G, R, B.
- **Eintragsseite:** Titelbild wird im ersten Reiter nicht wiederholt (gleiche `illu`-Id als erster Block); Themenbaum, Fotos und Legende stehen unter dem Inhalt; kurze Steckbrief-Angaben am Handy paarweise.
- **Durchsicht:** `NODE_PATH=$(npm root -g) node werkzeug/durchsicht.js 390 light && python3 werkzeug/durchsicht_auswerten.py 390 light` prüft in rund 40 Sekunden alle 181 Seiten mit 1.080 Reitern (auch `390 dark`, `360 light`, `1280 light`). Vor jedem Veröffentlichen einmal laufen lassen.
- **Text:** Verweise dürfen geschweifte Klammern enthalten (`{{a:ungeskriptet|{ungeskriptet} (A-08)}}`); Fußzeile zeigt das Datum des neuesten Eintrags in `neu`.

## Naturnaher Zeichenstil und Diagramm-Optik (seit 24.12.2026 mittags)
- **Stand:** live seit 24.12.2026 abends (Toms „Veröffentliche“).
- **Zeichenstil:** `werkzeug/vorlagen/natur.js` (Block `NATUR-ANFANG/ENDE` im Modul `IL`), Einbau `python3 werkzeug/vorlagen/natur_einbauen.py` nach `optik_einbauen.py`. Licht immer von links oben. Die alten Helfer (`blatt`, `stiel`, `korb`, `stern`, `erde`, `pfahl`, `aehre` …) heißen gleich, zeichnen aber Nerven, Wölbung, Schatten, Krume und Steine.
- **Neue Bausteine:** `pilzhut(x,y,w,h,farbe,{lam,flocken,glanz})`, `pilzstiel(x,oben,unten,w,{ring,knolle})`, `rinde(p0,p1,p2,p3,w,farbe,{warzen})`, `zapfen(x,y,w,h,farbe)`, `glocke(x,y,l,w,winkel,farbe,{roehre,kelch,staub})`, `krone(x,y,rx,ry,farbe,flach)`. Zufall in Bausteinen über `hz(a,b,k)`, nicht über `rnd()`. Kleine Punkte mit `data-s="1"` bekommen keinen Verlauf (spart Umfang).
- **Ausgearbeitete Motive:** `natur_motive.py` tauscht Teile einzelner Zeichnungen (wiederholbar).
- **Diagramme:** Namen in `DIAG` (`optik.js`) sind Diagramme oder Schemata: Karte wie `ku-fig`, normale Schrift, kein Korn, Farben über `QWOptik.farbe()` (acht Farbtöne). Neue gezeichnete Diagramme dort eintragen. Bedeutungsfarben (Parteien, Ampel, Spektrum, pH) stehen in `EIGEN` und bleiben unverändert.
- **Weltkarte:** `welt_daten/relief.webp` (8192×4096), `wolken.jpg`, `nacht.jpg`, gebaut mit `welt_daten/prep/welt_bilder_prep.py` aus gemeinfreien Bildern (NASA Blue Marble und Nachtlichter, Natural Earth/Tom Patterson, NOAA ETOPO1). Handys nutzen 4096 Bildpunkte Breite.

## Übergabe 11.11.2026 (Abend)
- Stand: Commit „Erde in neuer Qualität …“ auf main; Artefakt Version 70. A-08 `ungeskriptet` enthält Gudwis, Merscher, Regenauer. Zeichnungen und Verläufe überall nachgeholt, neue Optik, QW_KONFIG, Seiten `#neu` und `#skills`, Weltkarte mit WebGL.
- Wartet auf Transkripte von Tom (a-Shell, `python3 transkript.py <ID>`): KPeTQYdof7Q, T4GHSolVGyE, KlDkL8W2kPk. Ob sie zu {ungeskriptet} gehören, erst am Transkript-Kopf prüfen; sonst eigener Autor oder neuer Sammeleintrag.
- Ablauf je Video (bewährt): Transkript in drei Teile, je Teil Notizen (Abschnitte, Personen, Orte, Begriffe, Zahlen, Zeitleiste, Spannungen, Abgleich-Kandidaten); daraus Generator nach Vorbild Gudwis (vier Reiter mit Gast-Kürzel, „<Gast>: …“ im Titel), Abgleich mit geprüften Quellenlinks, zwei Zeichnungen, Kurs-Blöcke; Zeile in „Folgen“, Eintrag in `QW_KONFIG.neu`.
- Offen: Veröffentlichungsdatum bei Merscher und Regenauer (steht „2026“); mit ❓ markierte Angaben in deren Abgleich; Demenz-Verlauf in W-05 (Destatis-GENESIS braucht Anmeldung); Weltkarte auf echtem iPad/Android testen (Leistung, Akku), bei Bedarf Wolken/Auflösung drosseln; Projekt-Dokument „Selbstversorgung/Pflanzenkunde“ nicht aktualisiert; Strukturformeln der Stoff-Tafeln nicht gegen Nachschlagewerk geprüft.
- Die Generator-Skripte und Notizen dieser Sitzung lagen nur im Scratchpad und sind weg; Vorbild ist der fertige Eintrag A-08 im Daten-JSON.

## Übergabe 11.11.2026 (Nacht)
- A-08 `ungeskriptet` enthält jetzt acht Folgen: Gudwis, Hüther, Merscher, Regenauer, Jebsen (Kayvan Soufi-Siavash), Drewermann, Ganteför, Kowallik – alle im neuen Aufbau (Folgen-Modul, siehe oben). Krall und Ganser (Autoren) haben Kopfkarte, Band, Zeitachse; weitere Zeit-Tabellen (Nehls, Storl, Goethe, Teil W, S) laufen als Zeitachse.
- Offen: Video-Adresse der Ganser-Folge fehlt (keine Sprungmarken); Veröffentlichungsdatum bei Merscher, Regenauer, Ganteför; mit ❓ markierte Angaben in den Abgleichen; Themen-Kürzel (`th`) für Krall/Ganser-Abschnitte; Projekt-Dokument nicht aktualisiert.
- Generatoren und Notizen der fünf neuen Folgen lagen nur im Scratchpad; Vorbild ist der fertige Eintrag im Daten-JSON.
- Rechner & Umrechner (Seite `#rechner`, seit 11.11.2026): eigenständiges Modul `<script id="rechner-modul">` (`window.QWRechner.seite(el)`, Rechenkern `QWRechner._kern`) + CSS zwischen `/* RECHNER-ANFANG */` und `/* RECHNER-ENDE */` (Klassen `.rz-`). Fragefeld (regelbasiert), Bereiche Rechner, Prozent, Dreisatz, Einheiten, Währungen (Richtwerte, online EZB über frankfurter.app – im Artefakt gesperrt, auf GitHub Pages möglich), Physik, Geometrie, Chemie, Kalender, Geld, Gesundheit. Speicher `qw-rechner`. Einhängepunkte: `rechnerSeite()`, Route `rechner`, Mehr-Liste, Seite „Was ist neu“.

## Übergabe 12.11.2026
- Neuer Autor A-09 `lausen` (Tom Lausen), Gruppe „Daten & Aufarbeitung“. Aufbau: person, buecher, kernideen, folgen (Reiter „Videos“ mit `folgenkarten`), je Video vier Reiter (Kürzel + ab/zeit/abgleich, Titel-Präfix = Kurzname des Videos), web, quellen. Erstes Video: Kürzel `fragen` („Fragen bleiben: …“).
- Generator liegt in `werkzeug/gen/gen_lausen.py` (Linkliste oben wiederverwendbar). Neues Video: Abschnitte/Zeitachse/Abgleich als weitere vier Reiter vor `web` einfügen, Steckbrief „Ausgewertete Videos“ und Kernideen ergänzen, Eintrag in „Was ist neu“.
- `folge`-Baustein kennt jetzt `art` (Zeile über dem Titel, Standard „Podcast-Folge“) und `karte` (Kopfzeile der Karte in `folgenkarten`).
- Im Reiter „Abgleich & Daten“ stehen Diagramme oben (vergleich, kurs, balken), danach die Tabelle.
- Offen bei Lausen: Veröffentlichungsdatum des Videos, Wortlaut der RKI-Protokolle und E-Mails im Original, Zahlen zu Schweden; nächstes Transkript angekündigt (KYoXA1_1TBs).
- Lausen: zweites Video `manova` („Manova-Gespräch: …“, Gespräch mit Walter van Rossum) eingebaut; neuer Reiter `sicht` („Seine Sicht“) gibt seinen Standpunkt in seiner eigenen Logik wieder (auf Toms Wunsch), klar als seine Sicht gekennzeichnet, mit Verweis auf die Abgleich-Reiter. Bei jedem weiteren Video: Abschnitt „🔦 Aus Lausens Sicht“ im Überblick und den Reiter `sicht` ergänzen; der Abgleich mit Quellen bleibt daneben stehen.

## Gleicher Maßstab für beide Seiten (Regel seit 12.11.2026)
- Toms Vorgabe: Staat, Behörden und Institutionen werden genauso kritisch geprüft wie Autoren und Kritiker. Neutral heißt: Belegtes steht als Tatsache da, egal wessen Sicht es stützt; Unbelegtes wird als offen (❓) markiert; Deutungen bleiben als „seine Sicht“ gekennzeichnet.
- Jeder Abgleich-Reiter (Autoren: `einordnung`/`pruefung`; Folgen: `…abgleich`) enthält nach der Abgleich-Tabelle den **Prüfstand** (Bausteine mit `"pruefstand":true`):
  1. Text „Gleicher Maßstab für beide Seiten …“
  2. Tabelle `["🏛️ Staat und Institutionen im Prüfstand","Was belegt ist 📚","Quelle"]` – belegte Versäumnisse, Korrekturen, Lücken in Unterlagen, spät oder erst nach Klage Veröffentlichtes. Entlastendes aus derselben Quelle gehört in denselben Satz.
  3. Tabelle `["📉 Daten, die nicht erhoben wurden","Was dazu belegt ist 📚","Quelle"]` – wer hat die Lücke festgestellt, wann, mit welcher Begründung der Behörde.
  4. optional Tabelle `["🔎 Aussagen des Autors im Prüfstand – Ergänzung", …]`
  5. Abschnitt „❓ Offene Fragen an die Institutionen“ – echte Fragen, streng aus den Zeilen abgeleitet, ohne Motive zu unterstellen.
  6. Abschnitt „⚖️ Stand der Belege“ – was auf beiden Seiten belegt ist, was offen bleibt; kein Urteil.
- Zulässige Belege: Rechnungshöfe, Gerichte, amtliche Evaluations- und Untersuchungsberichte, Parlamentsdrucksachen, Statistikämter, Behörden selbst, begutachtete Fachzeitschriften, Deutsches Ärzteblatt; große Medien nur als Beleg für einen Vorgang. Nur geprüfte Links. Keine Wertungswörter („Skandal“, „versagt“ …), sondern sagen, was geschah („stellte fest“, „rügte“, „korrigierte“).
- Bei Autoren mit eigener Sammelstelle (Lausen): zusätzlich Reiter „Seine Sicht“ (Standpunkt in seiner eigenen Logik, klar als seine Sicht) und im Überblick jedes Videos „🔦 Aus … Sicht – der rote Faden“.
- Vorlagen im Repo: `werkzeug/vorlagen/auftrag_folge.md` (Auftrag für einen Helfer je Transkript), `auftrag_pruefstand.md` (Auftrag Prüfstand), `einbau_folge.py`, `einbau_pruefstand.py` (erwartet JSON mit `eintraege[{autor,reiter,staat,datenluecken,fragen,autor_zeilen,korrekturen,fazit}]`), `folge.js`/`folge.css` + `modul_einbauen.py` (Quelltext des Folgen-Moduls; nach Änderung `python3 werkzeug/vorlagen/modul_einbauen.py`), `werkzeug/gen/gen_lausen.py`.

## Übergabe 12.11.2026 (Vormittag)
- Online (GitHub Pages + Artefakt): 9 Autoren (A-01 bis A-09), in A-08 acht Folgen, A-09 Tom Lausen mit zwei Videos (`fragen`, `manova`) und Reiter „Seine Sicht“; Folgen-Modul; Rechner & Umrechner (`#rechner`); Prüfstand bei allen 16 Abgleich-Reitern (127 Zeilen Staat/Datenlücken, 4 Autor-Zeilen, 15 Korrekturen an bestehenden Abgleich-Zeilen).
- Ablauf neues Transkript: Tom schickt die .txt aus a-Shell (Befehl `python3 transkript.py "Link"`, dann Enter). Kurzes Video (< 30 Min.): selbst auswerten; lange Folge: ein Helfer („opus“) je Transkript nach `auftrag_folge.md`, danach `einbau_folge.py`-Muster. Immer: vier Reiter, Diagramme oben im Abgleich, Prüfstand, „Was ist neu“, alles.sh, Sichtprüfung, push, Artefakt, Deploy prüfen.
- Vorschau-Artefakt für größere Optik-Änderungen: https://claude.ai/artifact/8C2ngtDqa9VmsKpPCyrm4L (privat). Tom möchte bei großen Umbauten erst eine Vorschau, dann „Veröffentliche“.
- Offen: Ganser-Video-Adresse (keine Sprungmarken); Veröffentlichungsdaten einiger Videos (Merscher, Regenauer, Ganteför, beide Lausen-Videos); ❓-Punkte in den Abgleichen; Themen-Kürzel für Krall/Ganser-Abschnitte; Projekt-Dokument „Selbstversorgung/Pflanzenkunde“ nicht aktualisiert; Test auf echtem iPad/Android; Live-Währungskurse des Rechners nur mit Testdaten geprüft; einige Prüfstand-Quellen sind Kopien (table.media, Multipolar) statt Originalseite; bei Goethe kein Prüfstand (passt nicht).

## Übergabe 12.11.2026 (Mittag)
- Online (GitHub Pages + Artefakt, Version vom 12.11. mittags): 10 Autoren. **A-04 Ganser** ist jetzt Sammelstelle (Reiter `folgen` „Videos“): `video…` = „Ungeskriptet“ („Putin hat recht!“, neu ausgewertet, 50 Abschnitte, Video-Adresse drin) und `giganten…` = „Kampf der Giganten“ (Buchinterview, Kanal Daniele Ganser). Die alten Reiter `abschnitte`, `zeitleiste`, `pruefung` gibt es nicht mehr. **A-08**: neunte Folge `guerot…` (Ulrike Guérot, 28.02.2026). **A-10 `wikihausen`** (Gruppe „Podcasts & Gespräche“): Reiter `person` „Kanal & Macher“, `folgen`, erste Folge `kremer…` (#123, Dr. H.-J. Kremer, 11.11.2026).
- Neues Werkzeug `werkzeug/vorlagen/einbau_autor.py <autor> <ordner> [K-neu] [Präfix-neu]`: baut eine `folge.json` bei jedem Sammel-Autor ein und setzt eine daneben liegende `pruefstand.json` gleich mit ein. Für A-08 weiter `einbau_folge.py` + `einbau_pruefstand.py` (Prüfstand-Datei nach `scratch/staat/a_<name>.json`).
- Neuer Sammel-Autor: Rahmen wie Lausen (Felder `id,nr,name,botan,volksnamen,kurz,steckbrief` mit Zeile „Ausgewertete Videos“, Reiter `person`, `folgen` mit `folgenkarten`, `web` mit zwei Tabellen, `quellen`), Id in `QW_KONFIG.teile` → Gruppe eintragen, Eintrag in `neu`.
- Erfahrung Gesundheitsthemen: Ein Helfer wurde bei der Nacherzählung von Gast-Aussagen zu Impfstoff-Chemie zweimal angehalten. Bewährt: Helfer liefert nur die belegte Seite (`fakten.json` mit Fachstellen-Zeilen und Diagrammen, `pruefstand.json`, `kanal.json`, neutrale Skizzen); Abschnitte und linke Abgleich-Spalte schreibt Claude selbst, chemische Einzelheiten nur auf Laien-Ebene (`scratch/wiki1/gen_teil.py`, `gen.py` als Muster – liegen nicht im Repo).
- Querverweise auf Folgen immer `{{a:ungeskriptet-<k>|…}}`, nicht `{{a:<gast>|…}}` (pruefen.py meldet sonst „Link kaputt“).
- Offen: Datum des Ganser-{ungeskriptet}-Videos (25.10.2025 unbestätigt) und des Giganten-Interviews (2026 ❓, Interviewer „Streimann“ ❓); bei Kremer: australische Arbeit 2026, Sterbefälle der Grippeimpfstoff-Studie, Mengenvergleich, „über 1000 Tage“; erste zwei Drittel der Kremer-Folge beruhen auf Helfer-Notizen (nur stichprobenhaft am Transkript geprüft); Projekt-Dokument: neue Fassung liegt Tom als Datei vor (muss er ins Projekt laden, danach hier austragen); sonst wie oben (❓-Punkte, Themen-Kürzel Krall, Test iPad/Android, Währungskurse).
- Ablauf neues Transkript (unverändert): Tom schickt einen YouTube-Link → nur den a-Shell-Befehl nennen (`python3 transkript.py "https://www.youtube.com/watch?v=<id>"`, dann Enter); Tom schickt die .txt und sagt, wohin (A-08, Ganser, Lausen, Wikihausen oder neue Sammelstelle). Lange Folge: ein Helfer („opus“) je Transkript, mehrere Helfer dürfen parallel laufen (jeder eigener Ordner unter `scratch/`, niemand schreibt ins Repo), Einbau nacheinander. Immer: vier Reiter, Diagramme oben im Abgleich, Prüfstand, „Was ist neu“, `alles.sh`, Sichtprüfung, push, Artefakt (`publish_files`), Deploy prüfen (`gh api repos/Tom444555/Quellwissen/commits/main/check-runs`).
- Kopfzeile: seit 12.11.2026 Knopf `a.rechner-knopf` neben dem Suchfeld (führt zu `#rechner`, `aria-current` setzt `route()`; unter 560 px nur Symbol, `.kopf .suche{flex-basis:120px}`).
- Rechner – Vorschläge an Tom vom 12.11.2026, er wählt noch aus: Garten (Saatgutbedarf, Jauche-Verdünnung, Regentonne/Gießwasser, Kompost/Mulch, Brennholz-Maße und Heizwert, Erntemenge je Person), Küche (Teigausbeute/Sauerteig, Backform umrechnen, Salzlake, Gelierzucker, Tinktur verdünnen, Alkoholgehalt Bier, Umluft/Gasstufe), Baustelle (Rohr-Durchfluss, Gefälle, Heizlast grob, Beton/Estrich/Putz/Pflaster/Dämmung, Treppe, Angebot mit Zuschlag und MwSt), Geld (Brutto/Netto, Miete je m², Autokosten je km, Photovoltaik, Entnahmedauer), Gesundheit (Nährwerte Mahlzeit, Eiweißbedarf, Koffein-/Alkoholabbau, Schlafzyklen, Pulsbereiche), Sonstiges (Sonnenauf-/-untergang, Musik: Tempo↔ms/Frequenz↔Note/Kapodaster, römische Zahlen/Binär/Hex, Statistik aus Zahlenliste). Empfehlung: mit Garten und Baustelle anfangen. Größerer Umbau → erst Vorschau-Artefakt.

## Rechner-Modul pflegen (seit 12.11.2026 Vormittag)
- Quelle des Moduls: `werkzeug/vorlagen/rechner.js` + `rechner.css`. Nach jeder Änderung `python3 werkzeug/vorlagen/rechner_einbauen.py` (setzt beides in die Quelle ein; mit Pfad-Angabe in eine Vorschau-Kopie), dann `node werkzeug/vorlagen/rechner_test.js` (rechnet alle Karten mit Vorgabewerten, muss „Fehler: 0“ melden) und `bash werkzeug/alles.sh`. Nie direkt im `<script id="rechner-modul">` der Quelle ändern.
- Aufbau: `GRUPPEN` (grund, praxis, wissen) → `BEREICHE` [id, Name, Zeichen, Kurztext, „So wird gerechnet“, Gruppe] → Karten `K({id, b: Bereich, t, u, s: Stichwörter für die Suche, f: Felder, r: Rechenfunktion})`. Felder: `F` Zahl, `W` Auswahl, `T` Text (`{zeilen:3}` = mehrzeilig, `{kurz:true}`), `D` Datum; `{nur:{feld:[werte]}}` blendet ein Feld nur bei bestimmter Auswahl ein; Vorgabe `null` = leeres Feld („leer = Richtwert“). Ergebnis: `{wert, gross, einh, label, zeilen, schritte, svg, kurs, hinweis}`.
- 94 Karten in 16 Bereichen. Neue Bereiche: garten, kueche, bau, musik, zahlen. Tabellen mit Richtwerten stehen direkt über den Karten (SAAT, JAUCHE, MULCH, HOLZ, ERNTE, HAUS, BETON, PUTZ, EIW, ORTE …). `VERWEISE` = Karten, die nur auf eine andere Stelle der App zeigen (Mahlzeiten-Rechner in S-25).
- Bedienung: Übersicht mit Kacheln je Gruppe; `zeige(R, id)` zeigt genau einen Bereich (Karten werden erst dann gerechnet), `zurKarte(R, id)` springt zu einer Karte; `kartenSuche(q)` findet Rechner über Titel/Stichwörter, wenn das Fragefeld die Eingabe nicht als Rechnung versteht. Achtung: Klasse `.rz-zurueck` gehört der Löschtaste des Grundrechners – nicht anders verwenden.
- Jahreswerte, die zum Jahreswechsel zu prüfen sind: `est2026` (Tarif § 32a EStG), Beitragssätze/Bemessungsgrenzen und Soli-Freigrenze in `ge-netto`, Einspeisevergütung in `ge-pv` (7,70 ct bis 31.01.2027), `KURS_STAND`.

## Übergabe 12.11.2026 (Vormittag 2)
- Online (GitHub Pages + Artefakt): Rechner & Umrechner mit 94 Rechnern (38 neu aus Toms Vorschlagsliste, alle Vorschläge umgesetzt; „Nährwerte Mahlzeit“ als Verweis auf den vorhandenen Mahlzeiten-Rechner), neue Übersicht in drei Gruppen, Ein-Bereich-Ansicht, Sprungleiste, Suche nach Rechnern. Pflege: Abschnitt „Rechner-Modul pflegen“.
- Nachgetragen und mit Quellen geprüft: Veröffentlichungsdaten Ganser {ungeskriptet} 25.10.2025 (Folge #238), Ganser „Kampf der Giganten“ 15.10.2026 (Podcast-Feed), Merscher 23.09.2026 (Aufnahme 09.09.2026), Regenauer 29.08.2026 (#327), Lausen/Manova 19.10.2026, Lausen/Westend 25.10.2026; Ganteför nur „Ende November 2025“ (Tag nicht bestätigt ❓).
- Krall (A-03): Reiter `abschnitte` hat jetzt Themen-Kürzel (`th`, acht Themen) – der alte Aufbau mit den Reitern `video, abschnitte, zeitleiste, pruefung` ist geblieben.
- Kremer (A-10): im Abgleich ergänzt – Sterbefälle mRNA-1010 aus FDA-Unterlagen (gesamt 102 gegen 97; „Tod ohne nähere Angabe“ 23 gegen 9; am FDA-Dokument gegengeprüft), australische Arbeit 2026 (medRxiv, Kent u. a.), Onpattro als Lipid-Nanopartikel bestätigt und Menge nachgerechnet.
- Offen: Interviewer des Giganten-Interviews („Herr Streimann“ ❓); Kremer „über 1000 Tage“ und Vergleichsmenge der Impfstoff-Lipide (EU-Fachinformation nennt keine Zahlen); erste zwei Drittel der Kremer-Folge weiter nur stichprobenhaft am Transkript geprüft (Transkript liegt nicht im Repo – Tom müsste die .txt noch einmal schicken); Projekt-Dokument (Tom lädt die Datei selbst ins Projekt); Test auf echtem iPad/Android; Live-Währungskurse (Abruf vom Cloud-Arbeitsplatz gesperrt – Tom prüft in der App unter Währungen → Aktualisieren); übrige ❓ in den Abgleichen sind überwiegend unklare Transkript-Stellen.
- Ablauf neues Transkript und Sammelstellen: unverändert, siehe „Übergabe 12.11.2026 (Mittag)“.

## Übergabe 12.11.2026 (Nachmittag)
- Neu online: Sammelstelle **A-11 `regenauer`** (Tom-Oliver Regenauer), Gruppe „Wirtschaft & Politik“. Rahmen: Reiter `person`, `buecher`, `kernideen`, `sicht`, `folgen`, `web`, `quellen` (Generator `werkzeug/gen/gen_regenauer.py`, Zeichnungen `werkzeug/gen/regenauer/z_regenauer.js`). Videos: `masterpeace` (Präfix „Masterpeace“, 58 Min., Datum und Gastgeber ❓) und `kontrolle` (Präfix „Bis 2030“, BENU-Vortrag 1 Std. 35 Min., Aufnahme um den 16./17.01.2026, Veröffentlichungsdatum ❓, Moderator vermutlich Roland Tichy ❓). Sein {ungeskriptet}-Gespräch bleibt in A-08 (`ungeskriptet-regenauer`) und ist verlinkt.
- Einbau weiterer Regenauer-Videos: je Transkript ein Helfer nach `auftrag_folge.md` + `auftrag_pruefstand.md` in `/home/claude/scratch/<ordner>/`, dann `python3 werkzeug/vorlagen/einbau_autor.py regenauer <ordner>`. Im Auftrag nennen: Ziel-Autor regenauer, Links `{{a:regenauer-<K>|…}}`, Abschnitt „🔦 Aus Regenauers Sicht – der rote Faden“, typische Hörfehler (Liste in den Aufträgen dieser Sitzung: Rothkopf, Quigley, Bernays, Huxley, Rhodes, Milner, Thiel, Yarvin, Khanna, BIZ, E-ID, Starlink, DARPA, LifeLog, Palantir). Kernideen und „Seine Sicht“ im Rahmen danach von Hand ergänzen.
- Tom hat 13 weitere YouTube-Links geschickt (vermutlich alle Regenauer – Zuordnung noch bestätigen lassen) und holt die Transkripte in a-Shell (transkript.py liegt bei ihm in `~/Documents/Transkripte/T1`; mehrere Befehle zeilenweise einfügen, keine mehrzeiligen Befehle). In Gruppen von zwei bis drei Videos auswerten, weil das 5-Stunden-Limit sonst mitten im Lauf greift; Helfer nach Limit per SendMessage fortsetzen.
- Offen wie in „Übergabe 12.11.2026 (Vormittag 2)“; dazu: Veröffentlichungsdaten der beiden Regenauer-Videos, Gastgeber Masterpeace.


## Übergabe 12.11.2026 (Abend)
- Tom hat 13 Transkripte vom Kanal REALTALK MEDIA geschickt; Zuordnung von ihm bestätigt: Regenauer → A-11, Lausen → A-09, Nehls → zu Nehls, alle übrigen → neue Sammelstelle **A-12 `realtalk`** (Gruppe „Podcasts & Gespräche“, Rahmen `werkzeug/gen/gen_realtalk.py`, Reiter `person`, `folgen`, `web`, `quellen`; noch ohne eigene Zeichnung).
- Online: A-11 zusätzlich `iran` („Iran und Energiekrise“), `sozialismus` („Sozialismus und Zionismus“), `trump` („Trump und Epstein“). A-12: `krah`, `wisnewski`, `schrang` („Schrang und Siavash“ – Siavash = Kayvan Soufi-Siavash/Ken Jebsen, Gast), `pohlmannraf`, `pohlmannschmidt`, `leppe`. Generatoren und Zeichnungen je Video in `werkzeug/gen/regenauer/` und `werkzeug/gen/realtalk/`.
- Ebenfalls online: A-09 `enquete` („Enquete und KI“, aufgenommen 28.01.2026) und A-12 `schoening` („Schöning Epstein und 9/11“). Noch offen aus dem Paket: „Corona 2.0“ mit Dr. Nina und Schöning (Transkript bei Tom, Datei 2dea98f7…; Kürzel `corona2`, Ziel `realtalk`, Gesundheitsthema – Sonderregel) und Nehls (Datei 68921ff8…; Autor `nehls` hat keinen `folgen`-Reiter mit `folgenkarten` – vor dem Einbau anlegen). Die Scratch-Ordner sind in einem neuen Chat weg: Tom muss diese zwei Transkripte dann noch einmal hochladen.
- Zusatzaufträge für Helfer liegen als `werkzeug/vorlagen/auftrag_zusatz_regenauer.md` und `auftrag_zusatz_realtalk.md` (im Einzelauftrag nur noch Ordner, Kürzel, Präfix, Seed-Basis, Hörfehler, Themenhinweise nennen). Helfer brauchen je Video rund 15–30 Minuten und etwa 30 Suchen.
- Heikle Stellen (NS-Zeit, Zionismus, Vorwürfe gegen Personen) nach dem Helfer-Lauf selbst gegenlesen; bei „Schrang und Siavash“ wurde die Einordnung zur Holocaust-Aussage von Hand klarer gefasst (USHMM-Quelle).
- Offen ❓: Veröffentlichungsdaten fast aller REALTALK-Videos, Name des Gastgebers und Betreiber des Kanals (nur Kanal-Kennung @REALTALK-GERMANY und eigene Angaben des Gastgebers bekannt). Bei Wisnewski sind NIST-Antwort und Gerichtsdokument nur als Kopie bei AE911Truth verlinkt. Regenauer: Reiter „Kernideen“ und „Seine Sicht“ um die drei neuen Gespräche ergänzen. Skill `quellwissen`: A-11 und A-12 als Sammelstellen nachtragen (propose_skills).
- Sonst offen wie in „Übergabe 12.11.2026 (Vormittag 2)“.

## Übergabe 12.11.2026 (später Abend)
- Das REALTALK-Paket (13 Transkripte) ist vollständig eingebaut. Neu online: A-12 `corona2` („Corona 2.0“ mit Heiko Schöning und „Dr. Nina“, aufgenommen Anfang April 2026) und bei A-01 Nehls der neue Reiter `folgen` („Gespräche“, mit `folgenkarten`) samt Gespräch `realtalk25` (Reiter-Präfix „Realtalk Mai 2025“, aufgenommen 01.05.2025). Nehls ist damit auch Sammelstelle: weitere lange Gespräche mit `python3 werkzeug/vorlagen/einbau_autor.py nehls <ordner>` einbauen.
- Beide sind Gesundheitsthemen und nach der Sonderregel gebaut: Überblick, Abschnitte, Zeitachse und linke Abgleich-Spalte von Hand aus dem Transkript (`werkzeug/gen/realtalk/gen_corona2.py`, `werkzeug/gen/nehls/gen_realtalk25.py`); rechte Spalte, Diagramme, Prüfstand und Skizzen vom Helfer (`fakten_*.json`, `pruefstand_*.json`, `z_*.js` daneben). Der Helfer-Auftrag dafür liegt als `werkzeug/vorlagen/auftrag_fakten.md` (Themen-Schlüssel je Gespräch im Einzelauftrag; der Generator verbindet Aussage und Fakt über den Schlüssel).
- Bewusst weggelassen: Name einer Klinik-Mitarbeiterin, die Schöning beschuldigt; Bemerkungen über das Privatleben von Lindsey Graham.
- Offen ❓ Corona 2.0: Veröffentlichungsdatum, Name des Gastgebers und voller Name von „Dr. Nina“; Tagesspiegel-/NYT-Artikel nicht gefunden; Bundestags-Veranstaltung, Polizeimaßnahme und Gewahrsam in Bremen nur als Schönings Angabe; RKI-Ratgeber war nicht abrufbar (Ersatz: Merkblatt nach RKI/STIKO).
- Offen ❓ Nehls: Veröffentlichungsdatum, Namen der Gastgeber; nachgetragen am 12.11. spät: JECFA-Wert Aluminium, Thiomersal/Aluminium je Dosis (PEI), Erblichkeit der Intelligenz, Genom von Mais, Kohl/Raps, Vereidigung Kennedys, Preis Lecanemab; weiter nicht belegt: „28 E-Nummern“, Zahl der Impfdosen, Anteil aluminiumhaltiger Impfstoffe, Kevin Shipp, Carlson/Bannon-Termine, Mayo-Clinic-Angabe; Platzierung beim Race Across America (Gespräch: 5. und 6.; Steckbrief: 2008 Platz 7 von 27); Flexner-Zeile nur über Wikipedia. Diese Zeilen bei Gelegenheit nachrecherchieren (`fakten_realtalk25.json` ergänzen, Generator neu laufen lassen, `einbau_autor.py nehls nehls`).
- In Zeichnungen kein „µ“ verwenden (Kapitälchen machen daraus ein „M“): „Mikrogramm“ ausschreiben.
- Erledigt am 12.11. spät: Regenauer-Reiter „Kernideen“ (jetzt 11 Leitgedanken) und „Seine Sicht“ um die drei REALTALK-Gespräche ergänzt (`werkzeug/gen/regenauer/ergaenzen_kernideen.py`, nur aus den vorhandenen Auswertungen, keine neue Recherche).
- Noch offen aus früheren Übergaben: Skill `quellwissen` um A-11, A-12 und Nehls als Sammelstelle ergänzen (propose_skills); Veröffentlichungsdaten der REALTALK-Videos; sonst wie „Übergabe 12.11.2026 (Vormittag 2)“.

## Übergabe für einen neuen Chat (Stand 04.12.2026, 10 Uhr)

**Zum Einstieg im neuen Chat genügt:** „Quellwissen: Lies die Übergabe im HANDBUCH (Stand 04.12.2026, 10 Uhr) und …“ – dann den Wunsch nennen.

**Live** (main, Artefakt https://claude.ai/artifact/4S4cX2HVguLaU8dmgRpXC4, Pages). Plan: Pro. Tom am 04.12.: „Mach alles fertig, was geht“ – deshalb ausnahmsweise Helfer („opus“) für die großen Pakete.

**1. Alle 37 Folgen haben Marken** (855 Abgleich-Punkte: 196 deckt sich · 448 teils · 96 Unterschied · 115 offen), dazu „Abgleich auf einen Blick“, „⚡ In 30 Sekunden“ (vier Zeilen), Zähler je Themenkarte, Filter und Diagramme in den Abschnitten.
- Ältere Folgen: je Sammelstelle ein wiederholbares Skript `werkzeug/gen/<autor>/marken_<autor>.py` (ganser, lausen, wikihausen, regenauer, realtalk, ungeskriptet, huether; bei Nehls `marken_realtalk25.py`) mit `werkzeug/vorlagen/marken_lib.py`. Die neuen Videos (seit 03.12.) tragen die Marke im Generator (`st=` in der Liste `P`).
- Die 22 Folgen vom 04.12. haben fünf Helfer gelesen (Auftrag `werkzeug/vorlagen/auftrag_marken.md`, Auszüge je Folge mit `werkzeug/vorlagen/marken_auszug.py`; rund 100 Punkte je Helfer, fünf Minuten). Selbst geprüft: jede Marke mit Grund gelesen, rund 80 Punkte am Text nachgelesen, 13 Marken vorsichtiger gesetzt, Kurzfassungen in vier Folgen umformuliert. Maßstab dabei: Zitat belegt, aber Jahr oder Zahl falsch → teils; amtliche Feststellung sagt anderes → Unterschied; eigene Beobachtung oder Absicht, zu der rechts nichts steht → offen; Gesundheit im Zweifel streng (Chlordioxid → Unterschied).
- `wisnewski`: Die Gegenstimme zu WTC 7 war ein Punkt ohne Aussage; sie steht jetzt im Punkt davor (18 Punkte). Das Skript erledigt das wiederholbar.

**2. Offene ❓-Punkte der neuen Videos nachrecherchiert** (zwei Helfer, Auftrag `werkzeug/vorlagen/auftrag_recherche.md`; Änderungen stehen in den Generatoren): 21 von 43 geklärt.
- Hüther (13 von 27): „Pursuit of Happiness“ steht in der Unabhängigkeitserklärung (→ Unterschied); Botenstoffe, Neuroplastizität, Bindungsforschung, Sesshaftwerdung, FAZ-Abdruck vom 27.06.2000 (sechs Seiten), „Reptilienhirn“ (Cesario u. a. 2020), Bücherzahl → teils, jeweils mit Fachquelle (PubMed, DOI).
- Mausfeld und KenFM (8 von 11): Netzwerkstudien und Freedom House (125 Wahldemokratien) → deckt sich; John Jay (Zuschreibung durch den Sohn, 1833), USA 1917, Obama (Drohnen, Rüstungsverkäufe), Steuerhinterziehung gegenüber Sozialbudget, Creutz (80/10/10 statt 85/15) → teils.
- **Bleiben offen (22):** bei Hüther persönliche Gespräche, Deutungen, „die meisten Psychologen“, 120 Grüntöne, Valentin-Zitat, Werratal; Merkel-Rede zu 60 Jahren CDU (Wortlaut nicht gefunden), Lasswell-Satz, Hayek und 1789; alle fünf Nehls-Punkte von `grenzwerte` (EU-Anfragen zu Lithium, Lithium-Zufuhr, Hirnliga, 27 Cent, Omega-3-Statistik).
- Sieben Schlüsselquellen selbst geöffnet und bestätigt (Monticello, APS/Cesario, HRK-Katalog, bpb/Freedom House, Bureau of Investigative Journalism, Defense One, BMAS); der Rest beruht auf Helfer-Berichten mit „geöffnet: ja“.
- **Erfahrung:** Helfer bekommen für WebFetch eine Freigabe-Frage in Toms App; bleibt sie unbeantwortet, ist die Seite für sie gesperrt (so bei archives.gov, nida.nih.gov, dnb.de, nationalacademies.org). Das PubMed-Werkzeug läuft bei Helfern ohne Freigabe. Eigene WebFetch-Abrufe (ohne Helfer) gehen ohne Freigabe – Schlüsselquellen deshalb selbst nachprüfen, gesammelt in einem Schritt.

**Behoben am 04.12.:** Satzzeichen-Rest „],.“ an 92 Punkten (Ursache in `umbau_neuer_aufbau.py`); „1 Punkt“ im Folgen-Modul; `rahmen_huether.py` legte die Gruppe „Gehirn & Gesellschaft“ doppelt an, sobald Mausfeld darin stand; `.pyc` nicht mehr eingecheckt.
**Zu beachten:** Jedes Rahmen-Skript setzt seinen Eintrag in „Was ist neu“ nach oben – nach `rahmen_huether.py` deshalb `rahmen_mausfeld.py` und `rahmen_kenfm.py` laufen lassen, sonst ändert sich die Reihenfolge. `gen_grenzwerte.py` kennt `QW_Q` nicht und schreibt immer in `quelle/gruenwissen.html` (zum Testen in einen Hilfsordner mit Kopie wechseln).

**Nächste Schritte – erst nach Toms Wunsch:** die 22 offenen Punkte der neuen Videos (vor allem Nehls `grenzwerte`) und die 115 offenen Punkte insgesamt; Stimmen zu Hüther; A-03 Krall `video` und die Reiter „Videos“ bei A-01 und A-04 neu auswerten (Transkripte nötig); kleine Textfehler in älteren Punkten (z. B. `corona2`: Film „Genesis 2.0“ 2018/2019, „NATO-Bericht“ gegenüber Buch; `trump`: sechs Punkte ohne Fundstelle).
**Ampel-Übersicht im Planer ist live (Nachtrag 04.12.2026, 11:30 Uhr):** von Tom freigegeben („Ja freigabe, setz online“). Über den Kacheln steht die Zusammenfassung „x fehlt · y knapp · z gut“, am Handy stehen zwei Kacheln nebeneinander, neu sind die Kacheln „Nährstoffe“ (`H.uebersichtNaehr` in `vorrat_notfall.js`) und „Haltbarkeit“ (in `vorrat_plus.js`) – zusammen acht Kacheln; der frühere Hinweis „Posten laufen bald ab“ ist in der Kachel „Haltbarkeit“ aufgegangen. Übernommen wurden die vier Modul-Dateien aus dem Zweig `vorschau-ampel` (`vorrat.css`, `vorrat_notfall.js`, `vorrat_plus.js`, `vorrat_test.js`; main hatte sie seit dem Abzweig nicht geändert), danach `vorrat_einbauen.py`. Geprüft: Planer-Test „Fehler: 0“ (2910 Prüfungen), `alles.sh` OK, 420 px (zwei Spalten, kein seitliches Verrutschen), 1024 px (drei Spalten), JS-Fehler 0. Das Notfall-Blatt ist von der Änderung nicht berührt und wurde nicht erneut als A4 gedruckt. Der Zweig `vorschau-ampel` ist damit erledigt; das Vorschau-Artefakt zeigt weiter einen alten Stand. In „Was ist neu“ stehen zwei neue Einträge (Planer-Übersicht; Marke an jedem Abgleich-Punkt).
**Wartet auf Toms Freigabe:** nichts.
**Nicht geprüft:** am echten iPhone/iPad/Android. Projekt-Dokument nicht aktualisiert (Werkzeug fehlte).
**Durchlauf aller Folgen** (`folgen_durchlauf.js`, 37 Folgen) nach den Marken: Probleme 0, JS-Fehler 0 (04.12., 09:15 Uhr, 209 Tafeln); nach der Nachrecherche die acht betroffenen Videos einzeln bei 420 px geprüft.

**Nachtrag 06.12.2026 (live):** Rezept R-25 `weihnachtsplaetzchen` „Weihnachtsplätzchen: Zimtwaffeln, Spritzgebäck, Vanillekipferl“ nach drei Fotos eines handgeschriebenen Rezeptzettels (nur Zutatenlisten; bei den Vanillekipferln Randnotizen mit doppelter Menge). Sechs Reiter: `zimtwaffeln`, `spritzgebaeck`, `vanillekipferl` (je Zutaten laut Zettel, Bildleiste, Schritte als [Ergänzung]), `tipps`, `chemie` (Vergleichstabelle mit `stapel`, Balken „Butteranteil am Teig“ als eigene Rechnung), `quellen`. Generator `werkzeug/gen/rezepte/gen_weihnachtsplaetzchen.py`, Zeichnungen `werkzeug/z_weihnachtsplaetzchen.js` (Hauptbild und drei Bildleisten), neue Leisten-Symbole über `leiste_plaetzchen.py`. Zutaten-Tabellen tragen `schmal:true`, damit sie am Handy ohne seitliches Wischen passen (dreispaltige Tabellen haben sonst 480 px Mindestbreite; vierspaltige passen bei 360 px auch mit `schmal` nicht – dann drei Spalten oder `stapel`). Hinweis zu Cumarin in Cassia-Zimt nach BfR-FAQ (27.09.2012, aktualisiert) und LGL Bayern, mit Entlastendem aus derselben Quelle. Selbst geöffnet: lecker.de, Wochenblatt-Reporter, BfR; die übrigen Quellen (REWE, utopia, Bayerischer Bauernverband, Dr. Oetker Schweiz, Lidl, ALDI SÜD, WDR Maus, LGL) stützen sich auf die Auszüge der Websuche. **Offen ❓:** viertes Rezept des Zettels „Zimtsterne“ ist auf den Fotos abgeschnitten (am Rand nur 250, 3, 225, 1 zu sehen) – kommt als weiterer Reiter in R-25, sobald Tom ein Foto schickt; Größe der sechs Zimt-Päckchen (Vergleichswert 80 g aus lecker.de hochgerechnet); Randzahl „200“ bei den Mandeln; ob Vanillinzucker und Puderzucker in den Teig oder zum Wenden gedacht sind. Storl und Nehls nicht eingewoben (nichts Belegtes passend). Geprüft: `alles.sh` OK, sechs Reiter bei 420 px und Tabellen bei 360 px ohne seitliches Verrutschen, JS-Fehler 0; nicht am echten Gerät.

**Nachtrag 23.–25.12.2026 (live):** Rezept R-28 `ofengurkensalat` „Gurken-Kartoffel-Salat mit Ofenkartoffeln“. Zutaten (24.12.) und Zubereitung (25.12.) nach zwei Bildschirmfotos von Tom (Quelle nicht sichtbar ❓); nur Hinweise, Tipps und Chemie sind ergänzt. Generator `werkzeug/gen/rezepte/gen_ofengurkensalat.py`, Zeichnungen `werkzeug/z_ofengurkensalat.js` (Bildleiste in zwei Reihen, viewBox 450 breit). Kein Nährwert-Reiter. Seit 25.12. abends Reiter `nachgekocht` mit zehn Zeichnungen nach neun Fotos von Tom (`werkzeug/z_ofengurkensalat_schritte.js`, Funktion `ofengurkensalat_szene(nr)`; auf seinen Wunsch gezeichnet, Fotos nicht im Lager); Gewürzmengen, 220 °C und Geschmack („sehr gut“) von Tom bestätigt; offen ❓: Herkunft der Vorlage, Kräutermenge.

**Nachtrag 24.12.2026:** Durchsicht aller Seiten; live behoben: tote Verweise (Gicht, {ungeskriptet}), Rohkürzel „g-brot“, vier abgeschnittene Obergrenzen bei Mikronährstoffen, sieben Zeichnungen, Kontrast im Dunkelmodus, Adresse der Währungskurse. Optik-Modul: Abschnitt „Optik-Modul und Durchsicht“.

**Nachtrag 20.12.2026, mittags (live):** Neues Rezept R-27 `burgerbuns` „Burger Buns und Burgersoße“ nach Bildschirmfotos (BRIGITTE.de: Buns für 8 Stück mit Nährwerten; emmasrezeptbuch.de: Secret Burger Sauce, nur Zutaten – Zubereitung ergänzt). Reiter `rezept`, `sosse`, `tipps`, `quellen`. Generator `werkzeug/gen/rezepte/gen_burgerbuns.py`, Zeichnungen `werkzeug/z_burgerbuns.js`. Offen ❓: Ende des Einfrier-Tipps der Vorlage, genaue Adressen.

**Nachtrag 20.12.2026 (live):** Neues Rezept R-26 `gruenkernbratlinge` nach Toms Stichworten (200 g Grünkernschrot, 300 ml Brühe, kalt werden lassen, 1 Ei, 1 EL Quark); Gewürze, Zeiten, Tipps und Chemie ergänzt nach Rezept-Suchauszügen (Küchengötter, REWE, Schmeck den Süden, lecker.de). Generator `werkzeug/gen/rezepte/gen_gruenkernbratlinge.py`, Zeichnungen `werkzeug/z_gruenkernbratlinge.js`. Kein Nährwert-Reiter (keine BLS-Werte nachgeschlagen). „Was ist neu“ bei Rezepten mit `art:'Inhalt'`.

**Nachtrag 13.12.2026 (live):** R-20 Rotkohl hat einen zweiten Rezept-Reiter `orange` „Mit Orange & Preiselbeeren“ (Bildschirmfotos einer Rezeptseite „…chmack-blog.de“, genaue Adresse ❓; Salzmenge und Portionen fehlen ❓) – Skript `werkzeug/gen/rezepte/gen_rotkohl_orange.py`, Leiste `werkzeug/z_rotkohl_orange.js`. Achtung: `giessen`, `ruehren` usw. gehören nicht zur Rezept-Bildleiste (Fehler „I[icon] is not a function“). Das am selben Tag geschickte Dinkel-Vollkornbrot (cuisini-blog.de) steht schon unverändert als R-24 `dinkelkaltofen`.

**Nachtrag 08.12.2026 (live):** Neue Sammelstelle **A-16 `dokus` „Dokumentarfilme“** (Gruppe „Podcasts & Gespräche“) für Filme ohne eigene Person oder eigenen Kanal – Rahmen `werkzeug/gen/dokus/rahmen_dokus.py` (Reiter „Sammlung“ mit Filmtabelle und Lesehilfe „Fünf Fragen an jeden Dokumentarfilm“, „Filme“ mit `folgenkarten`, „Web“, „Quellen“; Skizzen `z_dokusp.js`). Reihenfolge bei einem neuen Film: Rahmen → `gen_<k>.py` → Rahmen. Erster Film: `naza` („NAZA“, The Guardian 2026, Regie Yuval Abraham und Rachel Szor, 1:17, deutsche Untertitel) – Generator `werkzeug/gen/dokus/gen_naza.py` mit drei Datenmodulen: `naza_q.py` (alle Links), `naza_ab.py` (37 Abschnitte in Filmreihenfolge, davon 31 nummerierte Gespräche mit Frage und Antwort in indirekter Rede – Toms Wunsch „Interview für Interview“; der Reiter heißt „NAZA: Interviews“, die Id bleibt `nazaab`), `naza_fakten.py` (37 Abgleich-Punkte: 9 deckt sich, 16 teils, 1 Unterschied, 11 offen; sieben Diagramme, Verlauf als `kurs`; Tabelle „🧮 Zahlen im Verhältnis“ mit 16 Rechnungen – im Abgleich oben, Kurzfassung im Überblick; Prüfstand mit zusätzlicher Tabelle „🎬 Der Film im Prüfstand“). Skizzen `z_naza.js` (`naza_ablauf`, `naza_rechnung`). Der Generator zieht nebenbei in W-03 `kriege` die Zahl der Toten in Gaza nach (74.808, Stand 02.12.2026). Rechengrößen: Tote laut Gesundheitsministerium Gaza am 02.12.2026; Einwohner Gaza 2,2 Mio. (PCBS), Israel 9,842 Mio. (Statistikamt, Ende 2023). **Neu am Werkzeug:** (1) `kurs`-Punkte dürfen einen dritten Wert tragen, `[jahr, wert, "Anzeige"]` – für Stichtage innerhalb eines Jahres (Jahr als Dezimalzahl, Anzeige z. B. „12.01.2024“); ohne dritten Wert bleibt alles wie bisher; `zeitraum:[1,2]` gibt Knöpfe für ein und zwei Jahre; `pruefen.py` lässt den dritten Wert zu. (2) Skizzen fürs Handy im Hochformat anlegen (viewBox 420 breit, `breit:true` begrenzt die Höhe auf 440 px) – 760 breite Skizzen sind am Handy kaum lesbar. (3) `groessen` und `skala` nehmen `la`/`lb` für die Legende (hier „Im Film genannt“ / „Daten und Recherchen“). (4) Die Bilanz zeigt `th` der Punkte so an, wie es dasteht (Zwischenüberschrift, Marke je Punkt): dort den Themennamen eintragen, nicht das Kürzel. Bei sieben Videos vom Dezember (Hüther `schmidt`, `matze`, `summit`, `jost`; Mausfeld `kenfm`, `machteliten`; KenFM `senf`) standen Kürzel wie „zins“ als Überschrift – behoben mit `python3 werkzeug/vorlagen/punkte_themen.py` (setzt die Namen aus dem Gesprächsband ein, wiederholbar; nach einem erneuten Lauf dieser Generatoren wieder ausführen). **Quellenlage:** ganz geöffnet nur The National (06.12.2026); alle anderen Angaben aus Suchauszügen der verlinkten Seiten (im Abgleich als Hinweis vermerkt); New York Times und Haaretz nur über Berichte anderer Medien; Stellungnahme der Armee vom 01.10.2026 nur nach der Schlusstafel des Films. Mehrere stützende Quellen (+972/Local Call/Guardian) stammen von einem der Regisseure – steht im Abgleich und im Prüfstand. **Offen ❓:** Sprecher der Einspieler ohne Namen; Herkunft des Worts „NAZA“; Ergebnisse der militärinternen Prüfungen; Wortlaut der Armee-Stellungnahme; Umfragen zur Haltung in Israel; Zuordnung der Stimmen (die Untertitel nennen keine Sprecher – die 31 Gespräche sind Abschnitte, nicht Personen). Storl und Nehls nicht eingewoben (passt nicht). Transkript und Recherche-Notizen liegen nicht im Repo. Geprüft: `alles.sh` OK; alle Reiter bei 420 und 360 px ohne seitliches Verrutschen; Themenkarten, Tafel-Umschalter, Filter, Abschnitt mit Diagramm, Kurs-Diagramm mit Stichtagen; JS-Fehler 0; `folgen_durchlauf.js` über alle Folgen; nicht am echten Gerät.

## Übergabe 04.12.2026 (vormittags)

(Älterer Stand; die Einzelheiten zum 03.12. – neue Sammelstellen, Helfer-Berichte, offene Punkte der einzelnen Videos – gelten weiter.)

**Live** (main, Artefakt https://claude.ai/artifact/4S4cX2HVguLaU8dmgRpXC4, Pages). Plan: Pro. Tom hat am 03.12. mittags viel auf einmal beauftragt („1, 2 und 4“, dazu neun Transkripte) und ausdrücklich gesagt: bei Volumen-Ende Erinnerung setzen und nahtlos weitermachen. Deshalb ausnahmsweise je langes Transkript ein Helfer („opus“), höchstens zwei gleichzeitig.

**1. Marken nachgetragen – A-01 `realtalk25`** (34 Punkte: 4 deckt sich · 19 teils · 6 Unterschied · 5 offen; 8 mit `top`): Skript `werkzeug/gen/nehls/marken_realtalk25.py` (wiederholbar; Muster für alle übrigen älteren Folgen: Liste Fundstelle → Stand, `TOP`, `THEMA` für falsch einsortierte Punkte). Dazu „Abgleich auf einen Blick“ im Überblick, Zähler je Themenkarte, „⚡ In 30 Sekunden“ (vier Zeilen), sechs Diagramme in den Abschnitten (`dazu`; Kurs-Diagramm dort mit eigener Id `…-ab`), zwei neue Balken-Vergleiche (Lithium im Blut, Vitamin D am Tag) nur aus Zahlen des Abgleichs.
- **04.12.2026: A-04 Ganser fertig** (`video` 28 Punkte: 11 deckt sich · 10 teils · 6 Unterschied · 1 offen; `giganten` 20 Punkte: 11 · 7 · 2 · 0) – Skript `werkzeug/gen/ganser/marken_ganser.py`. Dafür gibt es jetzt das Werkzeug **`werkzeug/vorlagen/marken_lib.py`**: je Folge nur noch Listen `MARKEN` (Anfang der Aussage → Stand), `TOP`, `THEMA`, `KURZ` (vier Zeilen), `DAZU` (Abschnitt → Tafel); es setzt Marken, Filter, Zähler je Themenkarte, „Abgleich auf einen Blick“, „⚡ In 30 Sekunden“ und hängt die Diagramme in die Abschnitte. Vorgehen: Punkte der Folge in eine Datei schreiben und ganz lesen, dann die Listen füllen.
- **04.12.2026 vormittags: A-09 Lausen und A-10 Wikihausen fertig** (`manova` 14 Punkte: 3 deckt sich · 3 teils · 3 Unterschied · 5 offen; `fragen` 12: 2 · 3 · 1 · 6; `enquete` 24: 5 · 9 · 2 · 8; `kremer` 20: 5 · 11 · 1 · 3) – Skripte `werkzeug/gen/lausen/marken_lausen.py` und `werkzeug/gen/wikihausen/marken_wikihausen.py`. Bei `enquete` stehen die sechs Aussagen des Gastgebers jetzt gesammelt unter „Thesen des Gastgebers“; viele Punkte bei Lausen sind „offen“, weil Protokolle, E-Mails und nicht öffentliche Sitzungen nicht nachgeprüft werden konnten. Dabei behoben: Satzzeichen-Rest „],.“ am Ende von 92 Abgleich-Punkten in allen Folgen (Ursache in `umbau_neuer_aufbau.py` beseitigt), „1 Punkt“ statt „1 Punkte“ im Folgen-Modul, `.pyc`-Dateien nicht mehr eingecheckt (`.gitignore`).
- **04.12.2026 vormittags (Toms „Mach alles fertig, was geht“): alle 22 restlichen Folgen haben ihre Marken** – A-13 `ungeskriptet` (24 Punkte), A-11 Regenauer (5 Folgen, 108), A-12 REALTALK MEDIA (8 Folgen, 169) und A-08 {ungeskriptet} (8 Folgen, 196). Skripte: `werkzeug/gen/huether/marken_huether.py`, `werkzeug/gen/regenauer/marken_regenauer.py`, `werkzeug/gen/realtalk/marken_realtalk.py`, `werkzeug/gen/ungeskriptet/marken_ungeskriptet.py`. **Die Punkte haben fünf Helfer („opus“) gelesen** (Auftrag `werkzeug/vorlagen/auftrag_marken.md`; Auszüge je Folge ohne Adressen mit `werkzeug/vorlagen/marken_auszug.py`, rund 100 Punkte je Helfer, fünf Minuten Laufzeit). Selbst geprüft: jede Marke mit ihrem Grund gelesen, rund 80 Punkte am Text nachgelesen, 13 Marken vorsichtiger gesetzt (z. B. Zitat belegt, aber Jahr falsch → teils statt Unterschied; Chlordioxid → Unterschied, weil BfR und BfArM von jeder Einnahme abraten), alle Kurzfassungen gelesen und in vier Folgen umformuliert (`gudwis`: Migration und Erblichkeit von Kriminalität getrennt; `sozialismus`, `krah`, `schrang`: Stand der Forschung bzw. der Gerichte ergänzt). Bei `wisnewski` war die Gegenstimme zu WTC 7 ein Punkt ohne Aussage – sie steht jetzt im Punkt davor (18 statt 19 Punkte). **Damit haben alle 37 Folgen Marken (855 Punkte).**

**2. Offene Punkte des Nehls-Videos `grenzwerte` nachrecherchiert** (im Generator `gen_grenzwerte.py` eingetragen, Belege per Websuche, nicht alle Seiten geöffnet):
- geklärt: 183,7 Mrd. Euro = Verteidigungsetat 2030 im Finanzplan der Bundesregierung (Berichte Juli 2026; gehört zum 3,5-%-Ziel); 47 Cent passen zu den Steuern des Bundes 2025 (rund 390 Mrd. Euro) – Ausgaben 2030 neben Einnahmen 2025; STIKO-Empfehlung für Schwangere 10.09.2021, veröffentlicht 17.09.2021; AfD-Antrag 19/20118: Ausschuss empfahl am 01.07.2020 die Ablehnung (Drucksache 19/20709); WHO-Bericht 1996: Lithium steht nach dem Inhaltsverzeichnis bei den acht Elementen der dritten Gruppe.
- **weiter offen ❓:** Name des Gesprächspartners (Suche ohne Treffer), Anfragen an die EU-Kommission, Schreiben der Hirnliga, Statistik 5 %/50 % bei Omega-3, Lithium-Zufuhr in Deutschland, 27 Cent je Softdrink, Abstimmung im Plenum, Wortlaut des Lauterbach-Beitrags, Steuern des Bundes 2030.

**3. Neue Sammelstelle A-13 `huether` (Gerald Hüther)** – Gruppe „Gehirn & Gesellschaft“ in `QW_KONFIG`.
- Rahmen: `werkzeug/gen/huether/rahmen_huether.py` (Person, Seine Sicht, Videos, Web, Quellen; wiederholbar; nach jedem neuen Video erneut laufen lassen – „Seine Sicht“ entsteht aus dem roten Faden jedes Videos, „Was ist neu“ und „Ausgewertete Videos“ zählen mit). Skizzen der Person: `z_huetherp.js`.
- Das {ungeskriptet}-Gespräch („Deshalb fühlst du dich schlecht“) ist von A-08 hierher verschoben: Reiter `ungeskriptet…`, Titel „Ungeskriptet: …“. Tom schickte das Transkript am 03.12. erneut; es wurde NICHT neu ausgewertet (Tom informiert, kein Widerspruch).
- Neue Videos im neuen Aufbau, je Video ein Generator `werkzeug/gen/huether/gen_<K>.py` + `z_<K>.js` + `bericht_<K>.md` (Helfer-Bericht mit Quellenliste „geöffnet ja/nein“): `schmidt` (Tobias Schmidt, 1:48; 28 Abschnitte, 24 Punkte, 7 Diagramme – viele Punkte „offen“, weil PubMed und YouTube für den Helfer gesperrt waren).
- Helfer-Auftrag für den neuen Aufbau: `werkzeug/vorlagen/auftrag_video_neu.md` (für andere Autoren Namen und Autor-Id ersetzen). Im Einzelauftrag nennen: Ordner, Transkript, Video-Daten, Kürzel, Titel-Präfix, Seed-Basis, Richtwerte, Hörfehler. Helfer brauchen für WebFetch Toms Freigabe in der App – sonst bleiben Quellen „nicht geöffnet“.
- Einbau je Video: Dateien nach `werkzeug/gen/<autor>/` kopieren → `zeichnung_einbauen.py z_<K>.js` → `gen_<K>.py` → `rahmen_<autor>.py` → `alles.sh` → Sichtprüfung bei 420 px → veröffentlichen.

**4. Alle neun Transkripte vom 03.12. sind eingebaut und live (Stand 03.12.2026, 18 Uhr):**
- **A-13 `huether`** – fünf Videos: `ungeskriptet` (verschoben), `schmidt` (Tobias Schmidt, 1:48), `matze` (Hotel Matze, 2:53), `summit` (Vortrag „KI und die Menschwerdung des Affen“, EntrepreneurshipTV, 0:51), `jost` (Peter Samuel Jost, „Glücklich und lebendig werden“, 1:48). Das Transkript „Was uns glücklich und lebendig macht | Interview: Wir informieren uns zu Tode“ (Kanal Gerald Huether) ist dasselbe Gespräch wie `jost` (51 % gleiche Wortfolgen) – nur einmal ausgewertet, zweite Fassung im Steckbrief, unter Web und Quellen verlinkt (`ZWEIT` in `rahmen_huether.py`).
- **A-14 `mausfeld`** (Rainer Mausfeld, Gruppe „Gehirn & Gesellschaft“) – Rahmen `werkzeug/gen/mausfeld/rahmen_mausfeld.py` (Person, Stationen, „Stimmen zu Person und Werk“, Seine Sicht), Videos `kenfm` (KenFM-Gespräch „Warum schweigen die Lämmer“, 1:38; Skizzen heißen `mkenfm_…`) und `machteliten` (Vortrag „Die Angst der Machteliten vor dem Volk“, 1:38).
- **A-15 `kenfm`** (Kanal KenFM, Gruppe „Podcasts & Gespräche“) – Rahmen `werkzeug/gen/kenfm/rahmen_kenfm.py` (Reiter „Kanal“ mit Stationen und „Stimmen zum Kanal“, „Gespräche“), Video `senf` (Bernd Senf, „Der Nebel um das Geld“, 3:10). Von Tom so bestätigt („Mach es so“). Gespräche mit Mausfeld stehen bei A-14.
- Je Video liegt der Helfer-Bericht als `bericht_<K>.md` neben dem Generator: Quellenliste mit „geöffnet ja/nein“, Offenes, Weggelassenes. **Die Auswertungen der acht neuen Videos beruhen auf Helfer-Arbeit;** selbst geprüft wurden Aufbau, Stichproben der Abgleich-Punkte, alle Skizzen und die Bedienung bei 420 px. Viele Punkte stehen als „offen ❓“, weil PubMed, YouTube und einige Behördenseiten für die Helfer gesperrt waren.
- Nachgebessert nach der Prüfung: drei Marken vorsichtiger gesetzt (g → t: „Kartellparteien“, Mises-Zitat, Geldschöpfungsmultiplikator); im KenFM-Rahmen eine Wikipedia-Archivkopie als Quelle durch evangelisch.de (24.11.2011) ersetzt und drei damit allein belegte Stimmen herausgenommen (stehen als ❓ offen); Skizzen-Fehler behoben (`R()` ist Runden, nicht Zufall – steht jetzt in der Auftragsvorlage; bei jedem Einbau `grep -c "R()" z_*.js`).
- **Offen bei den neuen Einträgen ❓:** Veröffentlichungsdaten fast aller Videos; Namen einzelner Gastgeber (Schmidt, Jost: aus dem Kanalnamen geschlossen; Moderatorin des Summits); Mausfelds Geburtsdatum und seine Antwort auf Kritik; Betreiber von „KenFM Classics“; weitere Stimmen zu KenFM an der Originalquelle; die einzelnen ❓-Punkte je Video (Reiter Abgleich, „Offen geblieben“).
- Volumen: Am 03.12. um ca. 13:35 Uhr war das 5-Stunden-Limit erreicht (Reset 14:30); drei Helfer wurden unterbrochen und nach der Erinnerung um 16:50 Uhr mit SendMessage fortgesetzt – das hat ohne Verlust funktioniert.

**Nächste Schritte – erst nach Toms Wunsch:** Marken bei den älteren Folgen (siehe 1.); offene Punkte der neuen Videos nachrecherchieren (am besten, wenn Tom die WebFetch-Freigaben in der App bestätigt); Stimmen zu Hüther; A-03 Krall und die Reiter „Videos“ neu auswerten (Transkripte nötig).

**Wartet weiter auf Toms Freigabe:** kompakte Ampel-Übersicht im Planer (Zweig `vorschau-ampel`; vor dem Zusammenführen neu aufsetzen).
**Nicht geprüft:** am echten iPhone/iPad/Android. Projekt-Dokument nicht aktualisiert (Werkzeug fehlte).
**Durchlauf aller Folgen** (`folgen_durchlauf.js`, 37 Folgen): Probleme 0, JS-Fehler 0 (04.12., 08:39 Uhr, 209 Tafeln, davon 76 Kurs-Diagramme) – nach der kleinen Änderung am Folgen-Modul („1 Punkt“).

## Übergabe 03.12.2026 (mittags)

**Zum Einstieg im neuen Chat genügt:** „Quellwissen: Lies die Übergabe im HANDBUCH (Stand 03.12.2026, mittags) und …“ – dann den Wunsch nennen (z. B. „trag die Marken beim älteren Nehls-Gespräch nach“ oder ein neues Transkript hochladen).

**Kurzfassung im Skill:** Auf Toms Wunsch steht eine Kurz-Übergabe zusätzlich am Ende des Skills `quellwissen` (Abschnitt „Kurz-Übergabe“). Bei jeder neuen Übergabe beide ändern: hier ausführlich, im Skill per Vorschlag die Kurzfassung ersetzen.

**Live** (main, Artefakt https://claude.ai/artifact/4S4cX2HVguLaU8dmgRpXC4, Pages geprüft). Plan: Tom ist seit 03.12.2026 wieder auf **Pro** – alles selbst erledigen, ein Thema je Sitzung, Helfer nur für große, abgeschlossene Pakete.

**1. Neues Video: A-01 Nehls `grenzwerte`** – „Vorsicht, Lithium und Vitamin D: Die Grenzwerte schaden“ (54 Min., Transkript von Tom, nicht im Repo).
- Vier Reiter im neuen Aufbau: 5 Themenkarten, 18 Abschnitte (Diagramm im Abschnitt), 28 Zeitachsen-Einträge, 4 Verzeichnisse, 8 Diagramme (eines davon Kurs-Diagramm NATO-Quote), 41 Abgleich-Punkte (13 deckt sich · 18 teils · 5 Unterschied · 5 offen), Prüfstand 7 + 3 Zeilen, zwei Skizzen, Eintrag in „Was ist neu“.
- Generator `werkzeug/gen/nehls/gen_grenzwerte.py` (ein Lauf baut alles neu, wiederholbar), Skizzen `werkzeug/gen/nehls/z_grenzwerte.js`, Helfer-Notizen `werkzeug/gen/nehls/grenzwerte_fakten_helfer.json`.
- Recherche: Enquete, Geld und offene Gesundheitspunkte von einem Helfer (jede Quelle mit „geöffnet ja/nein“). Selbst nachgeprüft – über PubMed: Rabenberg 2018, Kessing 2017, Colchero 2016/2017, Jolliffe 2022, Nehls 2016; per Abruf: Correctiv (Drosten 2014), WHO-Übersicht, EFSA 2012; per Suche: hib 392/2022 und 402/2026, Steuerschätzung Oktober 2025, Lauterbach-Beitrag.
- **Offen ❓ (steht auch im Eintrag unter „Offen geblieben“):** Name des Gesprächspartners und Datum; Lithium-Zufuhr in Deutschland; Anfragen und Antworten der EU-Kommission zu Lithium; Schreiben der Hirnliga; Statistik 5 %/50 % Omega-3-Präparate; Herleitung 183,7 Mrd. Euro und 27 Cent; Steuereinnahmen des Bundes allein (bundesfinanzministerium.de ließ sich nicht abrufen); Lithium im WHO-Bericht 1996 nur an der Übersichtsseite geprüft; STIKO-Datum für Schwangere; Abstimmung zum AfD-Antrag 19/20118; Wortlaut des Lauterbach-Beitrags.
- **Weggelassen (Regel):** Bemerkung über das Privatleben eines Politikers [0:11], unbelegte Bemerkung über Einkünfte eines Wissenschaftlers [0:07], Herstellername [0:39].

**2. Neuer Aufbau ist Standard** (Toms Freigabe „Bau es mal so ein“) – Beschreibung im Abschnitt „Folgen-Modul“, Punkt „Neuer Aufbau – Standard“; Vorlage `werkzeug/vorlagen/auftrag_folge.md` hat oben einen Abschnitt dazu; Skill-Regel 18 ist angepasst.

**3. Alle 29 älteren Folgen umgestellt** (Toms Wunsch „alle anderen im Stil nachbessern“) – mit `python3 werkzeug/vorlagen/umbau_neuer_aufbau.py [autor [kürzel]]`: nur Darstellung, kein Satz geändert. Betroffen: A-01 `realtalk25`, A-04 (2), A-08 (9), A-09 (3), A-10 (1), A-11 (5), A-12 (8). Eintrag in „Was ist neu“.
- **Fehlt dort noch:** die Marke je Abgleich-Punkt (deckt sich · teils · Unterschied · offen) – rund 650 Punkte, nie automatisch vergeben. Solange gibt es bei diesen Folgen im Überblick kein „Abgleich auf einen Blick“ und auf den Themenkarten keine Zähler.
- **Nicht umgestellt:** A-03 Krall `video` (nur ein Reiter) und die älteren Zusammenfassungen in den Reitern „Videos“ (A-01, A-04) – dafür braucht es die Transkripte noch einmal.

**Prüfen nach jeder Änderung am Folgen-Modul:** `bash werkzeug/alles.sh` (OK), dann `werkzeug/vorlagen/folgen_durchlauf.js` (alle Folgen bei 420 px; Aufruf steht im Dateikopf; muss „Probleme 0 … JS-Fehler 0“ melden). Bisher nur im Browser-Test geprüft, nicht am echten iPhone/iPad/Android.

**Nächste Schritte – erst nach Toms Wunsch, je Punkt eine eigene Sitzung:**
1. **Marken nachtragen**, zuerst A-01 `realtalk25` (34 Punkte): je Punkt Aussage und Daten lesen, `st` setzen (im Zweifel „teils“ oder „offen“, kein Urteil, wer Recht hat), 6–8 Punkte mit `top`, dann im Überblick `bilanz` (`zeige` 6–8) ergänzen und `st` je Themenkarte zählen. Danach Sammelstelle für Sammelstelle (A-04, A-09, A-10, A-11, A-12, A-08).
2. Bei den älteren Folgen „⚡ In Kürze“ auf vier Zeilen kürzen und passende Diagramme in die Abschnitte hängen (`dazu`).
3. A-03 Krall und die Reiter „Videos“ neu auswerten (Transkripte nötig).
4. Offene Punkte des Nehls-Videos nachrecherchieren (Liste oben).

**Wartet weiter auf Toms Freigabe:** kompakte Ampel-Übersicht im Planer (Zweig `vorschau-ampel`; vor dem Zusammenführen auf main neu aufsetzen – main ist seit 03.12. zwei Schritte weiter). Das Vorschau-Artefakt zeigt noch den Stand vom Vormittag des 03.12.

**Nicht möglich in der Sitzung vom 03.12.:** Projekt-Dokument „Selbstversorgung/ Pflanzenkunde“ aktualisieren (Werkzeug fehlte).

## Übergabe 27.11.2026 (früh)

**Live** (main e5a0029, Artefakt, Pages geprüft), Planer-Test 0 Fehler:
- **Notfall-Blatt Kurzfassung** (Schalter „Kurz · 1 Seite“ / „Ausführlich“, Standard kurz, Zustand `offen().blattLang`): `blattKurz()` in `vorrat_plus.js`, Hooks `H.blattKurzRegion` (SR 1/SR 3 Göttelborner Höhe aus `sr-ukw-*`, Anlaufstellen nur für gewählten Ort bzw. Kreis) und `H.blattErsteStunde` (erste zwei Ablauf-Gruppen) in `vorrat_notfall.js`; doppelte Nummern werden zusammengefasst. Druckprobe als PDF: Quierschied, Homburg, Saarwellingen, Merzig-Wadern und voll ausgefüllter Notfallplan je **1 Seite A4**. Vorher irrtümlich als „fehlt“ notiert – Notfall-Blatt und Ampel-Übersicht gab es schon seit 26.11.
- **BLS 4.0 für 36 Fertigprodukte** (`q: 'B'`, `bq`, alte USDA-Nummer `qu`; Ballaststoffe bleiben USDA), Werte `vorrat_belege/bls_fertigprodukte.json`, Skript `vorrat_belege/tools/bls_fertig.py`, Bericht `BLS_ABGLEICH.md` Abschnitt 3. **Dinkelmehl getrennt:** `dinkelmehl` = Type 630 (BLS C234000), neu `dinkelvk` = Dinkel-Vollkorn (USDA). Katalog jetzt 158.
- Radio-Hinweis in „Region“ nennt jetzt die SR-Frequenzseiten statt Wikipedia.

**Nachtrag 02.12.2026 (live):** Rezept R-23 `rotkohlnudeln` „Rotkohl-Nudel-Auflauf mit Frischkäse-Soße“ nach neun Bildschirmfotos (mix-dich-gluecklich.de; Titel der Vorlage nicht sichtbar, Arbeitstitel; Schritte 1, 2, 8 der Vorlage und Thermomix-Variante fehlen auf den Fotos, Kirschmarmelade-Schritt als ❓). Fünf Reiter wie R-22; „Was drin steckt“ als Nährwert-Überschlag aus BLS 4.0 (keine Angaben in der Vorlage). Zeichnungen `werkzeug/z_rotkohlnudeln.js`, Generator `werkzeug/gen/rezepte/gen_rotkohlnudeln.py`. Rezepte untereinander lassen sich nicht verlinken (kein Link-Typ) – als Text „(R-20)“ genannt.

**Nachtrag 02.12.2026 abends (live):** Rezept R-24 `dinkelkaltofen` „Dinkelbrot mit Kernen aus dem kalten Ofen“ nach drei Bildschirmfotos (cuisini-blog.de; Titel nicht sichtbar, Arbeitstitel; Garproben-Absatz abgeschnitten ❓). Aufbau wie R-23, Zeichnungen `werkzeug/z_dinkelkaltofen.js`, Generator `werkzeug/gen/rezepte/gen_dinkelkaltofen.py`. **Achtung:** `einbauen.py` ersetzt einen Eintrag mit gleicher id ohne Rückfrage – vor einem neuen Eintrag die vorhandenen ids prüfen (`dinkelvollkorn` ist R-05 und wäre fast überschrieben worden).

**Vorschau 03.12.2026:** neuer Folgen-Aufbau am Nehls-Video `grenzwerte` – am selben Tag freigegeben und live, siehe Übergabe 03.12.2026.

**Wartet auf Toms Freigabe:** kompakte Ampel-Übersicht (Zusammenfassung „x fehlt · y knapp · z gut“, am Handy zwei Kacheln nebeneinander, neue Kacheln „Nährstoffe“ und „Haltbarkeit“). Stand im Zweig `vorschau-ampel` (auf main aufgebaut) und im Vorschau-Artefakt; live mit `git merge --ff-only vorschau-ampel` (vorher ggf. auf main neu aufsetzen), einbauen, Test, Artefakt.

**Offen wie bisher:** Warn-App-Aussage des Landes (saarland.de blockt), weitere Notfalltreffpunkte, Störungsnummern weiterer Netzbetreiber, Test am echten iPhone/iPad/Android, Druck aus der installierten App am Gerät (nur im Browser-Test geprüft).

## Übergabe 26.11.2026 (später Nachmittag)

**Alles ist live** (main, Artefakt, Pages geprüft). Planer-Test 0 Fehler. Toms Vorgabe: **nur lizenzfreie Daten** (gemeinfrei, CC0, CC BY, amtlich) – ODbL/CC BY-SA nicht.

Erledigt zusätzlich zum Stand „nachmittags“ (Toms „Mach alles fertig“):
- **BLS 4.0** (MRI, CC BY 4.0, Namensnennung „Max Rubner-Institut (2025): Bundeslebensmittelschlüssel (BLS), Version 4.0, DOI 10.25826/Data20251217-134202-0“, Werte ausgewählt/gerundet): fehlende Mikronährstoffe bei 29 Lebensmitteln (Brot, Nudeln, Reis, Mehl, Öle, Fette, Würstchen, Pflanzendrinks …) ergänzt, Katalogfeld `bq` = BLS-Code; nicht übernommen Kaffee, Tee, Wasser, Reis-Zink. Abgleich aller 157 Einträge in `vorrat_belege/bls_abgleich.json` + `BLS_ABGLEICH.md` (109 Abweichungen > 25 %, v. a. Folat, Eisen, Ballaststoffe – nur dokumentiert, Werte nicht ersetzt).
- **Region Saarland:** Störungsnummern VSE, Pfalzwerke Netz, KEW, Stadtwerke Saarlouis, Völklingen, Homburg, St. Ingbert, Dillingen, Merzig, Bexbach, Sulzbach; Leuchttürme Saarwellingen (3 Feuerwehrgerätehäuser); SR-UKW je Sender laut sr.de (ersetzt den Wikipedia-Eintrag `w-ukw`); Ministerium heißt „Ministerium für Inneres, Bauen und Sport“ (`z-oberste`); Warnwege der Kreise RV, NK, MZG. Neue Orte in `REGION_OBER`. Unabhängige Gegenprüfung der Nummern: siehe `vorrat_belege/OFFEN.md`.
- **Karte:** Heilbäder BW 34, RP 10, SH 4, MV 4 (Seeheil-/Kneipp-/Felke-Orte wie bisher weggelassen) nach dem Beihilfe-Verzeichnis Berlin (Stand 10/2026), Skript `a/prep/heilbaeder_rest.py` mit `hb_rest/daten.py` + `BERICHT.md`; Saarland hat keinen Ort mit Heilmittel-Prädikat; jetzt 152 Orte. Harz 909 km² durch NLWKN bestätigt (2.825 = Summe der drei Naturparke des Regionalverbands).

**Offen:**
1. Aussage des Landes Saarland zu Warn-Apps (saarland.de blockiert den Abruf, von Hand im Browser prüfen); WVW St. Wendel nur mit „24h-Service-Hotline“ (nicht ausdrücklich für Störungen); Erreichbarkeitszeiten bei VSE, Pfalzwerke, Homburg, Merzig, Bexbach nicht angegeben. Gegenprüfung: `vorrat_belege/GEGENPRUEFUNG_REGION.md` (17 von 19 bestätigt, Rest berichtigt), Recherche-Bericht `BERICHT_REGION.md`.
2. Notfalltreffpunkte: außer Homburg und Saarwellingen keine veröffentlichte Liste (49 von 52 Gemeinde-Seiten geprüft, Amtsblätter nicht vollständig).
3. Nicht lizenzfrei, daher dauerhaft weggelassen: Seekabel, europäische Fernwanderwege, Sonnenstunden weltweit.
4. Toms Test am echten iPhone/iPad/Android.

**Nächstes Paket (von Claude am 27.11.2026 vorgeschlagen, Toms Freigabe offen – vor dem Bau einmal fragen):**
1. **Notfallblatt zum Ausdrucken** (fehlt bisher, kein `window.print` im Planer): eine Seite mit Störungs- und Notrufnummern der gewählten Region, Anlaufstellen, SR-Frequenzen, Personen und Bedarf, Wasser/Essen in Tagen; Druck-CSS, im Artefakt ohne Download-Link.
2. **Schnell-Übersicht oben (Ampel):** Wasser/Essen in Tagen, unterdeckte Nährstoffe, bald ablaufende Vorräte (MHD), je mit Sprung zur Stelle – vorher Beispielbild ins Vorschau-Artefakt (Regel 21).
3. **Eine Quelle für Fertigprodukte:** bei verarbeiteter Ware BLS 4.0 statt USDA (Grundlage `vorrat_belege/bls_abgleich.json`, 109 Abweichungen), Grundzutaten bleiben USDA; Ballaststoffe nicht mischen (BLS misst nach neuer Methode); Dinkelmehl-Zuordnung (Vollkorn) klären.
Nicht nötig: Solar feiner als je Bundesland.

## Übergabe 26.11.2026 (nachmittags)

**Alles ist live** (main, Artefakt, Pages geprüft). Keine offene Vorschau. Planer-Test 2.854 Prüfungen, 0 Fehler; geprüft nur am Rechner in Handy-Breite.

Erledigt am 26.11.2026 nachmittags (Toms Auftrag „mach mit den offenen Punkten weiter“):
- **Planer, Nährstoffe:** Magnesium, Zink, Folat, Vitamin B12 neu; Calcium 7 bis unter 10 (900 mg) und Eisen für Kinder ergänzt. Bedarf nach den DGE-Referenzwert-Seiten (`dge.de/wissenschaft/referenzwerte/<stoff>/`, Tabellen per `curl` + `pandas.read_html` gelesen), Einträge in `naehrstoffe.json` (Ids `mg-…`, `zn-…`, `fol-…`, `b12-…`, `ca-7-10`, `fe-1-7` … `fe-13-19-w`). Zink: Wert bei mittlerer Phytatzufuhr. Gehalte aus derselben USDA-Datei wie Calcium/Eisen, Katalogfelder `mg`, `zn`, `fol` (nur „Folate, food“, ohne zugesetzte Folsäure), `b12` (gesamt minus „added“); Herkunft und Weglassungen in `vorrat_belege/usda_mikro.json`. Code: `MIKRO`, `mikroBedarf`, `naehrLeer` in `vorrat_notfall.js`.
- **Planer, Solar:** Standortwahl je Bundesland (PVGIS 5.3 für 16 Landeshauptstädte, Rohdaten `vorrat_belege/pvgis/laender/<land>_<30|60|90|ost|west>.json`), Aufstellung zusätzlich Ost/West (30°). Beleg `pv-orte` in `strom.json` (Feld `orte`); ohne Wahl gilt das Bundesland aus „Region“, sonst Saarland. `pv-monat` (Saarbrücken) bleibt als Rückfall.
- **Karte:** Winterhärtezone aus dem ungerundeten Kreismittel (DWD-Kette neu gerechnet, Werte gleich; sechs Kreise neue Zone, Nachtrag in `a/prep/klima_de/PRUEF.md`). 79 Welterbestätten ohne deutsche Wikidata-Bezeichnung mit eigener Übersetzung (Feld `n_wd` = Wikidata-Name), Nr. 803 heißt „Las Médulas“.

**Offen:**
1. Karte: Seekabel, europäische Fernwanderwege, Sonnenstunden weltweit (keine freien Daten); Heilbäder BW, RP, SL, SH, MV; Harz-Fläche klären.
2. Planer: Notfalltreffpunkte außer Homburg; Störungsnummern VSE, Pfalzwerke, KEW, weitere Stadtwerke; Abgleich der Nährwerte mit BLS 4.0; KATWARN-Aussage des Landes; amtliche SR-Frequenzliste; Solar feiner als je Bundesland (nur bei Bedarf).
3. Toms Test am echten iPhone/iPad/Android.
4. Älteres wie in „Übergabe 26.11.2026 (10 Uhr)“, Punkt 4.

## Übergabe 26.11.2026 (mittags)

**Alles ist live** (main, Artefakt, Pages geprüft). Keine offene Vorschau.

Erledigt am 26.11.2026 (Karten-Lücken, Toms Auftrag „mach mit den Karten-Lücken weiter“):
- **Klima je Landkreis** (Felder in `kreise.json`, DWD 1991–2020, CC BY 4.0): Sonnenstunden und Globalstrahlung (Jahr + 12 Monate, Monatsbalken in der Kreis-Info), Frosttage, Winterhärtezone (USDA, aus 327 Stationen JA_MX_TN, Regression auf Januar-Tmin-Raster + IDW; Kreuzvalidierung 0,82 K). Neue Kreis-Ebenen `kreise_sonne`, `kreise_strahl`, `kreise_zone`, `kreise_frost` (THK.kreise.teile; `krWert` liest beliebige Felder, `fw` formatiert, `lin` = lineare Skala). Skripte und Prüfbericht `welt_daten/themen/a/prep/klima_de/`.
- **Weltweit:** `boeden` (ISRIC SoilGrids WRB, Kategorie-Raster, 0 = keine Angabe), `sonneneinstrahlung` (NASA POWER, Jahr/Juni/Dezember; Raster-Info zeigt jetzt Werte für alle Nicht-Kategorie-Raster), `goldreserven` 157 Länder (IWF IL, RGV_REVS, kommerziell nur mit Genehmigung). Skripte `a/prep/welt_global/`.
- **Wikidata (CC0):** `welterbe_staetten` (1.273 Punkte), `naturparks` (104 = VDN), Heilbäder +43 (HE, TH, ST, BB; jetzt 100). Skripte `b/prep/wikidata/`.
- Unabhängige Gegenprüfung: `welt_daten/themen/PRUEFBERICHT_2026-11-26.md` (Pfälzerwald entfernt, Welterbe 1351 nur Mexiko, drei Gründungsjahre nach VDN).

**Merken:** `curl` erreicht jetzt opendata.dwd.de, query.wikidata.org, api.imf.org, files.isric.org, power.larc.nasa.gov.

**Offen:**
1. Karte: Seekabel (keine freie Quelle), europäische Fernwanderwege (nur ODbL), Sonnenstunden weltweit (nur Einstrahlung frei), Heilbäder BW, RP, SL, SH, MV; Winterhärte-Zonen aus ungerundeten Werten neu rechnen (15 Grenzlagen); Harz-Fläche klären; Welterbe ohne deutschen Namen (89).
2. Planer: Punkte wie in der Übergabe 26.11.2026 (10 Uhr) darunter, Punkt 2. Idee: Solar im Planer für andere Kreise aus `strahl_m` (nur waagrecht – Umrechnung auf Neigung bräuchte PVGIS).
3. Toms Test am echten iPhone/iPad/Android.
4. Älteres wie darunter, Punkt 4.

## Übergabe 26.11.2026 (10 Uhr)

**Alles ist live** (main `8f2feed` plus dieser Handbuch-Stand, Artefakt, Pages geprüft). Keine offene Vorschau. Planer-Test: 2.770 Prüfungen, 0 Fehler. Geprüft nur am Rechner in Handy-Breite, nicht am echten Gerät. Die Zweige `vorschau3`, `vorschau4`, `vorschau5`, `welt-vorschau` sind überholt (Tom kann sie löschen).

Toms Auftrag (26.11.2026): „Mach nach und nach alles fertig und achte auf Übersichtlichkeit“; wichtig waren ihm Solarertrag und Nährstoff-Check. Erledigt am 26.11.2026 zwischen 08 und 10 Uhr:
- **Planer-Angaben geklärt:** Giftnotruf fürs Saarland ist Mainz 06131 19240 (Homburg endete am 31.03.2021); energis-Netzgesellschaft Strom 0681 4030-2611, Gas -2610, Wasser -2613 (Heusweiler nennt noch 9069-…, steht als Hinweis dabei); Warn-Apps im Landkreis St. Wendel (NINA, KATWARN, BIWAPP); SR 1 88,0 und SR 3 95,5 MHz nach Wikipedia, als „nicht amtlich“ gekennzeichnet (vorher bewusst keine Frequenzen – Tom wurde gefragt, ob er das so will, Antwort steht aus).
- **Übersichtlichkeit:** Unterseiten ohne Einleitung und Bild (Klasse `vr-unter`, gesetzt in `zeichnen()`), Beispiel-Hinweis dort einzeilig, Reiter-Leiste läuft am Rand aus, Aufklapp-Zeilen `.vr-mehr` als Listenzeilen mit Pfeil. CSS-Ergänzungen stehen am Ende von `vorrat.css`, vor `/* VORRAT-ENDE */` (dahinter darf nichts stehen, sonst bricht `vorrat_einbauen.py` ab).
- **Sparsamer Speiseplan:** `planSparsam` sucht in Halbschritten den größten Anteil, den alle Tage erreichen (nie unter 60 %).
- **Solarertrag je Monat:** Strom & Wärme rechnet für den gewählten Monat (`st.monat`, leer = aktueller Monat) und die Aufstellung (`st.neig` 30/60/90). Werte: PVGIS 5.3, Saarbrücken 49,234° N 6,996° O, 1 kWp, Süd, 14 % Verluste, PVGIS-SARAH3 2005–2023; Jahr 1.077 / 1.019 / 751 kWh je kWp. Beleg `pv-monat` in `strom.json` (Felder `monate`, `neigung`, `streuung`, `jahr`), Rohdaten `vorrat_belege/pvgis/sb_*.json`, Code `solarMonate/solarMonat/solarWhTag/solarHTML` in `vorrat_notfall.js`.
- **Nährstoff-Check mit Calcium und Eisen:** Katalogfelder `ca`/`fe` (mg je 100 g) aus USDA SR Legacy über `q` bzw. `vq`; Herkunft und Weglassungen in `vorrat_belege/usda_calcium_eisen.json`. Ohne Wert (zählt mit 0, Anteil wird angezeigt): US-angereicherte Ware (Weißmehl, Nudeln, Eiernudeln, Reis, Grieß nur Eisen), US-Backwaren und Cornflakes, Tofu (Calcium), Babybrei, 17 Einträge ohne USDA-Nummer. Bedarf: `calciumBedarf` (7 bis unter 10 Jahre ohne belegten Wert), `eisenBedarf` (nur Erwachsene; Frauen bis 50 der höhere Wert – Annahme, in der App als [Ergänzung]).
- „Was ist neu“ hat dazu einen Eintrag vom 26.11.2026.

**Merken für die Arbeit:**
- `curl` aus der Shell erreicht `re.jrc.ec.europa.eu` (PVGIS) und `fdc.nal.usda.gov` (USDA-Datei `FoodData_Central_sr_legacy_food_csv_2018-04.zip`). WebFetch auf Adressen, die nicht aus einer Suche stammen, braucht Toms Freigabe und bleibt liegen, wenn er nicht da ist. Bei neuen Datenquellen deshalb zuerst `curl` probieren.
- Auf `main` kann zwischendurch ein fremder Commit liegen (26.11.: „Sicherheit: Prüf-Action nur mit Leserechten“, `.github/workflows/pruefen.yml`). Vor dem Push `git fetch` und bei Bedarf `git rebase origin/main`.
- Artefakt-Veröffentlichung meldet eine Warnung zu Download-Links; sie ist bekannt (Sicherung im Artefakt nur als Text).

**Offen, Reihenfolge nach Toms Wunsch („mach mit den anderen Punkten weiter“):**
1. **Karten-Themen, Lücken** (nicht begonnen): Sonnenstunden (DWD-Daten per `curl` versuchen), Böden, Winterhärtezonen, Seekabel, europäische Fernwanderwege, Naturparks; Heilbäder nur vier Bundesländer; Goldreserven nur 22 Länder; Welterbe nur Anzahl je Land. Nur freie Lizenzen (Skill-Regel 26).
2. **Planer:** Notfalltreffpunkte außer Homburg (zwei Suchen ohne Fund); Störungsnummern VSE, Pfalzwerke, KEW, weitere Stadtwerke (keine eigene Quelle gefunden; Branchenbuch-Nummern nicht übernehmen); Solar für andere Orte und Ost/West; weitere Nährstoffe (Magnesium, Zink, Folat, B12: Gehalte lägen in derselben USDA-Datei, es fehlen belegte Bedarfswerte in `naehrstoffe.json`); Abgleich der Nährwerte mit BLS 4.0; Calcium-Bedarf 7 bis unter 10 Jahre, Eisen-Bedarf für Kinder; Aussage des Landes zu KATWARN; amtliche SR-Frequenzliste. Einzelheiten in `vorrat_belege/OFFEN.md` (Nachtrag 26.11.2026).
3. **Toms Test am echten iPhone/iPad/Android** (Karte und Planer) – Rückmeldung abwarten.
4. **Älteres:** fünf angekündigte YouTube-Transkripte (Zielort beim Hochladen erfragen), animiertes Intro, Projekt-Dokument (Werkzeug fehlte auch in dieser Sitzung); übrige Punkte im Abschnitt direkt darunter.

Arbeitsweise steht im Skill `quellwissen` (Regeln 25 und 26, „Häufige Fehler“).

## Übergabe 26.11.2026 (früh, 08 Uhr)

**Alles ist live** (main, Artefakt, Pages geprüft; zuletzt 26.11.2026 08:07 Uhr). Es gibt keine offene Vorschau. Die Zweige `vorschau3` und `welt-vorschau` auf GitHub sind überholt (Tom kann sie löschen). App-Größe 14,0 MB.

Neu seit 25.11.2026 (Einzelheiten im Abschnitt „Übergabe 25.11.2026“ direkt darunter und in den Pflege-Abschnitten):
- **Weltkarte, Details:** rund 33.000 Orte mehr (GeoNames, Einwohner Stand 2020), Fluss-, See- und Landschaftsnamen, Gliedstaaten, Verkehr-Ebenen – `welt_daten/welt_detail.json`.
- **Weltkarte, 31 Themen:** Knopf „Themen“ (Natur, Himmel, Deutschland, Menschen, Geschichte, Wirtschaft, Politik), Info-Karte mit Quelle und Stand, Filter (Jahr, Betreiber, Kraftwerksart), umstrittene Gebiete neutral schraffiert. Daten `welt_daten/themen/a|b/fertig/*.json` → `python3 -I werkzeug/welt_daten/prep/themen_holen.py` → `welt_daten/welt_themen.json`. Prüfbericht `welt_daten/themen/b/fertig/PRUEFBERICHT.md`.
- **Vorrat & Blackout-Planer** (`#vorrat`): Übersicht mit Ampeln; Gruppen Vorrat · Haushalt & Plan · Notfall; 157 Lebensmittel, 80 Gerichte; Notfall-Blatt, Ablauf, Wasser, Strom & Wärme, Mindestbestand, Speiseplan nach Mahlzeiten, Vergleich, Kosten, Startvorlage, Lagerorte, Kalender, Strichcode, QR, weitere Bestände, Garten/Eingemachtes, Nährstoff-Check, Notfallplan, Kochen ohne Strom, Region Saarland. Code `vorlagen/vorrat*.js`, Belege `vorlagen/vorrat_belege/fakten/*.json` (+ `QUELLEN.md`, `OFFEN.md`, `PRUEFBERICHT.md`). Nach Änderung an Belegen: `python3 werkzeug/vorlagen/vorrat_fakten_bauen.py && python3 werkzeug/vorlagen/vorrat_einbauen.py && node werkzeug/vorlagen/vorrat_test.js && bash werkzeug/alles.sh`.

Offen (nichts davon ist begonnen):
- **Test auf echtem iPhone/iPad/Android** für Karte (Tempo, Themen-Auswahl) und Planer – bisher nur Software-Darstellung. Toms Rückmeldung abwarten.
- **Planer, zu klären:** Giftnotruf Homburg 06841 19240 (nicht mehr in der BfR-Liste; in der App nur als ältere Angabe), KATWARN im Saarland, amtliche SR-UKW-Frequenzen, Notfalltreffpunkte außer Homburg, Störungsnummern weiterer Netzbetreiber (VSE, Pfalzwerke, KEW …), Solarertrag je Monat, BBK-Originale im Browser gegenlesen (geprüft an inhaltsgleichen Kopien). Ungeprüft: `ausruestung.json`, Felder des Notfallplans, Treffpunkte. Kochkiste: keine Quelle belegt, ob 2–3 Stunden Nachgaren mit „mindestens 60 °C“ zusammenpasst (Hinweis steht in der App).
- **Planer, mögliche Verbesserungen:** Speiseplan streckt den Vorrat noch nicht ganz gleichmäßig; Strichcode/QR mit Kamera nur Android; Nährstoff-Check nur Energie, Eiweiß, Ballaststoffe, Vitamin C; im Artefakt kein Drucken und keine Dateien.
- **Themen, Lücken:** Sonnenstunden, Böden, Winterhärtezonen, Seekabel, europäische Fernwanderwege, Naturparks; Welterbe nur Anzahl je Land (UNESCO verlangt Genehmigung für Einzelstätten); Heilbäder nur vier Bundesländer; Goldreserven nur 22 Länder; rund 156 Kernkraftwerk-Standorte und 66 Stützpunkte beim aktuellen Status nicht einzeln belegt; 3D-Scheibe nutzt eigene Sternliste. Für ein verkauftes Buch: IWF-Daten (Staatsschulden) brauchen bei kommerzieller Nutzung eine Genehmigung.
- **Älteres, weiter offen:** fünf YouTube-Transkripte von Tom angekündigt (Befehle genannt für KbYygB1Xuzs, XZR_ALfpAKo, enMBAeISiuc, ymHJ7rUpysE, 5B1U-6e-hYI – Zielort beim Hochladen erfragen); animiertes Intro (Higgsfield prüfen, sonst Remotion); Projekt-Dokument nicht aktualisiert (Werkzeug fehlte); restliche Punkte aus den älteren Übergaben unten.

Arbeitsweise, die sich bewährt hat, steht im Skill `quellwissen` (Regeln 25 und 26, „Häufige Fehler“).

## Übergabe 25.11.2026
- Live seit 25.11.2026 nachmittags (Toms „stell das schon mal online“): Seite **Vorrat & Blackout-Planer** (`#vorrat`; Abschnitt „Vorrats-Planer pflegen“) und **Weltkarte mit Detaildaten** (`welt_daten/welt_detail.json`, Abschnitt „Weltkarte“). Beides in „Was ist neu“.
- In Arbeit, noch NICHT live: rund 31 **Themen-Ebenen** für die Karte (Natur, Himmel, Deutschland, Menschen, Geschichte, Wirtschaft, Politik) und neutrale Kennzeichnung umstrittener Gebiete. Daten liegen geprüft unter `werkzeug/welt_daten/themen/a|b/` (`fertig/*.json`, `prep/`, `EINBAU.md`, `QUELLEN.md`, `OFFEN.md`, `b/fertig/PRUEFBERICHT.md`). Einbau im Zweig `welt-themen` (Hol-Skript `welt_daten/prep/themen_holen.py` → `welt_themen.json`, eingebettet als `#weltthemen`). Erst Vorschau-Artefakt, live nach Toms „Veröffentliche“.
- Fehlt bei den Themen mangels freier Daten: Sonnenstunden, Böden, Winterhärtezonen, Seekabel, europäische Fernwanderwege, Naturparks; Welterbe nur Anzahl je Land (UNESCO verlangt Genehmigung für Einzelstätten); Heilbäder erst 57 Orte (neun Bundesländer fehlen); Goldreserven nur 22 Länder. Für ein verkauftes Buch: IWF-Daten (Staatsschulden) brauchen bei kommerzieller Nutzung eine Genehmigung.
- Planer-Ausbau vom 26.11.2026 (in `vorschau3`, noch nicht live): alle 20 Punkte – Übersicht mit Ampeln, Gruppen Vorrat · Haushalt & Plan · Notfall, Notfall-Blatt (Druck), Ablauf, Wasser, Strom & Wärme, Mindestbestand, Speiseplan nach Mahlzeiten, Vergleich, Kosten, Startvorlage, Lagerorte, Kalender (.ics), Strichcode (Kamera nur Android), QR, weitere Bestände, Garten/Eingemachtes, Nährstoff-Check, Notfallplan, Kochen ohne Strom, Region Saarland. Dateien `vorlagen/vorrat.js`, `vorrat_plus.js`, `vorrat_notfall.js`, `vorrat_qr.js`, `vorrat_fakten.js` (gebaut mit `vorrat_fakten_bauen.py` aus den Belegen in `vorlagen/vorrat_belege/fakten/*.json`; dort auch `QUELLEN.md`, `OFFEN.md`). Belege geändert → `python3 werkzeug/vorlagen/vorrat_fakten_bauen.py && python3 werkzeug/vorlagen/vorrat_einbauen.py`. Offen laut `OFFEN.md`: SR-Frequenzen, Notfalltreffpunkte außer Homburg, Störungsnummern weiterer Netzbetreiber, Solarertrag je Monat.
- Alles vom 25./26.11. ist seit 26.11.2026 07:35 Uhr live (Toms „Veröffentliche“). Die Planer-Belege (Wasser, Wärme/Kochen, Ablauf, Strom, Nährstoffe, Notrufnummern) wurden danach unabhängig gegen die Quellen geprüft und korrigiert nachgezogen (`vorlagen/vorrat_belege/PRUEFBERICHT.md`). Noch zu klären: Giftnotruf Homburg 06841 19240 (nicht mehr in der BfR-Liste, in der App nur als ältere Angabe), KATWARN im Saarland, BBK-Originale im Browser gegenlesen (geprüft an inhaltsgleichen Kopien), ungeprüft blieben Treffpunkte, Familienplan-Felder, `ausruestung.json`. Eigene Zusätze in den Belegen tragen „[Ergänzung]“.
- Planer-Feinschliff vom 25.11. abends (in `vorschau3`, noch nicht live): „Essen reicht“ zählt volle Tage aus machbaren Mahlzeiten (Kalorien-Reichweite klein daneben), Portionen nach Bedarf (1 Portion = Mahlzeit bei 2.200 kcal Tagesbedarf), Höchstmengen im Speiseplan, App-Suche findet die Seite, im Artefakt nur „Als Text kopieren“. Offen: Speiseplan streckt den Vorrat nicht gleichmäßig; Auffüllen nimmt teils Konserven pur. Karte: nur mit Software-WebGL geprüft, echtes iPhone/iPad offen; GeoNames-Einwohner Stand 2020.
- Bewährt am 25.11.: je Paket ein Helfer in eigener git-Arbeitskopie (nur `werkzeug/` einchecken), Daten-Sammeln getrennt vom Einbau, unabhängige Gegenprüfung der Daten; Helfer sollen ihren Bericht zusätzlich in eine Datei schreiben (Rückmeldungen können verloren gehen) und gruppenweise committen.

## Übergabe 15.11.2026
- Live seit 15.11.2026: Rezept R-22 `roggenvollkorn` „Roggen-Vollkornbrot mit Kernen“ (nach fünf Bildschirmfotos von Tom, Pinterest genussglück.design.block). Fünf Reiter: Rezept, Tipps & Varianten, Warum es klappt, **Was drin steckt** (neu bei Rezepten: Angaben der Vorlage neben Nährwertangaben/Fachstellen, Balken „Ballaststoffe je 100 g“, Werte fürs Brot sind eigener Überschlag), Quellen. Zeichnungen `werkzeug/z_roggenvollkorn.js`, Generator `werkzeug/gen/rezepte/gen_roggenvollkorn.py`. Storl/Nehls nicht eingewoben (nichts Belegtes passend). Reiter-Adresse fürs Foto: `#r-<id>-<reiter>`.
- Offen von Tom angekündigt: vier YouTube-Transkripte (Befehle am 15.11. genannt: KbYygB1Xuzs, XZR_ALfpAKo, enMBAeISiuc, ymHJ7rUpysE) – Zielort beim Hochladen erfragen; animiertes Intro (Higgsfield im neuen Chat prüfen, sonst Remotion).
- Stand 14.11. (weiter gültig):
- Live seit 14.11.2026: Welt-Ansichten überarbeitet (Toms Wunsch „schöner, präziser, viel detaillierter“). Globus/Karte/Scheibe: Land-Wasser aus Vektormaske (Natural Earth, `welt_daten/welt_fein.json`, Aufbereitung `welt_daten/prep/welt_fein_prep.py`), Höhenbild 4096×2048, 10m-Flüsse und -Grenzen, rund 6.000 Städte mehr, 450 Seen, Schalter Gradnetz und Breitenkreise, Maßstab/Zoom/Koordinaten; 2D-Scheibe mit Außenring (Längengrade, 24 Stunden), Sonnen- und Mondbahn, Kompass. 3D-Scheibe: Eisklippe, Eisberge, fünf Varianten „Hinter der Eiswand“ (Kuppelrand, Wasser über der Feste, Weitere Länder, Endloses Eis, Säulen), Kamera-Sprünge. Einzelheiten im Abschnitt „Weltkarte“.
- Entstanden mit zwei Helfern in getrennten Arbeitskopien (Zweige `welt-karte`, `welt-3d`, zusammengeführt in `welt-vorschau` → main); Aufträge lagen im Scratchpad. Bewährt: getrennte git-Arbeitskopien, Helfer checken nur `werkzeug/` ein, gebaut wird nach dem Zusammenführen.
- Offen: Test auf echtem iPad/Android (nur Software-WebGL geprüft; bei Rucklern Wolken/Auflösung/Städtezahl drosseln); Belege in den neuen 3D-Texten nicht einzeln nachgeprüft; Säulen schlicht, Eisgürtel bei „Weitere Länder“ glatt, Eiswand aus der Nähe plattenartig; mit neuerem three.js (per HTTP) ist die 3D-Scheibe abseits der Sonne dunkler; Bundesländer-Flächen ohne Zuschnitt auf die feine Küste. Sonst wie „Übergabe 12.11.2026 (später Abend)“; Wunsch animiertes Intro steht noch aus.

## Vorrats-Planer pflegen (seit 25.11.2026)
- Seite `#vorrat` „Vorrat & Blackout-Planer“ (Modul `window.QWVorrat`). Quelle: `werkzeug/vorlagen/vorrat.js` + `vorrat.css`, Zeichnung `werkzeug/z_vorrat.js` (`vorrat_bild`). Nie direkt im `<script id="vorrat-modul">` der Quelle ändern.
- Einbau (auch in eine frische Quelle, beliebig oft): `python3 werkzeug/vorlagen/vorrat_einbauen.py` → setzt CSS (Marker `/* VORRAT-ANFANG/ENDE */`), Modul, Zeichnung (Marker `/* Z-VORRAT-… */`), Route `#vorrat`, `vorratSeite()`, Kachel oben auf `#rechner`, Zeile im Blatt „Mehr“ und den Verweis in Teil S → „Sammeln & Küche“. Danach `node werkzeug/vorlagen/vorrat_test.js` („Fehler: 0“) und `bash werkzeug/alles.sh`.
- Neu in `QW_KONFIG`: Gruppen dürfen `links:[{t, h, i, k}]` haben (Verweise auf Werkzeug-Seiten; erscheinen auf Startseite und Teil-Seite).
- Speicher: `localStorage` `qw_vorrat_v1` (Personen, Tiere, Lage, Lager, eigene Lebensmittel, Haken). Sicherung als Datei oder Text (JSON `{app, v, datum, daten}`); `pruefeStand()` verwirft Unbekanntes.
- Tabellen oben in `vorrat.js`: `GRUPPEN` (BLE-Vorratstabelle, g je Person/10 Tage/2.200 kcal), `KATALOG` (157 Lebensmittel: k/e/f/c je 100 g, `q` Quelle A = App-Nährwertliste, U<fdc_id> = USDA SR Legacy; `ko` braucht Kochen, `w` Kochwasser ml/100 g, `z` min, `h`/`ht` Haltbarkeit, `p` Packungen, `st` g/Stück, `x` Umrechnung auf BLE-Menge), `DGE_E` (Energie-Richtwerte), `eiweissProKg`, `GERICHTE_ROH` (68 Gerichte, darunter einfache Grundgerichte wie Nudeln mit Öl, Brühreis, Salzkartoffeln: Zutat `'id|id2*3'`, Gramm für die ganze Menge, optional), `CHECK` (BBK-Checkliste), `HALTB`, `QUELLEN`.
- Seit 25.11.2026 (Feinschliff): **„Essen reicht“ = alltagsnahe Rechnung** `alltag()` – der Speiseplan läuft Tag für Tag (bis 90 Tage), 3 Mahlzeiten + bis zu 2 kalte Zwischenmahlzeiten, Auffüllen nur mit pur Essbarem bis `auffuellMax()` je Portion und Tag (z. B. Milch 250 ml, Nüsse 50 g); gezählt werden die vollen Tage (≥ 90 %) vor dem ersten knappen Tag. Die reine Kalorien-Reichweite `reichweite()` steht klein daneben. Diagramm = Tagesdeckung in %, Kopfzeile, „Fehlt noch“, Kartuschen und der Speiseplan nutzen dieselbe Rechnung (Zwischenspeicher `MEMO`).
- Portionen nach Bedarf: 1 Portion = Mahlzeit für 2.200 kcal Tagesbedarf (`PORTION_KCAL`); Haushalt = Summe kcal / 2.200 (`portionenHaushalt`). Gilt für „geht jetzt“, „Gekocht“ (Schritt 0,5) und Speiseplan.
- Sicherung als Datei nur, wenn `dateiMoeglich()` (nicht im Rahmen/Claude-Artefakt); sonst nur Text kopieren/einfügen mit Hinweis. App-Suche: Einbau-Skript setzt `/* VORRAT-SUCHE */ add(…)` vor `function suchen(q)`.
- Rechnung: Erwachsene ab 18 Mifflin-St Jeor × PAL 1,4/1,6/1,8, Kinder DGE-Tabelle; Wasser 2 l/Person/Tag (BBK) + Tiere + Waschwasser. Reichweite Tag für Tag: bei „Strom weg“ Kühlware nur Tag 1, Gefriergut Tag 1–2; Fett/Zucker/Zutaten höchstens 30 % je Tag (`ZUTAT_ANTEIL`); Babynahrung zählt nicht mit.
- Jährlich prüfen: BLE-Vorratstabelle (ernaehrungsvorsorge.de, derzeit © 2024: 3,3 · 4,0 · 2,5 · 2,5 · 1,2 · 0,33 kg, 20 l), BBK-Ratgeber (derzeit 2. Aufl. 11/2025), DGE-Referenzwerte Energie/Protein, Stand-Angaben der Verbraucherzentrale-/BZfE-Seiten in `QUELLEN` und im Bereich „Haltbarkeit“.
- Lücken: Weizenkörner nutzen USDA „Wheat“-Werte (Dinkel seit 27.11.2026 getrennt: Type 630 nach BLS, Vollkorn nach USDA); Packungsgrößen, Kochwasser und Kochzeiten sind übliche Angaben (Richtwerte).
- **Ausbau 26.11.2026 (zwei Stufen):** Das Modul besteht jetzt aus fünf Dateien, die das Einbau-Skript in dieser Reihenfolge in ein `<script id="vorrat-modul">` setzt: `vorrat.js` (Kern, Navigation, Schnittstelle `QWVorrat._i` mit `HAKEN`), `vorrat_qr.js` (qrcode-generator 2.0.4, MIT, minifiziert), `vorrat_plus.js` (Stufe 1: Übersicht mit Ampeln, Notfall-Blatt/Druck, Vergleich, Kosten/Etappen, Startvorlage nach BLE, Kalender .ics, Strichcode + Open Food Facts auf Knopfdruck, QR-Übertragung, Bestände, Garten & Eingemachtes), `vorrat_fakten.js` (Belege, **erzeugt**), `vorrat_notfall.js` (Stufe 2: Ablauf, Wasser, Strom & Wärme, Kochen ohne Strom, Notfallplan, Region, Nährstoff-Check). CSS bleibt in `vorrat.css`.
- **Belege neu bauen:** `python3 werkzeug/vorlagen/vorrat_fakten_bauen.py <ordner-mit-json>` (Format je Datei `{thema, stand, eintraege:[{id,titel,text,wert,einheit,warnung,quelle:{t,u,stand}}], quellen, hinweis}`; Zusatzfelder wie `abschnitt`, `kategorie`, `feldtyp`, `gebiet` bleiben erhalten). In der App nur Inhalte aus diesen Dateien, jede Angabe mit Quelle und Stand; `hinweis` ist Bau-Information und wird nicht angezeigt; `technik` erscheint nicht unter „Quellen“.
- Navigation: `NAV` (Gruppen Übersicht · Vorrat · Haushalt & Plan · Notfall) und `TABNAME`; ein Bereich erscheint nur, wenn `BEREICH[id]` existiert. Speicherstand Fassung 2 (`v: 2`): `pruefeStand()` stellt Fassung 1 beim Laden um (Orte, neue Felder, Start „Übersicht“).
- Neue Rechnungen: Speiseplan nach Mahlzeiten (`MAHLZEITEN` 25 · 35 · 30 · 10 %), „sparsam“ (`planSparsam`, nie unter 60 %), Auffüllen nur mit `auffuellOk()`; Lagerorte `S.orte` mit Typ v/k/t; Mindestbestand `it.min` → `ampel()`/`nachkauf()`; Notquellen `WQ` in `wasser()`; Kochkisten-Gerichte (Art `kiste`, Beleg BZfE 03.01.2023). Katalog hat jetzt `b` (Ballaststoffe) und `vc` (Vitamin C, USDA SR Legacy; bei App-Einträgen über `vq`).
- Jährlich zusätzlich prüfen: Beleg-Dateien neu recherchieren und bauen (BBK-Ratgeber, Verbraucherzentrale, DGE-Referenzwerte Vitamin C/Ballaststoffe, Stiftung-Warentest-Werte zu Powerbanks, Region Saarland: Störungsnummern und Anlaufstellen ändern sich), Lizenz/Abfragegrenzen von Open Food Facts, qrcode-generator-Version.
- Offen/eingeschränkt: Kamera-Scan nur, wo `BarcodeDetector` das Format meldet (nicht Safari auf iPhone/iPad – dort Nummer abtippen bzw. QR mit der Kamera-App lesen und als Text einfügen); Open Food Facts verlangt einen eigenen User-Agent, den ein Browser nicht setzen kann; Drucken und Dateien gehen im Claude-Artefakt nicht (Hinweis statt Knopf); Solar nur Jahresmittel; Radio-Frequenzen Saarland fehlen (nicht amtlich prüfbar).
