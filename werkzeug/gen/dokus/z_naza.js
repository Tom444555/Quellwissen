    naza_ablauf(){ seed=8160; let g='';
      const T=(x,y,t,c='var(--ink)',s=10,w=700,a='middle')=>`<text x="${x}" y="${y}" style="fill:${c};font:${w} ${s}px var(--label);text-anchor:${a};paint-order:stroke;stroke:var(--surface);stroke-width:3px">${t}</text>`;
      const W=(x,y,t,s=12)=>`<text x="${x}" y="${y}" style="fill:#fff;font:800 ${s}px var(--label);text-anchor:middle">${t}</text>`;
      const an=d=>`<animate attributeName="opacity" from="0" to="1" dur=".45s" begin="${d}s" fill="freeze"/>`;
      g+=T(210,22,'Von der Telefonnummer zum Angriff',undefined,13.5,800);
      g+=T(210,38,'Ablauf laut den Befragten – schematisch;','var(--muted)',10,600)+T(210,51,'die Armee bestreitet diese Darstellung','var(--muted)',10,600);
      const S=[['Überwachen','alle Telefone: Gespräche und Standort','#3f6e8c'],['Markieren','„Lavender“ vergibt Punkte je Merkmal','#6b4f7a'],['Orten','Signale in der Nacht ergeben das Wohnhaus','#8a6d1a'],['Abwarten','„Where’s Daddy“: Ist er zu Hause?','#a0522d'],
        ['NAZA schätzen','Wie viele Zivilisten sind im Haus?','#7a6a58'],['Freigeben','bis zum Richtwert, darüber höhere Stelle','#5a7a4a'],['Angreifen','nachts, aus der Ferne','#8d4a43']];
      S.forEach((s,i)=>{ const y=64+i*60; g+=`<g opacity="0"><rect x="30" y="${y}" width="360" height="48" rx="10" fill="${lg(shade(s[2],0.82),shade(s[2],0.62),90)}" stroke="${s[2]}" stroke-width="1.3"/><circle cx="56" cy="${y+24}" r="13" fill="${s[2]}"/>`+W(56,y+28.5,i+1)+T(80,y+21,s[0],shade(s[2],-0.45),12.5,800,'start')+T(80,y+37,s[1],'var(--ink)',10,600,'start')+an(0.2+i*0.3)+`</g>`;
        if(i<6) g+=`<path d="M210,${y+50} v5" stroke="#7a6a58" stroke-width="1.6"/><path d="M210,${y+59} l-5,-6 h10 z" fill="#7a6a58"/>`; });
      g+=`<g opacity="0">`+T(210,494,'Die Zahl aus Schritt 5 heißt bei den Befragten „NAZA“.',undefined,10.5,700)+T(210,511,'Laut Armee prüfen Analysten jedes Ziel; „Lavender“ sei','var(--muted)',9.5,600)+T(210,524,'eine Datenbank, keine Liste von Zielen.','var(--muted)',9.5,600)+an(2.5)+`</g>`;
      return {vb:'0 0 420 536', breit:true, leg:[], svg:g}; },
    naza_rechnung(){ seed=8161; let g='';
      const T=(x,y,t,c='var(--ink)',s=10,w=700,a='middle')=>`<text x="${x}" y="${y}" style="fill:${c};font:${w} ${s}px var(--label);text-anchor:${a};paint-order:stroke;stroke:var(--surface);stroke-width:3px">${t}</text>`;
      const W=(x,y,t,c='#2b2b2b',s=11)=>`<text x="${x}" y="${y}" style="fill:${c};font:800 ${s}px var(--label);text-anchor:middle">${t}</text>`;
      const an=d=>`<animate attributeName="opacity" from="0" to="1" dur=".45s" begin="${d}s" fill="freeze"/>`;
      g+=T(210,22,'Karte der Quadrate und Rechnung im Film',undefined,13.5,800);
      g+=T(210,38,'nach einem Befragten (Minute 43 bis 46) – schematisch,','var(--muted)',10,600)+T(210,51,'außerhalb des Films nicht belegt','var(--muted)',10,600);
      const F={25:'#8fb37a',50:'#dcc15a',75:'#c9685b',100:'#f4f1ea'}, M=[[100,75,50,25],[75,50,25,25],[50,25,25,100]];
      g+=T(210,74,'Anteil der Bewohner, die noch da sind',undefined,11,800);
      M.forEach((z,r)=>z.forEach((v,c)=>{ const x=34+c*88, y=84+r*44; g+=`<g opacity="0"><rect x="${x}" y="${y}" width="84" height="40" rx="5" fill="${F[v]}" stroke="#7a6a58" stroke-width="1"/>`+W(x+42,y+25,v+' %')+(v===25?`<circle cx="${x+72}" cy="${y+11}" r="5.5" fill="none" stroke="#2b2b2b" stroke-width="1.6"/><circle cx="${x+72}" cy="${y+11}" r="1.8" fill="#2b2b2b"/>`:'')+an(0.2+(r*4+c)*0.08)+`</g>`; }));
      g+=`<g opacity="0"><rect x="34" y="218" width="348" height="20" rx="5" fill="#9a7fb0" stroke="#7a6a58" stroke-width="1"/>`+W(208,232,'Süden: 300 %','#fff',10.5)+an(1.3)+`</g>`;
      g+=`<circle cx="42" cy="256" r="5.5" fill="none" stroke="var(--ink)" stroke-width="1.6"/><circle cx="42" cy="256" r="1.8" fill="var(--ink)"/>`+T(54,260,'laut dem Befragten: hier wurde bombardiert','var(--ink)',10,650,'start');
      g+=T(34,277,'grün 25 % · gelb 50 % · rot 75 % · weiß 100 % (Farben laut Film)','var(--muted)',9.5,600,'start');
      g+=`<path d="M34,290 H386" stroke="var(--line)" stroke-width="1.5"/>`;
      g+=T(210,310,'So rechnet er mit den Filmemachern nach',undefined,11,800);
      for(let i=0;i<8;i++){ const x=30+i*46, y=320; let h=`<g opacity="0"><rect x="${x}" y="${y}" width="38" height="52" rx="3" fill="${lg('#e6dccb','#cbbda6',90)}" stroke="#7a6a58" stroke-width="1.2"/><path d="M${x+19},${y} V${y+52}" stroke="#7a6a58" stroke-width="1"/>`;
        for(let f=1;f<4;f++) h+=`<path d="M${x},${y+f*13} H${x+38}" stroke="#7a6a58" stroke-width="0.8"/>`;
        for(let f=0;f<4;f++) h+=`<rect x="${x+6}" y="${y+f*13+4}" width="7" height="6" fill="#5d7f96"/><rect x="${x+25}" y="${y+f*13+4}" width="7" height="6" fill="#5d7f96"/>`;
        g+=h+an(1.5+i*0.1)+`</g>`; }
      g+=`<g opacity="0">`+T(210,394,'8 Gebäude × 8 Wohnungen × 5 Menschen = 320',undefined,11.5,800)+an(2.4)+`</g>`;
      g+=`<g opacity="0">`+T(210,414,'davon 25 % noch da = 80 Menschen','#8d4a43',12.5,800)+an(2.8)+`</g>`;
      g+=`<g opacity="0">`+T(210,434,'vier Stockwerke, je zwei Wohnungen; „eher mehr“ Gebäude','var(--muted)',9.5,600)+T(210,448,'Die Rechnung stimmt – die Annahmen sind nicht nachprüfbar.','var(--muted)',9.5,600)+an(3.1)+`</g>`;
      return {vb:'0 0 420 460', breit:true, leg:[], svg:g}; },
