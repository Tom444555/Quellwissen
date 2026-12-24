// Durchsicht: geht alle Seiten und Reiter durch (JS-Fehler, Überlauf, Textreste, Kontrast, abgeschnittene/überlappende Beschriftung in Zeichnungen, Links).
// Aufruf: NODE_PATH=$(npm root -g) node werkzeug/durchsicht.js 390 light && python3 werkzeug/durchsicht_auswerten.py 390 light   (dark, 360, 1280 ebenso)
const { chromium } = require('playwright'); const fs=require('fs');
const path=require('path'); const [,,breite='390',thema='light',datei=path.resolve(__dirname,'../quelle/gruenwissen.html')]=process.argv, out=thema+breite;
(async()=>{ const b=await chromium.launch(); const ctx=await b.newContext({viewport:{width:+breite,height:844},colorScheme:thema,reducedMotion:'reduce'}); const p=await ctx.newPage();
 const res={err:[],seiten:[]}; let wo='start';
 p.on('pageerror',e=>res.err.push(wo+' :: '+e.message.slice(0,200))); p.on('console',m=>{ if(m.type()==='error'&&!/ERR_|Failed to load/.test(m.text())) res.err.push(wo+' :c: '+m.text().slice(0,200)); });
 await p.goto('file://'+datei); await p.waitForTimeout(800);
 const R=await p.evaluate(()=>{ const D=JSON.parse(document.getElementById('daten').textContent); const pre={pflanzen:'',autoren:'a-',biochemie:'b-',selbstversorgung:'s-',getreide:'g-',rezepte:'r-',welt:'w-'}; const o=['start','neu','skills','rechner','vorrat','teil-P','teil-A','teil-B','teil-S','teil-G','teil-R','teil-W']; for(const k in pre) D[k].forEach(e=>o.push(pre[k]+e.id)); return o; });
 for(const r of R){ wo=r; try{
  await p.evaluate(h=>{ location.hash=h; },r); await p.waitForTimeout(60);
  const x=await p.evaluate(async()=>{
   const vis=e=>{ const c=getComputedStyle(e); return c.display!=='none'&&c.visibility!=='hidden'&&+c.opacity>0.05; };
   const lum=c=>{ const f=c.map(v=>{v/=255; return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)}); return .2126*f[0]+.7152*f[1]+.0722*f[2]; };
   const rgb=s=>{ const m=/rgba?\(([^)]+)\)/.exec(s); if(m) { const a=m[1].split(/[ ,\/]+/).map(Number); return [a[0],a[1],a[2],a[3]===undefined?1:a[3]]; } const q=/color\(srgb ([^)]+)\)/.exec(s); if(q){ const a=q[1].split(/[ \/]+/).map(Number); return [a[0]*255,a[1]*255,a[2]*255,a[3]===undefined?1:a[3]]; } return null; };
   const bgOf=e=>{ const st=[]; let n=e; while(n&&n.nodeType===1){ const c=getComputedStyle(n); if(c.backgroundImage!=='none') return null; const v=rgb(c.backgroundColor); if(v&&v[3]>0){ st.push(v); if(v[3]>=.99) break; } n=n.parentElement; } let o=[255,255,255]; for(let i=st.length-1;i>=0;i--){ const v=st[i]; o=o.map((q,j)=>q*(1-v[3])+v[j]*v[3]); } return o; };
   const main=document.querySelector('main'); const out=[]; const panels=[...main.querySelectorAll('.panel')]; const orig=panels.map(q=>q.hidden);
   const pruefe=(wurzel,name)=>{ const q={n:name,sw:document.documentElement.scrollWidth,leck:[],txt:[],svg:[],kon:[],leer:false,mini:0};
     const t=wurzel.innerText||''; if(t.trim().length<20) q.leer=true;
     for(const m of t.matchAll(/.{0,30}(undefined|NaN|\[object|\{\{|\}\}|\*\*|\]\(http|\bnull\b).{0,30}/g)) q.txt.push(m[0]);
     const seen=new Set();
     wurzel.querySelectorAll('*').forEach(e=>{ if(e.closest('svg')&&e.tagName!=='svg') return; const r=e.getBoundingClientRect(); if(!r.width||!vis(e)) return;
       if(r.right>innerWidth+2||r.left<-2){ let n=e.parentElement,ok=false; while(n&&n!==document.body){ const o=getComputedStyle(n).overflowX; if(o!=='visible'){ ok=true; break; } n=n.parentElement; } if(!ok&&q.leck.length<4) q.leck.push(e.tagName+'.'+(e.className.baseVal??e.className)+' '+Math.round(r.left)+'-'+Math.round(r.right)); }
       const own=[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim().length>1); if(own){ const c=getComputedStyle(e), f=rgb(c.color), bg=bgOf(e); if(f&&bg){ const ff=f.slice(0,3).map((v,i)=>v*f[3]+bg[i]*(1-f[3])); const a=lum(ff),z=lum(bg),k=(Math.max(a,z)+.05)/(Math.min(a,z)+.05); const s=parseFloat(c.fontSize),gr=s>=24||(s>=18.6&&+c.fontWeight>=700); if(k<(gr?3:4.5)){ const key=e.tagName+'.'+String(e.className).split(' ').slice(0,3).join('.'); if(!seen.has(key)){ seen.add(key); q.kon.push([key,+k.toFixed(2),s,e.textContent.trim().slice(0,30)]); } } } if(parseFloat(c.fontSize)<11) q.mini++; } });
     wurzel.querySelectorAll('figure svg, .illu svg').forEach(s=>{ const vb=s.viewBox&&s.viewBox.baseVal; const R0=s.getBoundingClientRect(); if(!vb||!vb.width||!R0.width) return; const sk=R0.width/vb.width; const T=[...s.querySelectorAll('text')].filter(vis).map(t=>{ const r=t.getBoundingClientRect(); return {t:t.textContent.trim(),l:r.left-R0.left,r:r.right-R0.left,o:r.top-R0.top,u:r.bottom-R0.top,f:parseFloat(getComputedStyle(t).fontSize)*sk}; }).filter(o=>o.t&&o.r>o.l);
        const cap=((s.closest('figure')||s).textContent||'').slice(-60); const aus=T.filter(o=>o.l<-2||o.r>R0.width+2||o.o<-2||o.u>R0.height+2).map(o=>o.t.slice(0,40)); const ub=[]; for(let i=0;i<T.length;i++) for(let j=i+1;j<T.length;j++){ const a=T[i],c=T[j]; const w=Math.min(a.r,c.r)-Math.max(a.l,c.l), h=Math.min(a.u,c.u)-Math.max(a.o,c.o); if(w>3*sk&&h>.45*Math.min(a.u-a.o,c.u-c.o)&&a.t!==c.t) ub.push(a.t.slice(0,30)+' ⨯ '+c.t.slice(0,30)); }
        const min=T.length?Math.min(...T.map(o=>o.f)):99; q.svg.push({id:(s.closest('[data-illu]')||{dataset:{}}).dataset.illu||s.getAttribute('aria-label')||'',vb:vb.width+'x'+vb.height,w:Math.round(R0.width),min:+min.toFixed(1),aus,ub}); });
     return q; };
   panels.forEach(q=>q.hidden=true); out.push(pruefe(main,'_kopf')); 
   for(const pn of panels){ pn.hidden=false; pn.querySelectorAll('details').forEach(d=>d.open=true); await new Promise(r=>setTimeout(r,15)); out.push(pruefe(pn,pn.id)); pn.hidden=true; }
   panels.forEach((q,i)=>q.hidden=orig[i]);
   const bad=[...main.querySelectorAll('img')].filter(i=>i.complete&&!i.naturalWidth).map(i=>i.src.slice(0,80));
   return {out,bad,links:[...new Set([...main.querySelectorAll('a[href]')].map(a=>a.getAttribute('href')))]}; });
  res.seiten.push({r,...x}); }catch(e){ res.err.push(wo+' :X: '+e.message.slice(0,200)); } }
 fs.writeFileSync('/tmp/qw_'+out+'.json',JSON.stringify(res)); console.log(out,'Seiten',res.seiten.length,'Fehler',res.err.length); await b.close(); })();
