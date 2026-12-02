    dinkelkaltofen_bild(){ seed=2402; let g='';
      const T=(x,y,t,c='var(--muted)',s=11,w=700,a='middle')=>`<text x="${x}" y="${y}" style="fill:${c};font:${w} ${s}px var(--label);text-anchor:${a};paint-order:stroke;stroke:var(--surface);stroke-width:3">${t}</text>`;
      g+=`<rect x="20" y="226" width="720" height="26" rx="6" fill="${lg('#c89a64','#9a6a3a',90)}" stroke="#6a4420" stroke-width="1"/>`;
      // Brotlaib (Kastenform-Brot von der Seite)
      const bx=60, by=110, bw=380, bh=116;
      g+=`<ellipse cx="${bx+bw/2}" cy="${by+bh+6}" rx="${bw/2+14}" ry="8" fill="#000" opacity=".15"/>`;
      g+=`<path d="M${bx+8},${by+bh} L${bx},${by+34} Q${bx+4},${by+6} ${bx+60},${by-6} Q${bx+bw/2},${by-30} ${bx+bw-60},${by-6} Q${bx+bw-4},${by+6} ${bx+bw},${by+34} L${bx+bw-8},${by+bh} Z" fill="${lg('#b8793a','#7a4a1e',90)}" stroke="#4e2c10" stroke-width="1.6"/>`;
      // Längsschnitt (aufgerissene Mitte)
      g+=`<path d="M${bx+50},${by-2} Q${bx+bw/2},${by-24} ${bx+bw-50},${by-2} Q${bx+bw/2},${by-8} ${bx+50},${by-2} Z" fill="${lg('#ecd9ae','#cfae74',90)}" stroke="#8a5a26" stroke-width="1"/>`;
      // Kerne obenauf
      for(let i=0;i<46;i++){ const t=rnd(), x=R(bx+26+t*(bw-52)), y=R(by+8-Math.sin(t*Math.PI)*22+rnd()*26), lein=rnd()<.3; g+=`<ellipse cx="${x}" cy="${y}" rx="${lein?3.2:4.6}" ry="${lein?1.8:2.4}" fill="${lein?'#6a3c1a':'#e6dcc0'}" stroke="${lein?'#3a1e0a':'#8a7a56'}" stroke-width=".6" transform="rotate(${R(rnd()*180)} ${x} ${y})"/>`; }
      // Krustenstruktur
      for(let i=0;i<40;i++){ const x=R(bx+14+rnd()*(bw-28)), y=R(by+44+rnd()*(bh-52)); g+=`<circle cx="${x}" cy="${y}" r="${R(.8+rnd()*1.4)}" fill="#5a3414" opacity=".35"/>`; }
      // Scheibe im Anschnitt
      const sx=560, sy=118, sw=120, sh=108;
      g+=`<ellipse cx="${sx+sw/2}" cy="${sy+sh+6}" rx="${sw/2+8}" ry="6" fill="#000" opacity=".15"/>`;
      g+=`<path d="M${sx+4},${sy+sh} L${sx},${sy+30} Q${sx+6},${sy-4} ${sx+sw/2},${sy-10} Q${sx+sw-6},${sy-4} ${sx+sw},${sy+30} L${sx+sw-4},${sy+sh} Z" fill="${lg('#e6cf9c','#c9a86a',90)}" stroke="#7a4a1e" stroke-width="5" stroke-linejoin="round"/>`;
      for(let i=0;i<55;i++){ const x=R(sx+12+rnd()*(sw-24)), y=R(sy+8+rnd()*(sh-18)); g+=`<ellipse cx="${x}" cy="${y}" rx="${R(1.2+rnd()*2.6)}" ry="${R(1+rnd()*1.8)}" fill="#a8824a" opacity=".55"/>`; }
      for(let i=0;i<12;i++){ const x=R(sx+16+rnd()*(sw-32)), y=R(sy+12+rnd()*(sh-26)), lein=rnd()<.35; g+=`<ellipse cx="${x}" cy="${y}" rx="${lein?3:4.4}" ry="${lein?1.7:2.3}" fill="${lein?'#6a3c1a':'#f0e8d0'}" stroke="#7a6a46" stroke-width=".6" transform="rotate(${R(rnd()*180)} ${x} ${y})"/>`; }
      // Beschriftung
      g+=`<path d="M${bx+bw/2},${by-26} V${by-52}" stroke="var(--muted)" stroke-width="1"/>`+T(bx+bw/2,by-58,'nach 10 Min. längs eingeschnitten','var(--ink)',11.5,800);
      g+=T(bx+bw/2,270,'500 g Dinkelmehl · 150 g Kerne · 1 Std. aus dem kalten Ofen','var(--muted)',10.5,700);
      g+=T(sx+sw/2,sy-24,'Krume mit Kernen','var(--ink)',11.5,800);
      return {vb:'0 0 760 280',breit:true,leg:[],svg:g}; },
    dinkelkaltofen_leiste(){ return Z.rezept_leiste([['schuessel','1 · Hefe in lauwarmem Wasser auflösen',{f:'#e8dcc0',t:'500 ml'}],['kneten','2 · Helles Mehl, Salz, Zitrone, Kerne',{t:'mischen'}],['kneten','3 · Vollkornmehl dazu: klebriger Teig',{t:'kneten'}],['kasten','4 · In die geölte Form, Kerne obenauf',{auf:true,f:'#b89468'}],['ofen','5 · Kalter Ofen, 180 °C Umluft, 1 Std.',{t:'180 °C'}],['gitter','6 · Ganz auskühlen lassen',{f:'#a8703a'}]]); },
