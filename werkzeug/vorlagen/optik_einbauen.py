"""Optik-Modul einbauen (wiederholbar): CSS und JS aus optik.css/optik.js, dazu einmalig die Haken im Hauptprogramm.
Aufruf aus dem Repo-Hauptordner: python3 werkzeug/vorlagen/optik_einbauen.py"""
import os, re
Q = os.environ.get('QW_Q', 'quelle/gruenwissen.html'); h = open(Q).read()
css = open('werkzeug/vorlagen/optik.css').read().strip(); js = open('werkzeug/vorlagen/optik.js').read().strip()
if '/* OPTIK-ANFANG */' in h: a = h.index('/* OPTIK-ANFANG */'); e = h.index('/* OPTIK-ENDE */') + 16; h = h[:a] + css + h[e:]
else: k = h.index('<script id="qw-konfig">'); i = h.rindex('</style>', 0, k); h = h[:i] + css + '\n' + h[i:]
blk = '<script id="optik-modul">\n' + js + '\n</script>\n'; m = re.search(r'<script id="optik-modul">.*?</script>\n', h, re.S)
if m: h = h[:m.start()] + blk + h[m.end():]
else: i = h.index('<script id="kurs-modul">'); h = h[:i] + blk + h[i:]
HAKEN = [
 # Schrift-Ebene
 ("d.fig=FIG; return cache[id]=d; };", "d.fig=FIG; d.lagen=QWOptik.trennen(d.svg); return cache[id]=d; };"),
 ("${stift?`<g filter=\"url(#st${d.fig})\">${inner}</g>`:inner}</svg>`;", "${stift?(d.lagen?`<g filter=\"url(#st${d.fig})\">${d.lagen.bild}</g><g class=\"schrift\">${d.lagen.schrift}</g>`:`<g filter=\"url(#st${d.fig})\">${inner}</g>`):inner}</svg>`;"),
 ("return `<figure class=\"illu${d.breit?' illu-breit':''}\">${svgTag(d,d.svg,'Zeichnung: '+(titel||id),true)}${d.leg.length?`<ol>${d.leg.map(l=>`<li>${esc(l)}</li>`).join('')}</ol>`:''}<figcaption>Zeichnung: Quellwissen</figcaption></figure>`; },",
  "const bild=svgTag(d,d.svg,'Zeichnung: '+(titel||id),true); return `<figure class=\"illu${d.breit?' illu-breit':''}${d.leiste?' illu-leiste':''}\">${d.leiste?`<div class=\"leiste-roll\" style=\"--n:${d.leiste}\">${bild.replace('<svg ','<svg class=\"lz\" ')}</div>`:bild}${d.leg.length?`<ol>${d.leg.map(l=>`<li>${esc(l)}</li>`).join('')}</ol>`:''}<div class=\"illu-fuss\">${QWOptik.knopf()}<figcaption>Zeichnung: Quellwissen</figcaption></div></figure>`; },\n    bild(id){ const d=get(id); return d?svgTag(d,QWOptik.ruhig(d.lagen?d.lagen.bild:d.svg),'').replace('role=\"img\" aria-label=\"\"','aria-hidden=\"true\"'):''; },"),
 ("return {vb:`0 0 ${n*150} 230`, breit:true, leg:[], svg:g}; },", "return {vb:`0 0 ${n*150} 230`, breit:true, leiste:n, leg:[], svg:g}; },"),
 # Steckbrief paarweise
 ("${p.steckbrief.map(([k,v])=>`<div><dt>", "${(P=>p.steckbrief.map(([k,v],i)=>`<div class=\"${P[i]}\"><dt>"),
 ("<dd>${inline(v)}</dd></div>`).join('')}</dl>`;", "<dd>${inline(v)}</dd></div>`).join(''))(QWOptik.paare(p.steckbrief))}</dl>`;"),
 # Reihenfolge: erst Inhalt, dann Themenbaum, Fotos, Legende
 ("  ${kopfBereich(p)}\n  ${autoBaum(p,pre)}\n  ${teil!=='A'&&teil!=='B'?fotoBereich(pre,p.fotos):''}\n  ${legende()}\n", "  ${kopfBereich(p)}\n"),
 ("${nb(vor,'bl-vor','← Vorheriges')}${nb(nach,'bl-nach','Nächstes →')}</nav>\n", "${nb(vor,'bl-vor','← Vorheriges')}${nb(nach,'bl-nach','Nächstes →')}</nav>\n  <div class=\"nachtrag\">${autoBaum(p,pre)}\n  ${teil!=='A'&&teil!=='B'?fotoBereich(pre,p.fotos):''}\n  ${legende()}</div>\n"),
 # Titelbild nicht zweimal zeigen
 ("x.bloecke.map(b=>block(b,pre,x.id)).join('')", "x.bloecke.filter((b,bi)=>!(bi===0&&x===p.reiter[0]&&b.typ==='illu'&&b.id===p.illu)).map(b=>block(b,pre,x.id)).join('')"),
 ("QWKurs.init(main); QWFolge.init(main);", "QWKurs.init(main); QWFolge.init(main); QWOptik.leisten(main);"),
 # Karten mit Bild
 ("const eintrag = e => `<article class=\"eintrag${ziel===e.id?' ziel':''}\" id=\"${pre}${e.id}\"><h3>${esc(e.titel)}</h3>", "const eintrag = e => { const mb=e.reiter&&e.illu&&IL.has(e.illu); return `<article class=\"eintrag${ziel===e.id?' ziel':''}${mb?' hat-bild':''}\" id=\"${pre}${e.id}\">${mb?`<a class=\"e-bild\" href=\"#${pre}${e.id}\" tabindex=\"-1\" aria-hidden=\"true\" data-bild=\"${esc(e.illu)}\"></a><div class=\"e-text\">`:''}<h3>${mb?`<a href=\"#${pre}${e.id}\">${esc(e.titel)}</a>`:esc(e.titel)}</h3>"),
 ("${e.stichworte?`<div class=\"liste-links\">${e.stichworte.map(s=>", "${e.stichworte?`<div class=\"liste-links\">${e.stichworte.slice(0,mb?5:99).map(s=>"),
 ("${e.reiter.map(r=>esc(r.titel)).join(', ')}</span></p>`:''}</article>`;", "${e.reiter.map(r=>esc(r.titel)).join(', ')}</span></p>`:''}${mb?'</div>':''}</article>`; };"),
 ("${gt(g,n)}<div class=\"${karten?'teilkarten':'stack'}\">", "${gt(g,n)}<div class=\"${karten?'teilkarten':'stack raster'}\">"),
 ("else liste = `<div class=\"${karten?'teilkarten':'stack'}\">", "else liste = `<div class=\"${karten?'teilkarten':'stack raster'}\">"),
 ("  const tbd=main.querySelector('.tb-auto'); if(tbd) tbd.addEventListener('toggle',()=>{ try{ localStorage.setItem('qw-tb',tbd.open?'auf':'zu'); }catch(e){} });\n  main.querySelectorAll('details.b-tafel')", "  window.QW_IL=IL; QWOptik.fuellen(main);\n  const tbd=main.querySelector('.tb-auto'); if(tbd) tbd.addEventListener('toggle',()=>{ try{ localStorage.setItem('qw-tb',tbd.open?'auf':'zu'); }catch(e){} });\n  main.querySelectorAll('details.b-tafel')"),
 # Themenbaum der Übersichtsseiten zu, weil die Karten jetzt Bilder haben
 ("  if(teil==='P') kn.forEach((n,j)=>n.i=arr[j].illu);\n  let offen=innerWidth>=700;", "  if(teil==='P') kn.forEach((n,j)=>n.i=arr[j].illu);\n  let offen=false;"),
 # Trend-Text im Kurs-Diagramm auch bei hellen Reihenfarben lesbar
 ("function farbeTrend(r,d){ return r.hoeherGut==null?r.farbe:", "function farbeTrend(r,d){ return r.hoeherGut==null?`color-mix(in srgb,${r.farbe} 55%,var(--ink))`:"),
 # Startseite
 ("  main.innerHTML = `\n  <div class=\"stack start-kopf\">", "  const FU=QWOptik.fund(['P','S','G','R','B'].flatMap(k=>teilArr(k).filter(e=>e.illu&&IL.has(e.illu)&&(k==='P'||e.reiter)).map(e=>({e,k}))));\n  const fund = FU ? `<a class=\"karte-s fund\" href=\"#${teilPre(FU.k)}${FU.e.id}\" style=\"--tc:${TEIL[FU.k].farbe}\"><span class=\"e-bild\" data-bild=\"${esc(FU.e.illu)}\"></span><span class=\"fund-t\"><span class=\"eyebrow\">Fund des Tages · <i>${esc(TEIL[FU.k].titel)}</i></span><b>${esc(eName(FU.e,FU.k))}</b><small>${klar(FU.e.text||FU.e.kurz||'')}</small></span></a>` : '';\n  main.innerHTML = `\n  <div class=\"stack start-kopf\">"),
 ("${weiter||neu?`<div class=\"start-reihe\">${weiter}${neu}</div>`:''}", "<div class=\"start-reihe\">${weiter}${neu}${fund}</div>"),
 ("<small>${teilArr(T.k).length} Einträge</small></span></a>`).join('')}</div></section>", "<small>${teilArr(T.k).length} Einträge</small></span></a>`).join('')}<a href=\"#vorrat\" style=\"--tc:var(--sting)\"><span class=\"bu\" aria-hidden=\"true\">🥫</span><span><b>Vorrats-Planer</b><small>Vorrat &amp; Blackout</small></span></a></div></section>"),
 ("{k,farbe:r.farbe||PAL[k%PAL.length],", "{k,farbe:QWOptik.farbe(r.farbe||PAL[k%PAL.length],'kurs'),"),
 ("  window.QW_IL=IL; let MB={};", "  window.QW_IL=IL; QWOptik.fuellen(main); let MB={};"),
]
neu = 0
for a, b in HAKEN:
    if a not in h or (a in b and b in h):
        assert b in h or 'NATUR-ANFANG' in h, a[:90]; continue
    assert h.count(a) == 1 or 'n*150} 230' in a, (h.count(a), a[:110]); h = h.replace(a, b); neu += 1
if "placeholder='Suchen'" not in h and '/* suche-kurz */' not in h:
    a = "route();\n})();\n</script>"; assert h.count(a) == 1
    h = h.replace(a, "/* suche-kurz */ { const s=document.getElementById('sucheingabe'), l=s&&s.placeholder, f=()=>{ s.placeholder=innerWidth<620?'Suchen':l; }; if(s){ f(); addEventListener('resize',f); } }\n" + a); neu += 1
open(Q, 'w').write(h); print('Optik eingebaut, neue Haken:', neu)
