    jost_verwicklung(){ seed=7600; let g='';
      const T=(x,y,t,c='var(--ink)',s=10,w=700,a='middle')=>`<text x="${x}" y="${y}" style="fill:${c};font:${w} ${s}px var(--label);text-anchor:${a};paint-order:stroke;stroke:var(--surface);stroke-width:3px">${t}</text>`;
      const an=d=>`<animate attributeName="opacity" from="0" to="1" dur=".45s" begin="${d}s" fill="freeze"/>`;
      const pf=(x1,y1,x2,y2,c)=>{ const w=Math.atan2(y2-y1,x2-x1), ax=x2-9*Math.cos(w), ay=y2-9*Math.sin(w); return `<path d="M${x1},${y1} L${R(ax)},${R(ay)}" stroke="${c}" stroke-width="2.2" fill="none"/><path d="M${x2},${y2} L${R(ax-4.5*Math.sin(w))},${R(ay+4.5*Math.cos(w))} L${R(ax+4.5*Math.sin(w))},${R(ay-4.5*Math.cos(w))} z" fill="${c}"/>`; };
      g+=T(380,20,'Verwickeln – entwickeln – entfalten',undefined,12.5,800);
      g+=T(380,36,'(Darstellung laut Hüther, schematisch)','var(--muted)',9.5,600);
      const S=[
        {x:95,  f:'#4a7aa8', t:'Kind', u:['verbunden und','frei zugleich']},
        {x:257, f:'#b9862b', t:'Zum Objekt', u:['gemacht: bewertet,','belehrt, benutzt']},
        {x:419, f:'#8a4f3a', t:'Verwickelt', u:['Notlösung wird','im Gehirn gebahnt']},
        {x:581, f:'#6b8f47', t:'Auswickeln', u:['berührt werden,','Würde, Anliegen']},
        {x:705, f:'#605791', t:'Entfalten', u:['in Gemeinschaft','mit Anliegen']}];
      S.forEach((s,i)=>{
        const y=62, w=i==4?100:128, h=74, j=R((rnd()-.5)*2);
        g+=`<g opacity="0"><rect x="${R(s.x-w/2+j)}" y="${y}" width="${w}" height="${h}" rx="14" fill="${lg(shade(s.f,0.78),shade(s.f,0.5),90)}" stroke="${s.f}" stroke-width="1.6"/>`;
        g+=T(s.x,y+22,s.t,shade(s.f,-0.45),11.5,800)+T(s.x,y+41,s.u[0],'var(--ink)',9,650)+T(s.x,y+55,s.u[1],'var(--ink)',9,650);
        if(i<S.length-1){ const w2=(i+1)==4?100:128; g+=pf(s.x+w/2+3,y+h/2,S[i+1].x-w2/2-4,y+h/2,'var(--muted)'); }
        g+=an(0.15+i*0.35)+`</g>`; });
      // zwei Notlösungen unter „Verwickelt“
      g+=`<g opacity="0">`+pf(419,140,300,176,'#8a4f3a')+pf(419,140,538,176,'#8a4f3a');
      g+=`<rect x="200" y="178" width="200" height="44" rx="10" fill="${shade('#8a4f3a',0.85)}" stroke="#8a4f3a" stroke-width="1.2" stroke-dasharray="4 3"/>`;
      g+=T(300,196,'andere zum Objekt machen','#8a4f3a',10,750)+T(300,212,'(Kommandeur)','var(--muted)',9,600);
      g+=`<rect x="438" y="178" width="200" height="44" rx="10" fill="${shade('#8a4f3a',0.85)}" stroke="#8a4f3a" stroke-width="1.2" stroke-dasharray="4 3"/>`;
      g+=T(538,196,'sich selbst zum Objekt machen','#8a4f3a',10,750)+T(538,212,'(„ich kann das nicht“)','var(--muted)',9,600)+an(2.0)+`</g>`;
      // Raupe – Puppe – Schmetterling
      const bx=[150,380,610];
      g+=`<g opacity="0">`;
      for(let k=0;k<5;k++) g+=`<circle cx="${bx[0]-24+k*12}" cy="${252+R(Math.sin(k)*3)}" r="7" fill="#9bb36a" stroke="#5e7a35" stroke-width="1"/>`;
      g+=`<ellipse cx="${bx[1]}" cy="252" rx="12" ry="22" fill="#c9a46a" stroke="#8a6a3a" stroke-width="1.2"/>`;
      for(let k=0;k<4;k++) g+=`<path d="M${bx[1]-12},${240+k*7} q12,4 24,0" stroke="#8a6a3a" stroke-width="0.8" fill="none"/>`;
      g+=`<path d="M${bx[2]},252 c-30,-30 -40,10 -4,6 c-36,4 -22,34 4,0 c26,34 40,4 4,0 c36,4 26,-36 -4,-6 z" fill="#b07ab8" stroke="#6e4a76" stroke-width="1"/>`;
      g+=pf(bx[0]+40,252,bx[1]-20,252,'var(--muted)')+pf(bx[1]+20,252,bx[2]-42,252,'var(--muted)');
      g+=T(bx[0],285,'Raupe','var(--muted)',9,700)+T(bx[1],285,'Puppe: verwickelt','var(--muted)',9,700)+T(bx[2],285,'Schmetterling: entfaltet','var(--muted)',9,700)+an(2.6)+`</g>`;
      return {vb:'0 0 760 300', breit:true, leg:[], svg:g}; },
    jost_pflanzen(){ seed=7601; let g='';
      const T=(x,y,t,c='var(--ink)',s=10,w=700,a='middle')=>`<text x="${x}" y="${y}" style="fill:${c};font:${w} ${s}px var(--label);text-anchor:${a};paint-order:stroke;stroke:var(--surface);stroke-width:3px">${t}</text>`;
      const an=d=>`<animate attributeName="opacity" from="0" to="1" dur=".45s" begin="${d}s" fill="freeze"/>`;
      g+=T(380,20,'Beschädigte Pflanze – unbeschädigte Nachbarn',undefined,12.5,800);
      g+=T(380,36,'Versuch von Baldwin und Schultz 1983 (Pappel und Ahorn in geschlossenen Kammern)','var(--muted)',9.5,600);
      g+=`<rect x="40" y="50" width="680" height="190" rx="18" fill="none" stroke="var(--line)" stroke-width="1.4" stroke-dasharray="6 4"/>`;
      g+=T(60,68,'gemeinsame Kammer','var(--muted)',9,700,'start');
      const baum=(x,f,beschaedigt)=>{ let s=`<path d="M${x},228 L${x},150" stroke="#7a5a3a" stroke-width="5" stroke-linecap="round"/>`;
        for(let k=0;k<9;k++){ const a=k/9*Math.PI*2, rx=x+R(Math.cos(a)*32+(rnd()-.5)*6), ry=118+R(Math.sin(a)*26+(rnd()-.5)*6);
          s+=`<ellipse cx="${rx}" cy="${ry}" rx="15" ry="10" transform="rotate(${R(a*57)} ${rx} ${ry})" fill="${f}" stroke="${shade(f,-0.35)}" stroke-width="1"/>`;
          if(beschaedigt && k%3==0) s+=`<path d="M${rx-6},${ry-6} l5,5 l-4,3 l6,5" stroke="#8a4f3a" stroke-width="1.6" fill="none"/>`; }
        return s; };
      g+=`<g opacity="0">`+baum(150,'#7f9f4f',true)+T(150,256,'Blätter zu 7 % eingerissen','#8a4f3a',10,750)+an(0.2)+`</g>`;
      g+=`<g opacity="0">`;
      for(let k=0;k<7;k++){ const x=210+k*42, y=104+R(Math.sin(k*1.3)*14); g+=`<circle cx="${x}" cy="${y}" r="${R(4+rnd()*3)}" fill="#b9862b" opacity=".55"/>`; }
      g+=T(355,90,'Signal über die Luft? (vermutet)','#b9862b',10,750)+an(0.9)+`</g>`;
      g+=`<g opacity="0">`+baum(560,'#6b8f47',false)+T(560,256,'unbeschädigter Nachbar','#4a6a2a',10,750)+an(1.5)+`</g>`;
      g+=`<g opacity="0">`;
      const B=[{t:'Phenole',w:46},{t:'Gerbstoffe',w:46}];
      B.forEach((b,i)=>{ const x=632+i*34; g+=`<rect x="${x}" y="${200-b.w}" width="22" height="${b.w}" rx="3" fill="${lg('#c9a46a','#8a6a3a',90)}" stroke="#6e4f2a" stroke-width="1"/><path d="M${x+11},${196-b.w} l0,-14 m-5,6 l5,-6 l5,6" stroke="#6e4f2a" stroke-width="1.6" fill="none"/>`; });
      g+=T(666,214,'mehr Phenole','#6e4f2a',9,700)+T(666,226,'und Gerbstoffe','#6e4f2a',9,700)+an(2.1)+`</g>`;
      g+=`<g opacity="0">`+T(380,276,'Ahorn-Nachbarn: höhere Werte binnen 36 Stunden, Pappeln binnen 52 Stunden.','var(--ink)',10,700);
      g+=T(380,292,'Ob die Nachbarn dadurch weniger gefressen wurden, maß der Versuch nicht. Balken schematisch.','var(--muted)',9,600)+an(2.6)+`</g>`;
      return {vb:'0 0 760 300', breit:true, leg:[], svg:g}; },
