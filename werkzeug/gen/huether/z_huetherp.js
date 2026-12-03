    huetherp_beduerfnisse(){ seed=7101; let g='';
      const T=(x,y,t,c='var(--ink)',s=10,w=700,a='middle')=>`<text x="${x}" y="${y}" style="fill:${c};font:${w} ${s}px var(--label);text-anchor:${a};paint-order:stroke;stroke:var(--surface);stroke-width:3px">${t}</text>`;
      const F=(i,inner)=>`<g opacity="0">${inner}<animate attributeName="opacity" from="0" to="1" dur=".45s" begin="${(0.15+i*0.3).toFixed(2)}s" fill="freeze"/></g>`;
      g+=T(380,22,'Zwei Grundbedürfnisse – Darstellung laut Hüther (schematisch, keine Messwerte)',undefined,12.5,800);
      g+=F(0,`<circle cx="305" cy="150" r="110" fill="${lg('#d9c08a','#c9a45c',100)}" opacity=".72" stroke="${shade('#c9a45c',-0.3)}" stroke-width="1.3"/>`+T(262,128,'Verbundenheit',shade('#7a5a1a',-0.2),13,800)+T(262,146,'dazugehören,','var(--ink)',9.5,650)+T(262,160,'gesehen werden','var(--ink)',9.5,650));
      g+=F(1,`<circle cx="455" cy="150" r="110" fill="${lg('#a9c79a','#6f9f6a',100)}" opacity=".72" stroke="${shade('#6f9f6a',-0.3)}" stroke-width="1.3"/>`+T(498,128,'Wachsen',shade('#2f5a2a',-0.2),13,800)+T(498,146,'entdecken,','var(--ink)',9.5,650)+T(498,160,'selbst gestalten','var(--ink)',9.5,650));
      g+=F(2,T(380,196,'Entfaltung',shade('#4a3a1a',-0.2),12,800)+T(380,210,'wenn beides','var(--ink)',9,650)+T(380,222,'gestillt ist','var(--ink)',9,650));
      const C=['einladen','ermutigen','inspirieren']; let c='';
      C.forEach((t,i)=>{ c+=`<rect x="${214+i*114}" y="266" width="104" height="22" rx="12" fill="${shade('#e9dcc0',-0.04*i)}" stroke="#a88a4a"/>`+T(266+i*114,281,t,'var(--ink)',10,750); });
      g+=F(3,c+T(150,281,'statt belehren:','var(--muted)',9.5,650));
      return {vb:'0 0 760 296', breit:true, leg:[], svg:g}; },
    huetherp_stationen(){ seed=7102; let g='';
      const T=(x,y,t,c='var(--ink)',s=10,w=700,a='middle')=>`<text x="${x}" y="${y}" style="fill:${c};font:${w} ${s}px var(--label);text-anchor:${a};paint-order:stroke;stroke:var(--surface);stroke-width:3px">${t}</text>`;
      const F=(i,inner)=>`<g opacity="0">${inner}<animate attributeName="opacity" from="0" to="1" dur=".45s" begin="${(0.15+i*0.25).toFixed(2)}s" fill="freeze"/></g>`;
      const X=j=>R(60+(j-1951)/75*640), Y=150, bl='#3f6f88', gr='#6f9f6a', oc='#b8862f';
      g+=T(380,22,'Stationen von Gerald Hüther (belegte Jahre, siehe Tabelle)',undefined,12.5,800);
      g+=`<line x1="50" y1="${Y}" x2="712" y2="${Y}" stroke="var(--line)" stroke-width="2"/>`;
      [1951,1960,1970,1980,1990,2000,2010,2020].forEach(j=>{ g+=`<line x1="${X(j)}" y1="${Y-4}" x2="${X(j)}" y2="${Y+4}" stroke="var(--muted)"/>`+T(X(j),Y+18,j,'var(--muted)',8.5,600); });
      const P=(j,f)=>`<circle cx="${X(j)}" cy="${Y}" r="6" fill="${f}" stroke="${shade(f,-0.35)}" stroke-width="1.2"/>`;
      g+=F(0,P(1951,oc)+`<line x1="${X(1951)}" y1="${Y-8}" x2="${X(1951)}" y2="100" stroke="${oc}"/>`+T(44,84,'1951','var(--ink)',10.5,800,'start')+T(44,97,'geboren in Emleben','var(--ink)',9.5,650,'start'));
      g+=F(1,T(X(1972),196,'Biologiestudium und','var(--ink)',9.5,650)+T(X(1972),209,'Promotion in Leipzig','var(--ink)',9.5,650));
      g+=F(2,P(1979,bl)+`<line x1="${X(1979)}" y1="${Y-8}" x2="${X(1979)}" y2="100" stroke="${bl}"/>`+T(X(1979),70,'ab 1979','var(--ink)',10.5,800)+T(X(1979),84,'Max-Planck-Institut','var(--ink)',9.5,650)+T(X(1979),97,'Göttingen','var(--ink)',9.5,650));
      g+=F(3,`<rect x="${X(1994)}" y="${Y+26}" width="${X(2006)-X(1994)}" height="9" rx="4" fill="${gr}"/>`+T(R((X(1994)+X(2006))/2),200,'1994–2006','var(--ink)',10.5,800)+T(R((X(1994)+X(2006))/2),214,'eigene Forschungsabteilung,','var(--ink)',9.5,650)+T(R((X(1994)+X(2006))/2),227,'Psychiatrische Klinik','var(--ink)',9.5,650));
      g+=F(4,`<rect x="${X(2004)}" y="${Y-34}" width="${X(2016)-X(2004)}" height="9" rx="4" fill="${bl}"/>`+T(R((X(2004)+X(2016))/2),84,'2004–2016','var(--ink)',10.5,800)+T(R((X(2004)+X(2016))/2),97,'Professor für Neurobiologie','var(--ink)',9.5,650));
      g+=F(5,P(2015,oc)+`<line x1="${X(2015)}" y1="${Y+8}" x2="${X(2015)}" y2="246" stroke="${oc}"/>`+T(X(2015),260,'seit 2015','var(--ink)',10.5,800)+T(X(2015),274,'Akademie für Potentialentfaltung','var(--ink)',9.5,650));
      return {vb:'0 0 760 292', breit:true, leg:[], svg:g}; },
