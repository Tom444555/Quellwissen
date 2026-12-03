    grenzwerte_sonne(){ seed=8510; let g='';
      const T=(x,y,t,c='var(--ink)',s=10,w=700,a='middle')=>`<text x="${x}" y="${y}" style="fill:${c};font:${w} ${s}px var(--label);text-anchor:${a};paint-order:stroke;stroke:var(--surface);stroke-width:3px">${t}</text>`;
      const an=d=>`<animate attributeName="opacity" from="0" to="1" dur=".45s" begin="${d}s" fill="freeze"/>`;
      const pf=(x1,y1,x2,y2,c)=>{ const w=Math.atan2(y2-y1,x2-x1), ax=x2-9*Math.cos(w), ay=y2-9*Math.sin(w); return `<path d="M${x1},${y1} L${R(ax)},${R(ay)}" stroke="${c}" stroke-width="2.2" fill="none"/><path d="M${x2},${y2} L${R(ax-4.5*Math.sin(w))},${R(ay+4.5*Math.cos(w))} L${R(ax+4.5*Math.sin(w))},${R(ay-4.5*Math.cos(w))} z" fill="${c}"/>`; };
      g+=T(380,20,'Vitamin D: vom Sonnenlicht zum Blutwert',undefined,12.5,800);
      g+=T(380,36,'(schematisch)','var(--muted)',9.5,600);
      g+=`<g opacity="0">`; for(let i=0;i<12;i++){ const w=i*Math.PI/6; g+=`<path d="M${R(78+30*Math.cos(w))},${R(100+30*Math.sin(w))} L${R(78+42*Math.cos(w))},${R(100+42*Math.sin(w))}" stroke="#d9a441" stroke-width="2.4" stroke-linecap="round"/>`; }
      g+=`<circle cx="78" cy="100" r="24" fill="${lg(shade('#d9a441',0.5),'#d9a441',90)}" stroke="#b9862b" stroke-width="1.4"/>`+T(78,160,'Sonne (UV-B)',shade('#b9862b',-0.4),10,800)+an(0.1)+`</g>`;
      g+=`<g opacity="0"><rect x="40" y="205" width="76" height="34" rx="17" fill="${lg(shade('#4a7aa8',0.75),shade('#4a7aa8',0.45),90)}" stroke="#4a7aa8" stroke-width="1.4"/><path d="M78,205 l0,34" stroke="#4a7aa8" stroke-width="1.2"/>`+T(84,258,'Nahrung und Präparate',shade('#4a7aa8',-0.4),10,800)+T(84,271,'Menge in IE am Tag','var(--muted)',8.8,600)+an(0.3)+`</g>`;
      g+=`<g opacity="0"><rect x="180" y="75" width="130" height="52" rx="12" fill="${lg(shade('#c9966b',0.7),shade('#c9966b',0.4),90)}" stroke="#a87548" stroke-width="1.4"/>`+T(245,97,'Haut',shade('#a87548',-0.5),11,800)+T(245,113,'bildet Vitamin D3','var(--ink)',9.2,650)+pf(124,100,178,100,'#b9862b')+an(0.6)+`</g>`;
      g+=`<g opacity="0"><rect x="355" y="118" width="150" height="70" rx="14" fill="${lg(shade('#8a4f3a',0.75),shade('#8a4f3a',0.5),90)}" stroke="#8a4f3a" stroke-width="1.6"/>`+T(430,142,'Leber',shade('#8a4f3a',-0.45),11,800)+T(430,158,'Speicherform im Blut:','var(--ink)',9.2,650)+T(430,173,'25-OH-Vitamin D',shade('#8a4f3a',-0.45),10,800)+pf(312,108,353,136,'#a87548')+pf(118,222,353,170,'#4a7aa8')+an(1.0)+`</g>`;
      g+=`<g opacity="0"><rect x="352" y="214" width="156" height="44" rx="10" fill="var(--surface)" stroke="var(--tc,var(--accent))" stroke-width="1.6" stroke-dasharray="5 3"/>`+T(430,232,'Das misst das Labor','var(--tc,var(--accent))',10,800)+T(430,247,'in nmol/l oder ng/ml','var(--ink)',9.2,650)+`<path d="M430,190 L430,212" stroke="var(--tc,var(--accent))" stroke-width="1.6" stroke-dasharray="3 3"/>`+an(1.4)+`</g>`;
      g+=`<g opacity="0"><rect x="555" y="118" width="170" height="70" rx="14" fill="${lg(shade('#7a5a8a',0.78),shade('#7a5a8a',0.55),90)}" stroke="#7a5a8a" stroke-width="1.6"/>`+T(640,142,'Niere und andere Gewebe',shade('#7a5a8a',-0.45),10.5,800)+T(640,158,'machen daraus die','var(--ink)',9.2,650)+T(640,173,'aktive Form (Calcitriol)',shade('#7a5a8a',-0.45),10,800)+pf(507,153,553,153,'#8a4f3a')+an(1.8)+`</g>`;
      g+=`<g opacity="0">`+T(640,62,'Knochen','var(--ink)',10,800)+T(640,75,'Grundlage der amtlichen Werte','var(--muted)',8.6,600)+pf(640,116,640,86,'#7a5a8a')+an(2.2)+`</g>`;
      g+=`<g opacity="0">`+T(640,234,'Immunsystem, Gehirn','var(--ink)',10,800)+T(640,247,'Nehls’ Begründung für höhere Werte','var(--muted)',8.6,600)+pf(640,190,640,218,'#7a5a8a')+an(2.5)+`</g>`;
      g+=T(380,292,'Umrechnung: 40 IE = 1 Mikrogramm · 1 ng/ml = 2,5 nmol/l','var(--muted)',8.8,600);
      return {vb:'0 0 760 300', breit:true, leg:[], svg:g}; },
    grenzwerte_euweg(){ seed=8511; let g='';
      const T=(x,y,t,c='var(--ink)',s=10,w=700,a='middle')=>`<text x="${x}" y="${y}" style="fill:${c};font:${w} ${s}px var(--label);text-anchor:${a};paint-order:stroke;stroke:var(--surface);stroke-width:3px">${t}</text>`;
      const an=d=>`<animate attributeName="opacity" from="0" to="1" dur=".45s" begin="${d}s" fill="freeze"/>`;
      const pf=(x1,y1,x2,y2,c)=>{ const w=Math.atan2(y2-y1,x2-x1), ax=x2-9*Math.cos(w), ay=y2-9*Math.sin(w); return `<path d="M${x1},${y1} L${R(ax)},${R(ay)}" stroke="${c}" stroke-width="2.2" fill="none"/><path d="M${x2},${y2} L${R(ax-4.5*Math.sin(w))},${R(ay+4.5*Math.cos(w))} L${R(ax+4.5*Math.sin(w))},${R(ay-4.5*Math.cos(w))} z" fill="${c}"/>`; };
      const K=(x,y,w,h,c,a,b,d,dash)=>`<g opacity="0"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="11" fill="${lg(shade(c,0.8),shade(c,0.58),90)}" stroke="${c}" stroke-width="1.5"${dash?' stroke-dasharray="5 3"':''}/>`+T(x+w/2,y+h/2-(b?3:-4),a,shade(c,-0.5),9.6,800)+(b?T(x+w/2,y+h/2+11,b,'var(--ink)',8.8,650):'')+an(d)+`</g>`;
      g+=T(380,20,'Lithium im EU-Parlament: Antrag und Anfrage',undefined,12.5,800);
      g+=T(380,36,'(Darstellung laut Nehls, schematisch)','var(--muted)',9.5,600);
      g+=K(22,122,150,56,'#376393','Vortrag im EU-Parlament','Juni 2025',0.1);
      g+=T(310,58,'Weg 1: Antrag','#8a6d1a',9.5,800)+T(310,268,'Weg 2: Anfrage','#006f79',9.5,800);
      g+=`<g opacity="0">`+pf(174,138,226,100,'#8a6d1a')+pf(174,162,226,200,'#006f79')+an(0.5)+`</g>`;
      g+=K(228,66,164,54,'#8a6d1a','Antrag von Abgeordneten','Lithium zulassen',0.8);
      g+=K(432,66,138,54,'#8a6d1a','Gesundheitsausschuss','entscheidet, ob beraten wird',1.1);
      g+=K(606,66,136,54,'#865324','nicht auf der Tagesordnung','„de facto abgelehnt“',1.4,true);
      g+=`<g opacity="0">`+pf(394,93,430,93,'#8a6d1a')+pf(572,93,604,93,'#8a6d1a')+an(1.2)+`</g>`;
      g+=K(228,186,164,54,'#006f79','Anfragen an die EU-Kommission','warum nicht zugelassen?',1.7);
      g+=K(432,186,138,54,'#006f79','Frist für die Antwort','sechs Wochen',2.0);
      g+=K(606,186,136,54,'#605791','Antwort der Kommission','erst Bewertung durch EFSA',2.3,true);
      g+=`<g opacity="0">`+pf(394,213,430,213,'#006f79')+pf(572,213,604,213,'#006f79')+an(2.1)+`</g>`;
      g+=`<g opacity="0"><circle cx="500" cy="153" r="5" fill="#794e7f"/>`+T(512,157,'6. August 2025: Harvard-Arbeit erscheint in „Nature“','#794e7f',9.2,750,'start')+an(2.6)+`</g>`;
      g+=T(380,290,'Danach laut Nehls: zweiter Vortrag, zweiter Antrag, insgesamt drei Anfragen.','var(--muted)',8.8,600);
      g+=T(380,304,'Ergänzung: Im März 2026 endete ein Zulassungsverfahren für Lithiumorotat ohne Zulassung (Verbraucherzentrale).','var(--muted)',8.4,600);
      return {vb:'0 0 760 312', breit:true, leg:[], svg:g}; },
