    burgerbuns_bild(){ seed=2701; let g='';
      const T=(x,y,t,c='var(--muted)',s=11,w=700,a='middle')=>`<text x="${x}" y="${y}" style="fill:${c};font:${w} ${s}px var(--label);text-anchor:${a};paint-order:stroke;stroke:var(--surface);stroke-width:3">${t}</text>`;
      g+=`<rect x="40" y="196" width="680" height="30" rx="6" fill="${lg('#c9a678','#9a7448',90)}" stroke="#6e4e2a" stroke-width="1.2"/>`;
      const bun=(x,y,s)=>{ let o=`<ellipse cx="${x}" cy="${y+40*s}" rx="${78*s}" ry="${14*s}" fill="#000" opacity=".22"/>`
        +`<path d="M${x-76*s},${y+36*s} Q${x-80*s},${y-34*s} ${x},${y-40*s} Q${x+80*s},${y-34*s} ${x+76*s},${y+36*s} Z" fill="${lg('#e8a248','#a85a1c',90)}" stroke="#7a3e12" stroke-width="1.3"/>`
        +`<path d="M${x-70*s},${y+30*s} Q${x},${y+44*s} ${x+70*s},${y+30*s}" stroke="#f2d39a" stroke-width="${5*s}" fill="none" opacity=".7"/>`
        +`<ellipse cx="${x-22*s}" cy="${y-18*s}" rx="${26*s}" ry="${10*s}" fill="#fff" opacity=".18"/>`;
        for(let i=0;i<34;i++){ const u=rnd()*2-1, k=1-u*u; o+=`<ellipse cx="${R(x+u*62*s)}" cy="${R(y-34*s*k+rnd()*26*s*k+4*s)}" rx="${R(2.6*s)}" ry="${R(1.3*s)}" fill="#f6ecd2" stroke="#b8935a" stroke-width=".4"/>`; }
        return o; };
      g+=bun(170,150,1)+bun(330,140,1.08)+bun(480,156,.94);
      // Soße im Schälchen
      g+=`<ellipse cx="640" cy="186" rx="62" ry="20" fill="${lg('#f4f0e6','#cfc8b8',90)}" stroke="#8a8478" stroke-width="1.3"/><ellipse cx="640" cy="180" rx="52" ry="13" fill="${lg('#f0a870','#d67a48',90)}"/>`;
      for(let i=0;i<9;i++) g+=`<rect x="${R(606+rnd()*66)}" y="${R(174+rnd()*10)}" width="3" height="2.4" fill="#5e7a2e"/>`;
      g+=T(330,256,'Burger Buns mit Sesam')+T(640,256,'Burgersoße',undefined,10,600);
      return {vb:'0 0 760 270', breit:true, leg:[], svg:g}; },
    burgerbuns_leiste(){ return Z.rezept_leiste([['topf','1 · Milch und Butter lauwarm',{t:'lauwarm'}],['schuessel','2 · Hefe und Zucker lösen, mit Mehl kneten',{f:'#f2e6c8',t:'2 Min.'}],['kneten','3 · Ei und Salz, glatter Teig',{t:'2 Min.'}],['warm','4 · 30 Min. gehen lassen',{f:'#e8d4a8'}],['teilen','5 · 8 Kugeln, flach drücken, 30 Min.',{n:8,f:'#e8d4a8'}],['ofen','6 · Milch, Sesam; 180 °C Umluft, ca. 25 Min.',{t:'180 °C'}],['gitter','7 · Auskühlen lassen',{f:'#c8823a'}]]); },
    burgersosse_leiste(){ return Z.rezept_leiste([['schuessel','1 · Mayonnaise, Ketchup, Senf',{f:'#f0b080'}],['schuessel','2 · Gurken, Essig, Gewürze dazu',{f:'#e8a070',zutaten:['#5e7a2e','#b8203a']}],['kalt','3 · Abgedeckt ziehen lassen',{ruhe:true,f:'#e8a070'}]]); },
