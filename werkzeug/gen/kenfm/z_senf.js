    senf_muster(){ seed=8000; let g='';
      const T=(x,y,t,c='var(--ink)',s=10,w=700,a='middle')=>`<text x="${x}" y="${y}" style="fill:${c};font:${w} ${s}px var(--label);text-anchor:${a};paint-order:stroke;stroke:var(--surface);stroke-width:3px">${t}</text>`;
      const an=d=>`<animate attributeName="opacity" from="0" to="1" dur=".45s" begin="${d}s" fill="freeze"/>`;
      const pf=(x1,y1,x2,y2,c)=>{ const w=Math.atan2(y2-y1,x2-x1), ax=x2-9*Math.cos(w), ay=y2-9*Math.sin(w); return `<path d="M${x1},${y1} L${R(ax)},${R(ay)}" stroke="${c}" stroke-width="2.2" fill="none"/><path d="M${x2},${y2} L${R(ax-4.5*Math.sin(w))},${R(ay+4.5*Math.cos(w))} L${R(ax+4.5*Math.sin(w))},${R(ay-4.5*Math.cos(w))} z" fill="${c}"/>`; };
      const K=(x,y,w,h,c,t1,t2,t3,d)=>`<g opacity="0"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="12" fill="${lg(shade(c,0.78),shade(c,0.55),90)}" stroke="${c}" stroke-width="1.5"/>`+T(x+w/2,y+22,t1,shade(c,-0.45),12,800)+T(x+w/2,y+39,t2,'var(--ink)',9.5,650)+(t3?T(x+w/2,y+53,t3,'var(--ink)',9.5,650):'')+an(d)+`</g>`;
      g+=T(380,22,'Kreditbedarf – Verschuldung – Enteignung',undefined,13,800);
      g+=T(380,38,'(Darstellung laut Senf, schematisch)','var(--muted)',9.5,600);
      g+=K(40,58,190,66,'#8a6d1a','Kreditbedarf','Ernte reicht nicht,','Geld fehlt',0.2);
      g+=K(285,58,190,66,'#a0522d','Verschuldung','Zins und Zinseszins','laufen weiter',0.6);
      g+=K(530,58,190,66,'#6b4f7a','Enteignung','Pfand fällt an den','Gläubiger',1.0);
      g+=`<g opacity="0">`+pf(232,91,281,91,'#8a6d1a')+pf(477,91,526,91,'#a0522d')+an(0.8)+`</g>`;
      // Rücklauf: wer enteignet ist, braucht wieder Kredit
      g+=`<g opacity="0"><path d="M625,126 C625,160 135,160 135,130" stroke="#7a6a58" stroke-width="1.8" stroke-dasharray="5 4" fill="none"/><path d="M135,128 L130.5,138 L139.5,138 z" fill="#7a6a58"/>`+T(380,172,'neue Runde: wer sein Pfand verloren hat, braucht wieder Kredit','var(--muted)',9,650)+an(1.3)+`</g>`;
      // Variationen
      g+=T(380,192,'Dasselbe Thema in Variationen – so erzählt es Senf',undefined,11,800);
      const V=[['Josef in Ägypten','Geld, Vieh, Boden,','dann Leibeigenschaft','#8a6d1a'],['Frühes Rom','Land verteilt, dann','verpfändet','#a0522d'],['Bauernbefreiung','Freikauf auf Kredit,','Land verloren','#6b4f7a'],['Heute','Häuslebauer, Firmen,','Staaten','#3f6e8c']];
      V.forEach((v,i)=>{ const x=30+i*180; g+=`<g opacity="0"><rect x="${x}" y="202" width="160" height="58" rx="10" fill="${shade(v[3],0.82)}" stroke="${v[3]}" stroke-width="1.2" stroke-dasharray="${i==3?'0':'4 3'}"/>`+T(x+80,220,v[0],shade(v[3],-0.4),10.5,800)+T(x+80,236,v[1],'var(--ink)',9,600)+T(x+80,249,v[2],'var(--ink)',9,600)+an(1.6+i*0.25)+`</g>`; });
      g+=`<g opacity="0"><rect x="150" y="272" width="460" height="34" rx="17" fill="${shade('#5a7a4a',0.8)}" stroke="#5a7a4a" stroke-width="1.3"/>`+T(380,293,'Ausweg laut Senf: Geld muss umlaufen (Umlaufsicherung), Geldschöpfung in öffentliche Hand','#3d5532',9.5,700)+an(2.8)+`</g>`;
      return {vb:'0 0 760 320', breit:true, leg:[], svg:g}; },
    senf_bilanz(){ seed=8001; let g='';
      const T=(x,y,t,c='var(--ink)',s=10,w=700,a='middle')=>`<text x="${x}" y="${y}" style="fill:${c};font:${w} ${s}px var(--label);text-anchor:${a};paint-order:stroke;stroke:var(--surface);stroke-width:3px">${t}</text>`;
      const an=d=>`<animate attributeName="opacity" from="0" to="1" dur=".45s" begin="${d}s" fill="freeze"/>`;
      g+=T(380,22,'Ein Kredit schafft neues Buchgeld',undefined,13,800);
      g+=T(380,38,'nach Bank of England (2014) und Bundesbank – vereinfacht','var(--muted)',9.5,600);
      // T-Konto der Bank
      g+=`<rect x="40" y="56" width="380" height="170" rx="12" fill="${lg('#f6efe2','#ece0c8',90)}" stroke="#8a6d1a" stroke-width="1.4"/>`;
      g+=T(230,76,'Bilanz der Bank',shade('#8a6d1a',-0.45),12,800);
      g+=`<path d="M60,86 L400,86 M230,86 L230,172" stroke="#8a6d1a" stroke-width="1.6"/>`;
      g+=T(145,104,'Aktiva','var(--muted)',10,700)+T(315,104,'Passiva','var(--muted)',10,700);
      g+=`<g opacity="0"><rect x="66" y="120" width="150" height="46" rx="8" fill="${shade('#3f6e8c',0.8)}" stroke="#3f6e8c"/>`+T(141,139,'Kredit an Kundin','#2c4d63',10,800)+T(141,155,'+ 20.000 €','var(--ink)',10,700)+an(0.3)+`</g>`;
      g+=`<g opacity="0"><rect x="244" y="120" width="150" height="46" rx="8" fill="${shade('#a0522d',0.8)}" stroke="#a0522d"/>`+T(319,139,'Guthaben der Kundin','#6b3519',10,800)+T(319,155,'+ 20.000 €','var(--ink)',10,700)+an(0.7)+`</g>`;
      g+=`<g opacity="0">`+T(230,190,'beide Seiten wachsen gleichzeitig:','var(--ink)',9.5,650)+T(230,205,'„Bilanzverlängerung“ – das Guthaben ist neues Geld','var(--ink)',9.5,650)+an(1.1)+`</g>`;
      // Grenzen
      g+=T(590,66,'Was es begrenzt',undefined,12,800);
      const G2=[['Notenbanken:','Zinspolitik der Zentralbank','#3f6e8c'],['Notenbanken:','Mindestreserve (1 %), Offenmarkt','#3f6e8c'],['Senf:','Barabhebungen der Kunden','#7a6a58'],['Senf:','Zahlungen an andere Banken','#7a6a58']];
      G2.forEach((v,i)=>{ const y=80+i*38; g+=`<g opacity="0"><rect x="460" y="${y}" width="262" height="30" rx="8" fill="${shade(v[2],0.84)}" stroke="${v[2]}" stroke-width="1.1"/>`+T(470,y+19,v[0],shade(v[2],-0.4),9.5,800,'start')+T(552,y+19,v[1],'var(--ink)',9.5,600,'start')+an(1.4+i*0.3)+`</g>`; });
      g+=T(380,262,'Wird das Geld bar abgehoben oder an eine andere Bank überwiesen, braucht die Bank Zentralbankgeld.','var(--muted)',9,600);
      g+=T(380,278,'Den Ausdruck „aus dem Nichts“ verwenden die Notenbanken nicht.','var(--muted)',9,600);
      return {vb:'0 0 760 300', breit:true, leg:[], svg:g}; },
