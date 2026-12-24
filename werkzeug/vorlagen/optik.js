/* Optik-Modul (seit 24.12.2026): scharfe Beschriftung, Lupe für Zeichnungen, Bilder auf Karten, Fund des Tages.
   Einbau: python3 werkzeug/vorlagen/optik_einbauen.py – Beschreibung im HANDBUCH „Optik-Modul“. */
window.QWOptik=(function(){
  const LUPE='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 4h6v6M20 4l-7 7M10 20H4v-6M4 20l7-7"/></svg>';
  /* Schrift von der Zeichnung trennen: Gruppen (Verschiebung, Einblenden) bleiben in beiden Ebenen erhalten. */
  function trennen(s){
    const re=/<(\/?)([a-zA-Z]+)((?:"[^"]*"|'[^']*'|[^>"'])*)>/g, fest=/^(defs|marker|clipPath|mask|pattern|symbol|svg|a|foreignObject|linearGradient|radialGradient)$/;
    let A='', B='', p=0, zu=0, m; const st=[];
    while((m=re.exec(s))){
      const [t,ende,n,at]=m, selbst=/\/\s*$/.test(at); A+=s.slice(p,m.index); p=re.lastIndex;
      if(ende){ const v=st.pop(); if(fest.test(n)) zu--; A+=t; if(v==='g'&&!zu) B+=t; continue; }
      if(n==='text'&&!zu&&!selbst){ const e=s.indexOf('</text>',p); if(e<0) return null; B+=t+s.slice(p,e)+'</text>'; p=re.lastIndex=e+7; continue; }
      A+=t;
      if(!zu&&n==='g') B+=t.replace(/\s(id|filter)="[^"]*"/g,'');
      else if(!zu&&/^(animate|animateTransform|animateMotion|set)$/.test(n)&&st[st.length-1]==='g'){ if(!selbst) return null; B+=t; }
      if(!selbst){ st.push(n); if(fest.test(n)) zu++; } else if(n==='g') B+='</g>';
    }
    if(st.length) return null; A+=s.slice(p);
    for(let i=0;i<6;i++){ const v=B.length; B=B.replace(/<g\b[^>]*>(?:<(?:animate|animateTransform|animateMotion|set)\b[^>]*\/>)*<\/g>/g,''); if(B.length===v) break; }
    return {bild:A,schrift:B};
  }
  /* Bild ohne Schrift und Bewegung für Karten */
  const ruhig=s=>s.replace(/<g class="mk">.*?<\/g>/g,'').replace(/<(animate|animateTransform|animateMotion|set)\b[^>]*\/>/g,'').replace(/<(animate|animateTransform|animateMotion|set)\b[^>]*>[\s\S]*?<\/\1>/g,'').replace(/(<g[^>]*?)\sopacity="0"/g,'$1').replace(/\sfilter="url\([^)]*\)"/g,'');
  function fuellen(root){
    const E=[...root.querySelectorAll('[data-bild]')]; if(!E.length||!window.QW_IL) return;
    const f=e=>{ const id=e.dataset.bild; if(id){ e.innerHTML=QW_IL.bild(id); delete e.dataset.bild; } };
    if(!('IntersectionObserver' in window)){ E.forEach(f); return; }
    const io=new IntersectionObserver(es=>es.forEach(x=>{ if(x.isIntersecting){ f(x.target); io.unobserve(x.target); } }),{rootMargin:'300px'}); E.forEach(e=>io.observe(e));
  }
  /* Bildleisten: Verlauf am Rand nur, solange noch etwas kommt */
  function leisten(root){ root.querySelectorAll('.leiste-roll').forEach(r=>{ const z=()=>r.classList.toggle('ende',r.scrollLeft+r.clientWidth>=r.scrollWidth-6); r.addEventListener('scroll',z,{passive:true}); z(); }); }
  /* Lupe */
  let D,F,B,L,T,z=1,x=0,y=0,W=0,H=0,zeiger=new Map(),vorher=null,letzter=0,merker=null;
  const setz=()=>{ B.style.transform=`translate(${x}px,${y}px) scale(${z})`; };
  function halten(){ const fw=F.clientWidth, fh=F.clientHeight, w=W*z, h=H*z; x=w<=fw?(fw-w)/2:Math.min(24,Math.max(fw-w-24,x)); y=h<=fh?(fh-h)/2:Math.min(24,Math.max(fh-h-24,y)); }
  function zoom(f,cx,cy){ const n=Math.min(8,Math.max(.8,z*f)); f=n/z; x=cx-(cx-x)*f; y=cy-(cy-y)*f; z=n; halten(); setz(); }
  function bauen(){
    D=document.createElement('dialog'); D.id='lupe'; D.setAttribute('aria-labelledby','lp-t');
    D.innerHTML='<div class="lp-kopf"><b id="lp-t"></b><button type="button" data-l="-" aria-label="Verkleinern">−</button><button type="button" data-l="+" aria-label="Vergrößern">+</button><button type="button" data-l="x" aria-label="Schließen">×</button></div><div class="lp-feld"><div class="lp-bild"></div><span class="lp-tipp">Ziehen und mit zwei Fingern zoomen</span></div><ol class="lp-leg"></ol>';
    document.body.appendChild(D); F=D.querySelector('.lp-feld'); B=D.querySelector('.lp-bild'); L=D.querySelector('.lp-leg'); T=D.querySelector('.lp-tipp');
    D.addEventListener('click',e=>{ const b=e.target.closest('[data-l]'); if(!b) return; const k=b.dataset.l; if(k==='x') D.close(); else zoom(k==='+'?1.35:1/1.35,F.clientWidth/2,F.clientHeight/2); });
    D.addEventListener('close',()=>{ B.innerHTML=''; zeiger.clear(); document.documentElement.style.overflow=''; if(merker&&merker.isConnected) merker.focus({preventScroll:true}); });
    const ort=e=>{ const r=F.getBoundingClientRect(); return {x:e.clientX-r.left,y:e.clientY-r.top}; };
    F.addEventListener('pointerdown',e=>{ F.setPointerCapture(e.pointerId); zeiger.set(e.pointerId,ort(e)); vorher=null; T.style.opacity=0;
      if(zeiger.size===1){ const t=Date.now(); if(t-letzter<300){ const o=ort(e); zoom(z>1.6?.8/z:2.2,o.x,o.y); letzter=0; } else letzter=t; } });
    F.addEventListener('pointermove',e=>{ const a=zeiger.get(e.pointerId); if(!a) return; const n=ort(e);
      if(zeiger.size===1){ x+=n.x-a.x; y+=n.y-a.y; if(Math.hypot(n.x-a.x,n.y-a.y)>4) letzter=0; zeiger.set(e.pointerId,n); halten(); setz(); return; }
      zeiger.set(e.pointerId,n); const [p,q]=[...zeiger.values()], d=Math.hypot(p.x-q.x,p.y-q.y)||1, m={x:(p.x+q.x)/2,y:(p.y+q.y)/2};
      if(vorher){ x+=m.x-vorher.m.x; y+=m.y-vorher.m.y; zoom(d/vorher.d,m.x,m.y); } vorher={d,m}; });
    const weg=e=>{ zeiger.delete(e.pointerId); vorher=null; }; F.addEventListener('pointerup',weg); F.addEventListener('pointercancel',weg);
    F.addEventListener('wheel',e=>{ e.preventDefault(); const o=ort(e); zoom(Math.exp(-e.deltaY*.0016),o.x,o.y); },{passive:false});
    addEventListener('resize',()=>{ if(D.open){ halten(); setz(); } });
    addEventListener('hashchange',()=>{ if(D.open) D.close(); });
  }
  function oeffnen(fig,knopf){
    const s=fig.querySelector('svg:not(.illu-gross svg)'), vb=s&&s.viewBox.baseVal; if(!vb||!vb.width) return;
    if(!D) bauen(); merker=knopf||null;
    D.querySelector('#lp-t').textContent=(s.getAttribute('aria-label')||'Zeichnung').replace(/^Zeichnung:\s*/,'');
    const k=s.cloneNode(true); k.removeAttribute('style'); k.querySelectorAll('[filter^="url(#st"]').forEach(g=>g.removeAttribute('filter')); k.querySelectorAll('filter[id^="st"]').forEach(f=>f.remove());
    B.innerHTML=''; B.appendChild(k); B.className='lp-bild illu';
    const o=fig.querySelector('ol'); L.innerHTML=o?o.innerHTML:''; L.hidden=!o;
    document.documentElement.style.overflow='hidden'; D.showModal(); T.style.opacity=1; setTimeout(()=>{ T.style.opacity=0; },2600);
    const fw=F.clientWidth, fh=F.clientHeight, pass=Math.min(fw/vb.width,fh/vb.height)*.97; W=vb.width*pass; H=vb.height*pass; B.style.width=W+'px'; B.style.height=H+'px';
    /* Start so groß, dass die kleinste Schrift gut lesbar ist – sonst das ganze Bild */
    const g=[...s.querySelectorAll('text')].map(t=>parseFloat(getComputedStyle(t).fontSize)||99).sort((a,b)=>a-b), klein=(g[Math.floor(g.length*.15)]||99)*pass;
    z=Math.min(3.4,Math.max(1,12.5/klein,Math.min(2.1,.5*fh/H))); x=z>1?12:0; y=(fh-H*z)/2; halten(); setz();
  }
  document.addEventListener('click',e=>{ const b=e.target.closest&&e.target.closest('.illu-gross'); if(b){ oeffnen(b.closest('figure'),b); return; } const s=e.target.closest&&e.target.closest('main figure.illu svg'); if(s&&!e.target.closest('a,button')) oeffnen(s.closest('figure')); });
  /* Kurze Steckbrief-Angaben paarweise */
  function paare(P){ const kurz=([k,v])=>String(v).replace(/\{\{[^|]*\||\}\}|\*\*|\]\([^)]*\)|\[/g,'').length<=26&&k.length<=20, o=[]; for(let i=0;i<P.length;i++){ if(kurz(P[i])&&P[i+1]&&kurz(P[i+1])){ o.push('kz li','kz'); i++; } else o.push(''); } return o; }
  /* Fund des Tages: jeden Tag ein anderer Eintrag mit Bild (Teile P, S, G, R, B) */
  function fund(L){ if(!L.length) return null; const t=new Date(), n=Math.floor(Date.UTC(t.getFullYear(),t.getMonth(),t.getDate())/864e5); return L[(n*37+11)%L.length]; }
  const knopf=()=>`<button type="button" class="illu-gross">${LUPE}Vergrößern</button>`;
  return {trennen,ruhig,fuellen,leisten,paare,fund,knopf,oeffnen};
})();
