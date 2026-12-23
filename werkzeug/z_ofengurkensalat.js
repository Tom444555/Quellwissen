    ofengurkensalat_bild(){ seed=2801; let g='';
      const T=(x,y,t,c='var(--muted)',s=15,w=700,a='middle')=>`<text x="${x}" y="${y}" style="fill:${c};font:${w} ${s}px var(--label);text-anchor:${a};paint-order:stroke;stroke:var(--surface);stroke-width:3">${t}</text>`;
      g+=`<rect x="10" y="262" width="400" height="34" rx="6" fill="${lg('#c9a678','#9a7448',90)}" stroke="#6e4e2a" stroke-width="1.2"/>`;
      // Schüssel hinten, Salat, Schüssel vorn
      g+=`<ellipse cx="205" cy="276" rx="130" ry="13" fill="#000" opacity=".25"/><ellipse cx="205" cy="150" rx="176" ry="50" fill="#b8bfc4" stroke="#6a7278" stroke-width="1.5"/><ellipse cx="205" cy="152" rx="164" ry="42" fill="#efe9d2"/>`;
      const wuerfel=(x,y,s,w)=>`<g transform="translate(${x} ${y}) rotate(${w}) scale(${s})"><path d="M-15,-7 L0,-14 L15,-7 L0,0 Z" fill="#f2cf78" stroke="#8a5a1c" stroke-width="1"/><path d="M-15,-7 L0,0 V16 L-15,9 Z" fill="${lg('#e0ac4c','#b97a2a',90)}" stroke="#8a5a1c" stroke-width="1"/><path d="M15,-7 L0,0 V16 L15,9 Z" fill="${lg('#c98f38','#9a5e20',90)}" stroke="#8a5a1c" stroke-width="1"/><path d="M-13,-7 L0,-13 L6,-10" stroke="#a8651e" stroke-width="2" fill="none" opacity=".6"/></g>`;
      const gurke=(x,y,s,w)=>`<g transform="translate(${x} ${y}) rotate(${w}) scale(${s})"><path d="M-17,0 A17,15 0 0 1 17,0 Z" fill="#dcebb4" stroke="#2f6a2a" stroke-width="3.2" stroke-linejoin="round"/><path d="M-9,-3 A9,8 0 0 1 9,-3" fill="none" stroke="#b4cf86" stroke-width="2"/>${[-6,0,6].map(k=>`<ellipse cx="${k}" cy="-4" rx="1.4" ry="2.4" fill="#f6f4dc" stroke="#a8b878" stroke-width=".5"/>`).join('')}</g>`;
      const zwiebel=(x,y,w)=>`<g transform="translate(${x} ${y}) rotate(${w})"><path d="M-15,4 Q0,-13 15,4" stroke="#8a2a62" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M-13,5 Q0,-8 13,5" stroke="#f0d4e6" stroke-width="2.4" fill="none" stroke-linecap="round"/></g>`;
      const dill=(x,y,w,s=1)=>{ let o=`<g transform="translate(${x} ${y}) rotate(${w}) scale(${s})"><path d="M0,0 V-34" stroke="#3e7a2e" stroke-width="1.6"/>`; for(let i=0;i<7;i++) for(const v of [-1,1]) o+=`<path d="M0,${-6-i*4} l${v*(12-i)},-7 M${v*5},${-9-i*4} l${v*5},1" stroke="#4e9038" stroke-width="1.1" stroke-linecap="round" fill="none"/>`; return o+'</g>'; };
      for(let i=0;i<46;i++){ const a=rnd()*6.28, r=Math.sqrt(rnd()), x=R(205+Math.cos(a)*r*138), y=R(142+Math.sin(a)*r*26-(1-r)*30), k=i%5;
        g+= k<2?wuerfel(x,y,R(.8+rnd()*.25),R(rnd()*50-25)) : k<4?gurke(x,y,R(.8+rnd()*.3),R(rnd()*80-40)) : zwiebel(x,y,R(rnd()*140-70)); }
      for(let i=0;i<34;i++) g+=`<path d="M${R(90+rnd()*230)},${R(108+rnd()*52)} l${R(rnd()*8-4)},${R(rnd()*5-2)}" stroke="#4e8a34" stroke-width="1.8" stroke-linecap="round"/>`;
      g+=dill(196,116,-24,1.1)+dill(214,114,14,1.15);
      g+=`<path d="M29,152 Q34,268 150,276 H260 Q376,268 381,152 Q352,202 205,202 Q58,202 29,152 Z" fill="${lg('#f0f2f2','#a8b0b6',90)}" stroke="#6a7278" stroke-width="1.5"/><path d="M52,196 Q70,250 140,264" stroke="#fff" stroke-width="6" fill="none" opacity=".55" stroke-linecap="round"/>`;
      // Zitronenhälfte
      g+=`<circle cx="372" cy="262" r="28" fill="#f2cf38" stroke="#a8861a" stroke-width="1.4"/><circle cx="372" cy="262" r="23" fill="#fbf4cc"/>`;
      for(let k=0;k<8;k++) g+=`<path d="M372,262 L372,242 A20,20 0 0 1 385,247 Z" fill="#f6dc5a" stroke="#fbf4cc" stroke-width="2" transform="rotate(${k*45} 372 262)"/>`;
      g+=T(210,322,'Ofenkartoffeln, Gurke, rote Zwiebel, Dill');
      return {vb:'0 0 420 336', breit:true, leg:[], svg:g}; },
    ofengurkensalat_leiste(){ seed=2802; let g='';
      const txt=(x,y,t,s=13,c='var(--ink)')=>`<text x="${x}" y="${y}" style="fill:${c};font:800 ${s}px var(--label);text-anchor:middle">${t}</text>`;
      const W=(x,y,s=9,c='#e8c878')=>`<path d="M${x-s},${y-s*.5} L${x},${y-s} L${x+s},${y-s*.5} V${y+s*.6} L${x},${y+s*1.1} L${x-s},${y+s*.6} Z" fill="${c}" stroke="#8a5a1c" stroke-width="1"/><path d="M${x-s},${y-s*.5} L${x},${y} L${x+s},${y-s*.5} M${x},${y} V${y+s*1.1}" stroke="#8a5a1c" stroke-width=".9" fill="none"/>`;
      const G=(x,y)=>`<path d="M${x-10},${y} A10,9 0 0 1 ${x+10},${y} Z" fill="#dcebb4" stroke="#2f6a2a" stroke-width="2"/>`;
      const Z1=(x,y)=>`<path d="M${x-9},${y+3} Q${x},${y-9} ${x+9},${y+3}" stroke="#8a2a62" stroke-width="3" fill="none" stroke-linecap="round"/>`;
      const S=(x,y,w,h)=>`<path d="M${x-w/2},${y} Q${x-w/2},${y+h} ${x},${y+h} Q${x+w/2},${y+h} ${x+w/2},${y} Z" fill="${lg('#d8dce0','#8a9098',0)}" stroke="#5a6068" stroke-width="1.3"/>`;
      const messer=`<g><path d="M0,0 L58,0 Q56,14 40,15 L0,13 Z" fill="${lg('#eef2f4','#a8b0b8',90)}" stroke="#5a6068"/><rect x="-32" y="0" width="32" height="11" rx="4" fill="#4a3020"/><animateTransform attributeName="transform" type="translate" values="0 0;0 9;0 0" dur="1.6s" repeatCount="indefinite"/></g>`;
      const brett=`<rect x="14" y="140" width="122" height="22" rx="5" fill="${lg('#c9a678','#9a7448',90)}" stroke="#6e4e2a"/>`;
      const blech=[0,1,2,3].map(i=>[0,1].map(r=>W(38+i*25,122+r*24,8,'#eab848')).join('')).join('');
      const P=[
        ['1 · Kartoffeln in 2-cm-Würfel', brett+[34,60,86,112].map(x=>W(x,128,10,'#f2dc9a')).join('')+`<g transform="translate(66 76)">${messer}</g>`+txt(75,52,'2 cm')],
        ['2 · 200 °C, 30–35 Min., wenden', `<rect x="12" y="62" width="126" height="122" rx="8" fill="${lg('#3a3e44','#5a5f66',90)}" stroke="#22262a"/><rect x="22" y="78" width="106" height="92" rx="4" fill="${lg('#ffb050','#c8501a',90)}" opacity=".8"/><path d="M22,164 H128" stroke="#3a3e44" stroke-width="3"/>`+blech+txt(75,50,'200 °C')],
        ['3 · Gurke salzen, ausdrücken', brett+[32,54,76,98,120].map(x=>G(x,138)).join('')+[0,1,2,3,4,5].map(i=>`<circle cx="${40+i*14}" cy="84" r="2" fill="var(--ink)" opacity=".7"><animate attributeName="cy" values="74;124" dur="1.5s" begin="${i*.22}s" repeatCount="indefinite"/></circle>`).join('')+txt(75,52,'10 Min.')],
        ['4 · Soße glatt rühren', S(75,118,100,60)+`<ellipse cx="75" cy="118" rx="46" ry="11" fill="#f8f2d8" stroke="#c8bc90"/>`+[...Array(12)].map(()=>`<circle cx="${R(42+rnd()*66)}" cy="${R(112+rnd()*12)}" r="1.5" fill="#4e8a34"/>`).join('')+`<g><path d="M75,54 V116" stroke="#4a4f56" stroke-width="4" stroke-linecap="round"/><ellipse cx="75" cy="106" rx="8" ry="15" fill="none" stroke="#4a4f56" stroke-width="2"/><animateTransform attributeName="transform" type="translate" values="-18 0;18 0;-18 0" dur="1.8s" repeatCount="indefinite"/></g>`],
        ['5 · Kartoffeln abkühlen lassen', `<rect x="12" y="140" width="126" height="10" rx="3" fill="${lg('#c8ccd2','#8a9098',90)}" stroke="#5a6068"/>`+[32,54,76,98,120].map(x=>W(x,130,9,'#eab848')).join('')+[0,1,2].map(i=>`<path d="M${50+i*24},110 q-6,-12 0,-24 q6,-10 0,-20" stroke="#9ab0bc" stroke-width="3" fill="none" stroke-linecap="round"><animate attributeName="opacity" values=".1;.8;.1" dur="2.4s" begin="${i*.5}s" repeatCount="indefinite"/></path>`).join('')+txt(75,52,'10–15 Min.')],
        ['6 · Mischen, Kräuter darüber', W(50,108)+G(72,108)+Z1(94,104)+W(108,112)+G(40,120)+W(84,116)+S(75,118,108,60)+[...Array(12)].map(()=>`<path d="M${R(38+rnd()*74)},${R(88+rnd()*20)} l4,-3" stroke="#4e8a34" stroke-width="2" stroke-linecap="round"/>`).join('')]];
      // zwei Reihen zu drei Bildern, damit es am Handy lesbar bleibt
      P.forEach(([t,b],i)=>{ const x=(i%3)*150, y=Math.floor(i/3)*222, [a,...r]=t.split(', '); const z=r.length?[a+',',r.join(', ')]:(()=>{ const w=t.split(' '); let l='',m=''; for(const k of w){ if(!m&&(l+' '+k).trim().length<=19) l=(l+' '+k).trim(); else m=(m+' '+k).trim(); } return [l,m]; })();
        g+=`<g transform="translate(${x} ${y-24})">${b}</g>`+z.map((q,k)=>txt(x+75,y+182+k*16,q,12.5,'var(--ink)')).join(''); });
      g+=`<path d="M150,14 V204 M300,14 V204 M150,236 V428 M300,236 V428 M10,214 H440" stroke="var(--line)" stroke-width="1"/>`;
      return {vb:'0 0 450 434', breit:true, leg:[], svg:g}; },
