/* Durchlauf aller Folgen (je vier Reiter) bei 420 px: kein seitliches Verrutschen, Themenkarten, Abschnitte, Abgleich-Punkte,
   jede Diagramm-Tafel zeichnet (auch Kurs-Diagramme in verborgenen Tafeln), keine leere Klappe, keine JS-Fehler.
   Aufruf aus dem Repo-Hauptordner (dauert rund 6 Minuten, deshalb im Hintergrund in eine Datei schreiben lassen):
     NODE_PATH=$(npm root -g) node werkzeug/vorlagen/folgen_durchlauf.js > /tmp/folgen.log 2>&1 &
   Letzte Zeile muss „Probleme 0 … JS-Fehler 0“ melden. */
const { chromium } = require('playwright');
const fs=require('fs'), Q=process.cwd()+'/quelle/gruenwissen.html';
const D=JSON.parse(/<script type="application\/json" id="daten">([\s\S]*?)<\/script>/.exec(fs.readFileSync(Q,'utf8'))[1]);
const L=[]; D.autoren.forEach(a=>{ const ids=new Set(a.reiter.map(r=>r.id)); a.reiter.forEach(r=>r.bloecke.forEach(b=>{ if(b.typ==='folge'&&ids.has(b.k+'abgleich')) L.push([a.id,b.k]); })); });

(async()=>{ const b=await chromium.launch(); const p=await b.newPage({viewport:{width:420,height:900}}); const err=[]; let akt=''; p.on('pageerror',e=>err.push(akt+': '+e.message.slice(0,140)));
 const U='file://'+Q; let prob=0, kursN=0, tabsN=0;
 for(const [a,k] of L){ const z=[];
  for(const suf of ['','ab','zeit','abgleich']){ akt=a+'-'+k+suf; await p.goto(U+'#a-'+akt); await p.waitForTimeout(250); await p.reload(); await p.waitForTimeout(suf==='abgleich'?1600:1100);
   const o=await p.evaluate(()=>{ const v=s=>[...document.querySelectorAll(s)].filter(e=>e.offsetParent!==null); return {sw:document.documentElement.scrollWidth, feld:v('details.ue-feld').length, akk:v('details.ab-akk').length, p:v('.ue-bil details.ue-p').length, tab:v('.ue-tab').length, klapp:v('details.ue-klapp').length, len:(document.querySelector('section[role=tabpanel]:not([hidden])')||document.querySelector('main')).innerText.length}; });
   if(o.sw>421){ prob++; console.log('QUERLAUF',akt,o.sw); }
   if(suf===''&&o.feld<3){ prob++; console.log('wenig Themen',akt,o.feld); }
   if(suf==='ab'&&o.akk<5){ prob++; console.log('wenig Abschnitte',akt,o.akk); }
   if(suf==='abgleich'){ if(o.p<8){ prob++; console.log('wenig Punkte',akt,o.p); }
     for(let i=0;i<o.tab;i++){ await p.evaluate((i)=>[...document.querySelectorAll('.ue-tab')].filter(e=>e.offsetParent!==null)[i].click(), i); await p.waitForTimeout(260);
       const r=await p.evaluate(()=>{ const t=[...document.querySelectorAll('.ue-taf')].filter(e=>e.offsetParent!==null); if(t.length!==1) return {f:'Tafeln '+t.length}; const ku=t[0].querySelector('.ku-fig[data-kurs],.ku-fig[data-kurs-spaeter]'); if(!ku) return {h:t[0].getBoundingClientRect().height}; const sv=ku.querySelector('svg'); return {kurs:1, w:sv?sv.getBoundingClientRect().width:0, h:t[0].getBoundingClientRect().height, sp:!!t[0].querySelector('[data-kurs-spaeter]')}; });
       tabsN++; if(r.kurs) kursN++; if(r.f||r.h<80||(r.kurs&&(r.w<200||r.sp))){ prob++; console.log('TAFEL',akt,i,JSON.stringify(r)); } }
     // Klapp öffnen
     const kl=await p.evaluate(()=>{ const d=[...document.querySelectorAll('details.ue-klapp')].filter(e=>e.offsetParent!==null); d.forEach(x=>x.open=true); return d.length; }); await p.waitForTimeout(200);
     const leer=await p.evaluate(()=>[...document.querySelectorAll('details.ue-klapp')].filter(e=>e.offsetParent!==null&&e.querySelector('.ue-kb').innerText.trim().length<20).length); if(leer){ prob++; console.log('leere Klappe',akt,leer); } }
   z.push(suf==='abgleich'?o.p+'P/'+o.tab+'T/'+o.klapp+'K':suf===''?o.feld+'Th':suf==='ab'?o.akk+'A':o.klapp+'V'); }
  console.log(a,k,z.join(' · ')); }
 console.log('Probleme',prob,'Tafeln geprüft',tabsN,'davon Kurs',kursN,'JS-Fehler',err.length,err.slice(0,5)); await b.close(); })();
