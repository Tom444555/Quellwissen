    summit_stufen(){ seed=7500; let g='';
      const T=(x,y,t,c='var(--ink)',s=10,w=700,a='middle')=>`<text x="${x}" y="${y}" style="fill:${c};font:${w} ${s}px var(--label);text-anchor:${a};paint-order:stroke;stroke:var(--surface);stroke-width:3px">${t}</text>`;
      const an=d=>`<animate attributeName="opacity" from="0" to="1" dur=".45s" begin="${d}s" fill="freeze"/>`;
      const pf=(x1,y1,x2,y2,c)=>{ const w=Math.atan2(y2-y1,x2-x1), ax=x2-9*Math.cos(w), ay=y2-9*Math.sin(w); return `<path d="M${x1},${y1} L${R(ax)},${R(ay)}" stroke="${c}" stroke-width="2.2" fill="none"/><path d="M${x2},${y2} L${R(ax-4.5*Math.sin(w))},${R(ay+4.5*Math.cos(w))} L${R(ax+4.5*Math.sin(w))},${R(ay-4.5*Math.cos(w))} z" fill="${c}"/>`; };
      g+=T(380,20,'Drei Sprünge, drei Sackgassen',undefined,12.5,800);
      g+=T(380,36,'(Darstellung laut Hüther, schematisch)','var(--muted)',9.5,600);
      // Treppe: drei Stufen von links unten nach rechts oben
      const S=[
        {x:60, y:140, f:'#b9862b', t:'1 · Nacktheit', u:['Partnerwahl,','Bindung'], s:['Sackgasse:','VR statt Begegnung']},
        {x:250,y:100, f:'#6b8f47', t:'2 · Arbeit', u:['Werkzeuge,','Maschinen'], s:['Sackgasse:','alles abgeben, verlernen']},
        {x:440,y:60, f:'#4a7aa8', t:'3 · KI', u:['Wissen und','Denken'], s:['Sackgasse:','das Denken abgeben']}];
      g+=`<path d="M40,262 L720,262" stroke="var(--line)" stroke-width="1.2"/>`;
      g+=T(48,280,'Affe','var(--muted)',9.5,700,'start');
      S.forEach((s,i)=>{
        const w=170, h=262-s.y, j=R((rnd()-.5)*2);
        g+=`<g opacity="0"><rect x="${s.x+j}" y="${s.y}" width="${w}" height="${h}" rx="8" fill="${lg(shade(s.f,0.8),shade(s.f,0.55),90)}" stroke="${s.f}" stroke-width="1.6"/>`;
        g+=T(s.x+w/2,s.y+20,s.t,shade(s.f,-0.45),11.5,800)+T(s.x+w/2,s.y+37,s.u[0],'var(--ink)',9,650)+T(s.x+w/2,s.y+50,s.u[1],'var(--ink)',9,650);
        // Sackgasse als gestrichelter Abzweig nach unten
        g+=`<path d="M${s.x+w/2},${s.y+60} L${s.x+w/2},${s.y+76}" stroke="#8a4f3a" stroke-width="1.6" stroke-dasharray="4 3"/>`;
        g+=T(s.x+w/2,s.y+90,s.s[0],'#8a4f3a',8.8,800)+T(s.x+w/2,s.y+103,s.s[1],'#8a4f3a',8.8,650);
        g+=an(0.2+i*0.45)+`</g>`; });
      // Ziel: Mensch
      g+=`<g opacity="0"><rect x="630" y="50" width="110" height="212" rx="10" fill="${lg(shade('#605791',0.82),shade('#605791',0.6),90)}" stroke="#605791" stroke-width="1.6"/>`;
      g+=T(685,80,'Mensch','#3e3770',11.5,800)+T(685,100,'unverführbar:','var(--ink)',9,700)+T(685,116,'Erkenne','var(--ink)',9,650)+T(685,129,'dich selbst','var(--ink)',9,650);
      g+=T(685,152,'Stirnhirn','var(--ink)',9,700)+T(685,165,'durch eigene','var(--ink)',9,650)+T(685,178,'Erfahrung','var(--ink)',9,650);
      g+=T(685,204,'KI nutzen,','var(--ink)',9,650)+T(685,217,'nicht alles','var(--ink)',9,650)+T(685,230,'abgeben','var(--ink)',9,650);
      g+=pf(612,90,628,90,'var(--muted)')+an(1.7)+`</g>`;
      g+=T(380,296,'Laut Hüther [0:00–0:43]; Stufen und Höhen sind ein Bild, keine Messwerte.','var(--muted)',8.8,600);
      return {vb:'0 0 760 304', breit:true, leg:[], svg:g}; },
    summit_ektoderm(){ seed=7501; let g='';
      const T=(x,y,t,c='var(--ink)',s=10,w=700,a='middle')=>`<text x="${x}" y="${y}" style="fill:${c};font:${w} ${s}px var(--label);text-anchor:${a};paint-order:stroke;stroke:var(--surface);stroke-width:3px">${t}</text>`;
      const an=d=>`<animate attributeName="opacity" from="0" to="1" dur=".45s" begin="${d}s" fill="freeze"/>`;
      const pf=(x1,y1,x2,y2,c)=>{ const w=Math.atan2(y2-y1,x2-x1), ax=x2-9*Math.cos(w), ay=y2-9*Math.sin(w); return `<path d="M${x1},${y1} L${R(ax)},${R(ay)}" stroke="${c}" stroke-width="2.2" fill="none"/><path d="M${x2},${y2} L${R(ax-4.5*Math.sin(w))},${R(ay+4.5*Math.cos(w))} L${R(ax+4.5*Math.sin(w))},${R(ay-4.5*Math.cos(w))} z" fill="${c}"/>`; };
      g+=T(380,20,'Was aus dem Ektoderm wird',undefined,12.5,800);
      g+=T(380,36,'Äußeres Keimblatt des Embryos (belegter Ablauf)','var(--muted)',9.5,600);
      // Ausgangsblatt
      g+=`<g opacity="0"><rect x="300" y="54" width="160" height="50" rx="12" fill="${lg(shade('#c9966b',0.78),shade('#c9966b',0.5),90)}" stroke="#a87548" stroke-width="1.6"/>`;
      g+=T(380,76,'Ektoderm','#6e4a2a',12,800)+T(380,93,'äußeres Keimblatt','var(--ink)',9,650)+an(0.1)+`</g>`;
      const Z=[
        {x:120, f:'#b9862b', t:'Oberflächen-', t2:'ektoderm', u:['Oberhaut (Epidermis)','Teile der Haarfollikel']},
        {x:380, f:'#6b8f47', t:'Neuralleiste', t2:'', u:['Nervenknoten außerhalb','von Hirn und Rückenmark,','Pigmentzellen']},
        {x:640, f:'#4a7aa8', t:'Neuralplatte →', t2:'Neuralrohr', u:['Gehirn','Rückenmark']}];
      Z.forEach((z,i)=>{
        const y=150, w=200, h=118, j=R((rnd()-.5)*2);
        g+=`<g opacity="0">`+pf(380+(z.x-380)*0.12,106,z.x,y-4,'var(--muted)');
        g+=`<rect x="${z.x-w/2+j}" y="${y}" width="${w}" height="${h}" rx="12" fill="${lg(shade(z.f,0.8),shade(z.f,0.56),90)}" stroke="${z.f}" stroke-width="1.6"/>`;
        g+=T(z.x,y+22,z.t,shade(z.f,-0.45),11,800)+(z.t2?T(z.x,y+37,z.t2,shade(z.f,-0.45),11,800):'');
        z.u.forEach((u,k)=>{ g+=T(z.x,y+62+k*15,u,'var(--ink)',9.2,650); });
        g+=an(0.5+i*0.4)+`</g>`; });
      g+=T(380,290,'Quelle: UNSW Embryology, „Ectoderm“. Eine Kopplung des Reifungstempos von Haut und Gehirn','var(--muted)',8.8,600);
      g+=T(380,304,'nennt die Quelle nicht – das ist Hüthers Hypothese [0:04–0:05].','var(--muted)',8.8,600);
      return {vb:'0 0 760 314', breit:true, leg:[], svg:g}; },
