    rotkohlnudeln_bild(){ seed=2301; let g='';
      const T=(x,y,t,c='var(--muted)',s=11,w=700,a='middle')=>`<text x="${x}" y="${y}" style="fill:${c};font:${w} ${s}px var(--label);text-anchor:${a};paint-order:stroke;stroke:var(--surface);stroke-width:3">${t}</text>`;
      // Tischbrett
      g+=`<rect x="20" y="226" width="720" height="26" rx="6" fill="${lg('#c89a64','#9a6a3a',90)}" stroke="#6a4420" stroke-width="1"/>`;
      // Auflaufform im Schnitt
      const fx=50, fy=96, fw=350, fh=126;
      g+=`<ellipse cx="${fx+fw/2}" cy="${fy+fh+8}" rx="${fw/2+20}" ry="9" fill="#000" opacity=".15"/>`;
      g+=`<path d="M${fx-14},${fy} L${fx+10},${fy+fh} H${fx+fw-10} L${fx+fw+14},${fy} Z" fill="${lg('#f4efe6','#cfc6b6',90)}" stroke="#7a7062" stroke-width="1.5"/>`;
      // Rotkohl-Schicht
      g+=`<path d="M${fx+4},${fy+70} L${fx+13},${fy+fh-6} H${fx+fw-13} L${fx+fw-4},${fy+70} Z" fill="${lg('#7a2a5e','#4e1840',90)}"/>`;
      for(let i=0;i<70;i++){ const x=R(fx+20+rnd()*(fw-40)), y=R(fy+76+rnd()*(fh-88)), l=R(10+rnd()*14); g+=`<path d="M${x},${y} q${R(l/2)},${R(rnd()*8-4)} ${l},0" stroke="${rnd()<.5?'#a84a82':'#c06a9a'}" stroke-width="${R(1.6+rnd()*1.4)}" fill="none" stroke-linecap="round" opacity=".85"/>`; }
      for(let i=0;i<14;i++){ const x=R(fx+24+rnd()*(fw-52)), y=R(fy+78+rnd()*(fh-94)); g+=`<rect x="${x}" y="${y}" width="7" height="6" rx="1.5" fill="#e2b8a8" stroke="#8a4a62" stroke-width=".5" transform="rotate(${R(rnd()*50-25)} ${x} ${y})"/>`; }
      // Nudel-Schicht
      g+=`<path d="M${fx-4},${fy+26} L${fx+4},${fy+70} H${fx+fw-4} L${fx+fw+4},${fy+26} Z" fill="${lg('#f3e2a8','#e2c878',90)}"/>`;
      for(let i=0;i<26;i++){ const x=R(fx+6+rnd()*(fw-70)), y=R(fy+32+rnd()*32), l=R(40+rnd()*50); g+=`<path d="M${x},${y} q${R(l/3)},${R(rnd()*14-7)} ${R(l/1.6)},${R(rnd()*6-3)} t${R(l/3)},${R(rnd()*8-4)}" stroke="#c9a858" stroke-width="5.5" fill="none" stroke-linecap="round"/><path d="M${x},${y-1} q${R(l/3)},${R(rnd()*14-7)} ${R(l/1.6)},${R(rnd()*6-3)}" stroke="#fbf0c8" stroke-width="1.6" fill="none" stroke-linecap="round" opacity=".7"/>`; }
      // Käse obenauf
      g+=`<path d="M${fx-8},${fy+28} Q${fx+60},${fy+2} ${fx+130},${fy+14} T${fx+270},${fy+10} T${fx+fw+8},${fy+28} Q${fx+fw-60},${fy+38} ${fx+fw/2},${fy+34} T${fx-8},${fy+28} Z" fill="${lg('#f6d878','#e0a83c',90)}" stroke="#b07a20" stroke-width="1"/>`;
      for(let i=0;i<16;i++) g+=`<ellipse cx="${R(fx+20+rnd()*(fw-40))}" cy="${R(fy+14+rnd()*16)}" rx="${R(4+rnd()*7)}" ry="${R(2+rnd()*2.5)}" fill="#c98428" opacity=".55"/>`;
      // Dampf
      for(let i=0;i<3;i++){ const x=fx+90+i*85; g+=`<path d="M${x},${fy-8} q10,-14 0,-28 q-10,-14 0,-28" stroke="var(--muted)" stroke-width="2" fill="none" stroke-linecap="round" opacity=".45"><animate attributeName="opacity" values=".1;.55;.1" dur="${3+i}s" repeatCount="indefinite"/></path>`; }
      // Rand der Form
      g+=`<path d="M${fx-22},${fy} H${fx+4}" stroke="#7a7062" stroke-width="5" stroke-linecap="round"/><path d="M${fx+fw-4},${fy} H${fx+fw+22}" stroke="#7a7062" stroke-width="5" stroke-linecap="round"/>`;
      // Beschriftung der Schichten
      const lab=(y,t)=>`<path d="M${fx+fw+10},${y} H${fx+fw+44}" stroke="var(--muted)" stroke-width="1"/>`+T(fx+fw+50,y+4,t,'var(--ink)',11.5,800,'start');
      g+=lab(fy+20,'Käse, 50 g')+lab(fy+50,'Bandnudeln in Frischkäse-Soße')+lab(fy+98,'Apfel-Rotkohl, geschmort');
      // halber Rotkohl
      const kx=694, ky=186;
      g+=`<path d="M${kx-44},${ky+36} A44,44 0 0 1 ${kx+44},${ky+36} Z" fill="${lg('#8a3068','#52183e',90)}" stroke="#3e1030" stroke-width="1.3"/>`;
      for(let r=38;r>6;r-=6) g+=`<path d="M${kx-r},${ky+36} A${r},${r} 0 0 1 ${kx+r},${ky+36}" stroke="#f0d8e8" stroke-width="1.6" fill="none"/>`;
      g+=`<path d="M${kx-5},${ky+36} V${ky+12} h10 V${ky+36} Z" fill="#f4e6ee"/>`;
      g+=T(kx,ky+62,'Rotkohl','var(--muted)',10.5,700);
      return {vb:'0 0 760 280',breit:true,leg:[],svg:g}; },
    rotkohlnudeln_leiste(){ return Z.rezept_leiste([['schuessel','1–3 · Apfel würfeln, Kohl hobeln, Zwiebel würfeln',{zutaten:['#7a2a5e','#9a3a72','#e2b8a8','#f2ead8']}],['topf','4 · Zwiebel in Öl anschwitzen',{t:'glasig'}],['topf','5 · Kohl, Apfel, Wein, Essig: schmoren',{t:'45–50 Min.'}],['topf','6 · Nudeln kochen, 4 Kellen Wasser aufheben',{t:'Salzwasser'}],['schuessel','7 · Frischkäse-Soße, Nudeln dazu, ruhen',{f:'#f4ecd0',t:'5–10 Min.'}],['ofen','8 · Schichten, Käse drauf, überbacken',{t:'220 °C'}]]); },
