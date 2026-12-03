    schmidt_kohaerenz(){ seed=7300; let g='';
      const T=(x,y,t,c='var(--ink)',s=10,w=700,a='middle')=>`<text x="${x}" y="${y}" style="fill:${c};font:${w} ${s}px var(--label);text-anchor:${a};paint-order:stroke;stroke:var(--surface);stroke-width:3px">${t}</text>`;
      const an=d=>`<animate attributeName="opacity" from="0" to="1" dur=".45s" begin="${d}s" fill="freeze"/>`;
      const pf=(x1,y1,x2,y2,c)=>{ const w=Math.atan2(y2-y1,x2-x1), ax=x2-9*Math.cos(w), ay=y2-9*Math.sin(w); return `<path d="M${x1},${y1} L${R(ax)},${R(ay)}" stroke="${c}" stroke-width="2.2" fill="none"/><path d="M${x2},${y2} L${R(ax-4.5*Math.sin(w))},${R(ay+4.5*Math.cos(w))} L${R(ax+4.5*Math.sin(w))},${R(ay-4.5*Math.cos(w))} z" fill="${c}"/>`; };
      g+=T(380,20,'Von der Störung zur gespeicherten Lösung',undefined,12.5,800);
      g+=T(380,36,'(Darstellung laut Hüther, schematisch)','var(--muted)',9.5,600);
      const S=[
        {x:82, f:'#4a7aa8', t:'Kohärenz', u:['alles passt','zusammen'], e:1},
        {x:226,f:'#b9862b', t:'Störung', u:['etwas','Unerwartetes'], e:2},
        {x:380,f:'#8a4f3a', t:'Unruhe', u:['breitet sich aus,','bis zur Amygdala'], e:5},
        {x:534,f:'#6b8f47', t:'Lösung', u:['Energie wird frei,','Belohnung, „Dünger“'], e:2},
        {x:678,f:'#605791', t:'Verankert', u:['das Gehirn merkt','sich die Lösung'], e:1}];
      S.forEach((s,i)=>{
        const y=70, w=124, h=74, j=R((rnd()-.5)*2);
        g+=`<g opacity="0"><rect x="${s.x-w/2+j}" y="${y}" width="${w}" height="${h}" rx="14" fill="${lg(shade(s.f,0.78),shade(s.f,0.5),90)}" stroke="${s.f}" stroke-width="1.6"/>`;
        g+=T(s.x,y+22,s.t,shade(s.f,-0.45),11.5,800)+T(s.x,y+41,s.u[0],'var(--ink)',9,650)+T(s.x,y+55,s.u[1],'var(--ink)',9,650);
        for(let k=0;k<5;k++) g+=`<rect x="${s.x-38+k*16}" y="168" width="12" height="16" rx="3" fill="${k<s.e?shade(s.f,0.1):'none'}" stroke="var(--line)" stroke-width="1"/>`;
        if(i<S.length-1) g+=pf(s.x+w/2+3,y+h/2,S[i+1].x-w/2-4,y+h/2,'var(--muted)');
        g+=an(0.15+i*0.35)+`</g>`; });
      g+=T(380,206,'Kästchen darunter: Energieverbrauch je Zustand','var(--muted)',9,700);
      g+=`<g opacity="0"><path d="M678,198 C678,262 82,262 82,198" stroke="#605791" stroke-width="2" stroke-dasharray="5 4" fill="none"/><path d="M82,196 l-5,10 l10,0 z" fill="#605791"/>`+T(380,256,'Beim nächsten Mal steht die gespeicherte Lösung bereit – auch eine Notlösung','#605791',10,750)+an(2.0)+`</g>`;
      g+=T(380,286,'Laut Hüther [0:18–0:24]; die Kästchen sind ein Bild, keine Messwerte.','var(--muted)',8.8,600);
      return {vb:'0 0 760 300', breit:true, leg:[], svg:g}; },
    schmidt_energie(){ seed=7301; let g='';
      const T=(x,y,t,c='var(--ink)',s=10,w=700,a='middle')=>`<text x="${x}" y="${y}" style="fill:${c};font:${w} ${s}px var(--label);text-anchor:${a};paint-order:stroke;stroke:var(--surface);stroke-width:3px">${t}</text>`;
      const an=d=>`<animate attributeName="opacity" from="0" to="1" dur=".45s" begin="${d}s" fill="freeze"/>`;
      g+=T(380,20,'Das Gehirn – klein, aber energiehungrig',undefined,12.5,800);
      g+=T(380,36,'Erwachsener Mensch in Ruhe (belegte Werte)','var(--muted)',9.5,600);
      // Kopf mit Gehirn
      g+=`<g opacity="0"><circle cx="110" cy="140" r="62" fill="${lg(shade('#c9966b',0.75),shade('#c9966b',0.5),90)}" stroke="#a87548" stroke-width="1.6"/>`;
      g+=`<ellipse cx="110" cy="128" rx="44" ry="31" fill="${lg(shade('#b5657a',0.6),shade('#b5657a',0.3),90)}" stroke="#8a4f5e" stroke-width="1.4"/>`;
      for(let i=0;i<5;i++){ const x=80+i*14, y=112+R(rnd()*6); g+=`<path d="M${x},${y} q6,8 0,16 q-6,8 0,14" stroke="#8a4f5e" stroke-width="1.1" fill="none" opacity=".7"/>`; }
      g+=`<path d="M110,98 L110,158" stroke="#8a4f5e" stroke-width="1.2" opacity=".6"/>`+T(110,222,'Gehirn','#8a4f5e',11,800)+an(0.1)+`</g>`;
      const B=[{y:96, n:'Anteil am Körpergewicht', w:2, f:'#6b8f47', t:'rund 2 %'},{y:168, n:'Anteil am Energieverbrauch in Ruhe', w:20, f:'#b9862b', t:'rund 20 %'}];
      const X0=230, BW=480;
      B.forEach((b,i)=>{
        g+=`<g opacity="0">`+T(X0,b.y-10,b.n,'var(--ink)',10.5,750,'start');
        g+=`<rect x="${X0}" y="${b.y}" width="${BW}" height="30" rx="6" fill="none" stroke="var(--line)" stroke-width="1.2"/>`;
        g+=`<rect x="${X0}" y="${b.y}" width="${R(BW*b.w/100)}" height="30" rx="6" fill="${lg(shade(b.f,0.4),b.f,0)}"/>`;
        g+=T(X0+R(BW*b.w/100)+10,b.y+20,b.t,shade(b.f,-0.4),11,800,'start')+an(0.5+i*0.5)+`</g>`; });
      g+=T(X0+BW,232,'100 %','var(--muted)',8.8,600,'end')+T(X0,232,'0 %','var(--muted)',8.8,600,'start');
      g+=T(380,262,'Hüther folgert daraus: Das Gehirn sucht immer den sparsamsten Weg [seine Sicht, 0:18].','var(--ink)',9.5,650);
      g+=T(380,284,'Quelle: BioNumbers (Harvard), nach Attwell und Laughlin 2001.','var(--muted)',8.8,600);
      return {vb:'0 0 760 300', breit:true, leg:[], svg:g}; },
