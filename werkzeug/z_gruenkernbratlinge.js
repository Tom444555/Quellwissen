    gruenkernbratlinge_bild(){ seed=2601; let g='';
      const T=(x,y,t,c='var(--muted)',s=11,w=700,a='middle')=>`<text x="${x}" y="${y}" style="fill:${c};font:${w} ${s}px var(--label);text-anchor:${a};paint-order:stroke;stroke:var(--surface);stroke-width:3">${t}</text>`;
      // Pfanne von schräg oben
      g+=`<path d="M560,150 L742,112" stroke="#2a2a2e" stroke-width="16" stroke-linecap="round"/><path d="M566,149 L736,114" stroke="#4a4a50" stroke-width="5" stroke-linecap="round"/>`;
      g+=`<ellipse cx="330" cy="158" rx="250" ry="96" fill="${lg('#3a3a3e','#16161a',90)}" stroke="#0e0e10" stroke-width="2"/><ellipse cx="330" cy="152" rx="226" ry="82" fill="${lg('#2c2c30','#1c1c20',90)}"/>`;
      g+=`<ellipse cx="330" cy="152" rx="210" ry="72" fill="#c9a640" opacity=".18"/>`;
      const b=(x,y,s)=>{ let o=`<ellipse cx="${x+3}" cy="${y+8}" rx="${56*s}" ry="${24*s}" fill="#000" opacity=".35"/>`
        +`<ellipse cx="${x}" cy="${y+4}" rx="${56*s}" ry="${24*s}" fill="#6a4a1e"/><ellipse cx="${x}" cy="${y}" rx="${54*s}" ry="${22*s}" fill="${lg('#c89a4a','#8a5e26',90)}" stroke="#5a3a14" stroke-width="1.2"/>`;
        for(let i=0;i<26;i++){ const a=rnd()*6.28, r=rnd(); o+=`<circle cx="${R(x+Math.cos(a)*r*46*s)}" cy="${R(y+Math.sin(a)*r*17*s)}" r="${R(1+rnd()*1.6)}" fill="${rnd()<.5?'#6e8a3a':'#5a3a14'}" opacity=".7"/>`; }
        return o; };
      g+=b(220,128,1)+b(352,118,.95)+b(450,160,1)+b(300,184,1);
      for(let i=0;i<3;i++) g+=`<path d="M${300+i*60},92 q-10,-16 0,-32 q10,-16 0,-32" stroke="#bfb8a8" stroke-width="2.2" fill="none" opacity=".55" stroke-linecap="round"><animate attributeName="opacity" values=".1;.6;.1" dur="${2.4+i*.6}s" repeatCount="indefinite"/></path>`;
      // Schälchen Quark-Dip und Petersilie
      g+=`<ellipse cx="660" cy="214" rx="64" ry="26" fill="${lg('#f4f0e6','#cfc8b8',90)}" stroke="#8a8478" stroke-width="1.3"/><ellipse cx="660" cy="208" rx="54" ry="18" fill="#fbfaf4"/>`;
      for(let i=0;i<8;i++) g+=`<circle cx="${R(624+rnd()*72)}" cy="${R(200+rnd()*14)}" r="2" fill="#4e7a2e"/>`;
      g+=T(330,268,'Grünkernbratlinge, in der Pfanne goldbraun gebraten')+T(660,258,'Quark-Dip [Ergänzung]',undefined,10,600);
      return {vb:'0 0 760 280', breit:true, leg:[], svg:g}; },
    gruenkernbratlinge_leiste(){ return Z.rezept_leiste([['topf','1 · 300 ml Brühe aufkochen',{t:'300 ml'}],['topf','2 · 200 g Schrot einrühren, quellen lassen',{t:'10–15 Min.'}],['kalt','3 · Ganz abkühlen lassen',{ruhe:true,f:'#9a8a4e'}],['kneten','4 · Ei, Quark, Zwiebel, Gewürze',{f:'#9a8a4e'}],['teilen','5 · 8 Bratlinge formen',{n:6,f:'#9a8a4e'}],['rost','6 · Je Seite 3–4 Min. braten',{f:'#b8863a'}]]); },
