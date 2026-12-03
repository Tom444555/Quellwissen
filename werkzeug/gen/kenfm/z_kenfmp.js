    kenfmp_format(){ seed=8050; let g='';
      const T=(x,y,t,c='var(--ink)',s=10,w=700,a='middle')=>`<text x="${x}" y="${y}" style="fill:${c};font:${w} ${s}px var(--label);text-anchor:${a};paint-order:stroke;stroke:var(--surface);stroke-width:3px">${t}</text>`;
      const an=d=>`<animate attributeName="opacity" from="0" to="1" dur=".45s" begin="${d}s" fill="freeze"/>`;
      g+=T(380,22,'„KenFM im Gespräch“ – so läuft ein Gespräch ab',undefined,13,800);
      g+=T(380,38,'(schematisch, nach den ausgewerteten Videos)','var(--muted)',9.5,600);
      // zwei Personen
      const P=(x,c,t1,t2,d)=>`<g opacity="0"><circle cx="${x}" cy="82" r="18" fill="${shade(c,0.7)}" stroke="${c}" stroke-width="1.6"/><path d="M${x-26},128 Q${x},96 ${x+26},128 z" fill="${shade(c,0.7)}" stroke="${c}" stroke-width="1.6"/>`+T(x,146,t1,shade(c,-0.4),10.5,800)+T(x,160,t2,'var(--muted)',9,600)+an(d)+`</g>`;
      g+=P(150,'#a0522d','Gastgeber','Ken Jebsen, fragt nach',0.2);
      g+=P(610,'#3f6e8c','Gast','wechselt je Video',0.4);
      g+=`<g opacity="0"><path d="M190,96 Q380,60 570,96" stroke="#7a6a58" stroke-width="1.6" fill="none" stroke-dasharray="5 4"/><path d="M570,112 Q380,148 190,112" stroke="#7a6a58" stroke-width="1.6" fill="none" stroke-dasharray="5 4"/>`+T(380,90,'Fragen, Gegenfragen','var(--muted)',9,650)+T(380,128,'lange Antworten','var(--muted)',9,650)+an(0.7)+`</g>`;
      // Zeitband
      const S=[['Erstkontakt','Lebensgeschichte','#8a6d1a'],['Hauptthema','Thesen des Gastes','#a0522d'],['Vertiefung','Beispiele, Bücher','#6b4f7a'],['Ausblick','Auswege, Schlusszitat','#5a7a4a']];
      g+=T(380,188,'Ablauf, oft zwei bis drei Stunden',undefined,11,800);
      S.forEach((s,i)=>{ const x=40+i*172; g+=`<g opacity="0"><rect x="${x}" y="200" width="164" height="54" rx="10" fill="${lg(shade(s[2],0.8),shade(s[2],0.6),90)}" stroke="${s[2]}" stroke-width="1.3"/>`+T(x+82,222,s[0],shade(s[2],-0.45),11,800)+T(x+82,239,s[1],'var(--ink)',9,600)+an(1+i*0.3)+`</g>`; });
      g+=`<path d="M40,268 L720,268" stroke="var(--line)" stroke-width="2"/><path d="M720,268 L711,263.5 L711,272.5 z" fill="var(--line)"/>`;
      g+=T(40,284,'Beginn','var(--muted)',9,600,'start')+T(720,284,'Ende','var(--muted)',9,600,'end');
      return {vb:'0 0 760 300', breit:true, leg:[], svg:g}; },
    kenfmp_stationen(){ seed=8051; let g='';
      const T=(x,y,t,c='var(--ink)',s=10,w=700,a='middle')=>`<text x="${x}" y="${y}" style="fill:${c};font:${w} ${s}px var(--label);text-anchor:${a};paint-order:stroke;stroke:var(--surface);stroke-width:3px">${t}</text>`;
      const an=d=>`<animate attributeName="opacity" from="0" to="1" dur=".45s" begin="${d}s" fill="freeze"/>`;
      g+=T(380,22,'Stationen von KenFM',undefined,13,800);
      g+=T(380,38,'belegte Daten; ❓ = Quellen uneinig oder nicht gefunden','var(--muted)',9.5,600);
      g+=`<path d="M40,150 L725,150" stroke="#7a6a58" stroke-width="3" stroke-linecap="round"/>`;
      const E=[[2001,'2001','Sendung „KenFM“','auf Radio Fritz','#8a6d1a'],[2011,'2011','RBB beendet','die Zusammenarbeit','#a0522d'],[2012,'2012','Portal KenFM','im Netz','#a0522d'],[2016,'2016','rund 100.000','Besucher am Tag','#6b4f7a'],[2020.9,'11/2020 oder 1/2021 ❓','YouTube sperrt','den Kanal','#3f6e8c'],[2021.12,'15.02.2021','Schreiben der','Medienanstalt','#3f6e8c'],[2021.45,'Juni 2021','KenFM eingestellt,','weiter als apolut','#3f6e8c'],[2021.8,'Okt. 2021','Verfahren','eingestellt','#3f6e8c'],[2026,'2026 ❓','„KenFM Classics“','Wiederveröffentlichung','#5a7a4a']];
            E.forEach((e,i)=>{ const x=R(70+i*(620/8)), up=i%2==0, y0=up?62:172; g+=`<g opacity="0"><circle cx="${x}" cy="150" r="6" fill="${e[4]}" stroke="var(--surface)" stroke-width="2"/><path d="M${x},${up?144:156} L${x},${up?y0+46:y0}" stroke="${e[4]}" stroke-width="1.2"/>`+T(x,y0+8,e[1],shade(e[4],-0.45),9.5,800)+T(x,y0+22,e[2],'var(--ink)',8.5,600)+T(x,y0+34,e[3],'var(--ink)',8.5,600)+an(0.2+i*0.25)+`</g>`; });
      g+=T(380,272,'gleiche Abstände – nicht maßstäblich nach Jahren','var(--muted)',8.5,600);
      return {vb:'0 0 760 290', breit:true, leg:[], svg:g}; },
