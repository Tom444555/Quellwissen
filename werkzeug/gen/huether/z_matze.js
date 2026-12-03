    matze_dreiklang(){ seed=7400; let g='';
      const T=(x,y,t,c='var(--ink)',s=10,w=700,a='middle')=>`<text x="${x}" y="${y}" style="fill:${c};font:${w} ${s}px var(--label);text-anchor:${a};paint-order:stroke;stroke:var(--surface);stroke-width:3px">${t}</text>`;
      const an=d=>`<animate attributeName="opacity" from="0" to="1" dur=".45s" begin="${d}s" fill="freeze"/>`;
      const pf=(x1,y1,x2,y2,c)=>{ const w=Math.atan2(y2-y1,x2-x1), ax=x2-9*Math.cos(w), ay=y2-9*Math.sin(w); return `<path d="M${x1},${y1} L${R(ax)},${R(ay)}" stroke="${c}" stroke-width="2.2" fill="none"/><path d="M${x2},${y2} L${R(ax-4.5*Math.sin(w))},${R(ay+4.5*Math.cos(w))} L${R(ax+4.5*Math.sin(w))},${R(ay-4.5*Math.cos(w))} z" fill="${c}"/>`; };
      const K=(x,y,w,h,c,t1,t2,t3,d)=>`<g opacity="0"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="12" fill="${lg(shade(c,0.78),shade(c,0.55),90)}" stroke="${c}" stroke-width="1.5"/>`+T(x+w/2,y+20,t1,shade(c,-0.45),11,800)+T(x+w/2,y+36,t2,'var(--ink)',9,650)+(t3?T(x+w/2,y+50,t3,'var(--ink)',9,650):'')+an(d)+`</g>`;
      g+=T(380,20,'Erfahrung – Einstellung – Verhalten',undefined,12.5,800);
      g+=T(380,36,'(Darstellung laut Hüther, schematisch)','var(--muted)',9.5,600);
      // drei Ebenen, von unten nach oben
      g+=K(40,214,200,62,'#8a6d1a','Erfahrung','Vorsingen in der 10. Klasse,','die Klasse lacht',0.2);
      g+=K(40,132,200,62,'#a0522d','Einstellung','„Ich kann nicht singen“ –','verdichtete Erfahrung',0.6);
      g+=K(40,50,200,62,'#4a7aa8','Verhalten','singt nicht mehr','(vor anderen)',1.0);
      g+=`<g opacity="0">`+pf(140,212,140,198,'#8a6d1a')+pf(140,130,140,116,'#a0522d')+an(0.8)+`</g>`;
      // Weg 1: Dressur
      g+=`<g opacity="0"><rect x="300" y="50" width="190" height="62" rx="12" fill="none" stroke="#865324" stroke-width="1.5" stroke-dasharray="5 4"/>`+T(395,72,'Belohnung oder Strafe',shade('#865324',-0.3),10.5,800)+T(395,88,'100 € oder Prügel','var(--ink)',9,650)+T(395,102,'wirkt nur auf das Verhalten','var(--muted)',8.8,600)+pf(298,81,244,81,'#865324')+an(1.4)+`</g>`;
      g+=`<g opacity="0">`+T(395,128,'→ hält nur, solange Lohn oder Strafe drohen','#865324',9,700)+an(1.7)+`</g>`;
      // Weg 2: Einladung
      g+=`<g opacity="0"><rect x="300" y="214" width="190" height="62" rx="12" fill="${lg(shade('#006f79',0.8),shade('#006f79',0.6),90)}" stroke="#006f79" stroke-width="1.5"/>`+T(395,236,'neue, gute Erfahrung',shade('#006f79',-0.4),10.5,800)+T(395,252,'Einladung in den Gospelchor:','var(--ink)',9,650)+T(395,266,'„Komm doch mal mit“','var(--ink)',9,650)+pf(298,245,244,245,'#006f79')+an(2.0)+`</g>`;
      g+=`<g opacity="0">`+T(395,200,'→ Einstellung kann sich selbst umbauen','#006f79',9,700)+an(2.3)+`</g>`;
      // Rechts: Grundbedürfnisse
      g+=`<g opacity="0"><rect x="536" y="70" width="190" height="180" rx="14" fill="${lg(shade('#605791',0.85),shade('#605791',0.7),90)}" stroke="#605791" stroke-width="1.4"/>`+T(631,94,'Wird jemand zum Objekt',shade('#605791',-0.4),10.5,800)+T(631,109,'gemacht, leiden laut Hüther','var(--ink)',9,650)+T(631,123,'zwei Grundbedürfnisse:','var(--ink)',9,650);
      g+=`<circle cx="586" cy="168" r="30" fill="${shade('#605791',0.55)}" stroke="#605791"/>`+T(586,165,'Verbunden-','var(--ink)',9,750)+T(586,177,'heit','var(--ink)',9,750);
      g+=`<circle cx="676" cy="168" r="30" fill="${shade('#605791',0.55)}" stroke="#605791"/>`+T(676,165,'Autonomie,','var(--ink)',9,750)+T(676,177,'Gestaltung','var(--ink)',9,750);
      g+=T(631,222,'Bewerten und Vorgaben','var(--muted)',8.8,600)+T(631,235,'verletzen beide','var(--muted)',8.8,600)+an(2.7)+`</g>`;
      g+=T(380,300,'Nach Hüther lässt sich eine Einstellung nicht von außen ändern – nur einladen, ermutigen, inspirieren.','var(--muted)',8.8,600);
      return {vb:'0 0 760 312', breit:true, leg:[], svg:g}; },
    matze_bleiben(){ seed=7401; let g='';
      const T=(x,y,t,c='var(--ink)',s=10,w=700,a='middle')=>`<text x="${x}" y="${y}" style="fill:${c};font:${w} ${s}px var(--label);text-anchor:${a};paint-order:stroke;stroke:var(--surface);stroke-width:3px">${t}</text>`;
      const an=d=>`<animate attributeName="opacity" from="0" to="1" dur=".45s" begin="${d}s" fill="freeze"/>`;
      const D=[[2018,78],[2019,73],[2020,61],[2021,60],[2022,55],[2023,53],[2024,50]];
      g+=T(380,20,'Wie viele planen, in einem Jahr noch beim selben Arbeitgeber zu sein?',undefined,12.5,800);
      g+=T(380,36,'(belegte Daten: Gallup Engagement Index Deutschland, Anteil „stimme voll und ganz zu“)','var(--muted)',9.5,600);
      const x0=90,y0=260,h=190,bw=62,gap=22;
      g+=`<path d="M${x0-10},${y0} L${x0+D.length*(bw+gap)},${y0}" stroke="var(--line)" stroke-width="1.2"/>`;
      for(const p of [25,50,75]){ const y=R(y0-h*p/100); g+=`<path d="M${x0-10},${y} L${x0+D.length*(bw+gap)},${y}" stroke="var(--line)" stroke-width=".7" stroke-dasharray="3 4"/>`+T(x0-16,y+3,p+' %','var(--muted)',8.5,600,'end'); }
      D.forEach(([j,w],i)=>{ const x=x0+i*(bw+gap), hh=R(h*w/100), c=i<2?'#4a7aa8':(i<4?'#6a7f9a':'#8a6d1a');
        const wob=R((rnd()-0.5)*1.6);
        g+=`<g opacity="0"><path d="M${x},${y0} L${x+wob},${y0-hh} L${x+bw},${y0-hh+wob} L${x+bw},${y0} z" fill="${lg(shade(c,0.55),shade(c,0.2),90)}" stroke="${c}" stroke-width="1.4"/>`+T(x+bw/2,y0-hh-8,w+' %',shade(c,-0.4),11,800)+T(x+bw/2,y0+16,String(j),'var(--ink)',10,700)+an(0.2+i*0.25)+`</g>`; });
      g+=T(380,298,'Telefonische Befragung (2024: rund 1.700 Beschäftigte). Hüther im Gespräch [1:35]: Die Loyalität habe „dramatisch abgenommen“.','var(--muted)',8.6,600);
      return {vb:'0 0 760 312', breit:true, leg:[], svg:g}; },
