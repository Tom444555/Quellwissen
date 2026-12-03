    machteliten_herde(){ seed=7900; let g='';
      const T=(x,y,t,c='var(--ink)',s=10,w=700,a='middle')=>`<text x="${x}" y="${y}" style="fill:${c};font:${w} ${s}px var(--label);text-anchor:${a};paint-order:stroke;stroke:var(--surface);stroke-width:3px">${t}</text>`;
      const an=d=>`<animate attributeName="opacity" from="0" to="1" dur=".45s" begin="${d}s" fill="freeze"/>`;
      const pf=(x1,y1,x2,y2,c)=>{ const w=Math.atan2(y2-y1,x2-x1), ax=x2-9*Math.cos(w), ay=y2-9*Math.sin(w); return `<path d="M${x1},${y1} L${R(ax)},${R(ay)}" stroke="${c}" stroke-width="2.2" fill="none"/><path d="M${x2},${y2} L${R(ax-4.5*Math.sin(w))},${R(ay+4.5*Math.cos(w))} L${R(ax+4.5*Math.sin(w))},${R(ay-4.5*Math.cos(w))} z" fill="${c}"/>`; };
      g+=T(380,20,'Hirten, Herde und der unsichtbare Besitzer',undefined,12.5,800);
      g+=T(380,36,'(Darstellung laut Mausfeld, schematisch)','var(--muted)',9.5,600);
      // Herdenbesitzer: dunkel, gestrichelt – „die im Dunkeln sieht man nicht“
      g+=`<g opacity="0"><rect x="270" y="48" width="220" height="50" rx="10" fill="${lg(shade('#4a4458',0.78),shade('#4a4458',0.62),90)}" stroke="#4a4458" stroke-width="1.6" stroke-dasharray="5 4"/>`;
      g+=T(380,69,'Herdenbesitzer','#2e2938',11.5,800)+T(380,86,'Konzerne, Besitzende – unsichtbar','#2e2938',9,650)+an(0.2)+`</g>`;
      // Hirten
      const H=[{x:250,c:'#b9862b'},{x:380,c:'#6b8f47'},{x:510,c:'#4a7aa8'}];
      g+=`<g opacity="0">`;
      H.forEach(h=>{ const j=R((rnd()-.5)*3); g+=`<circle cx="${h.x+j}" cy="140" r="17" fill="${lg(shade(h.c,0.75),shade(h.c,0.45),90)}" stroke="${h.c}" stroke-width="1.6"/>`; g+=pf(h.x,99,h.x,121,'var(--line)'); });
      g+=T(380,175,'Hirten: gewähltes Personal (Regierung, Parteien)','var(--ink)',9.5,700)+an(0.6)+`</g>`;
      // Herde
      g+=`<g opacity="0">`;
      for(let i=0;i<14;i++){ const x=R(250+i*20+(rnd()-.5)*8), y=R(222+(i%2)*14+(rnd()-.5)*6);
        g+=`<ellipse cx="${x}" cy="${y}" rx="11" ry="7.5" fill="${shade('#e9dfc8',(rnd()-.5)*0.1)}" stroke="#8a7a5c" stroke-width="1.1"/><circle cx="${x+10}" cy="${y-3}" r="3.6" fill="#5b5248"/>`; }
      g+=T(380,270,'Herde: das Volk, als unmündig dargestellt','var(--ink)',9.5,700)+an(1.0)+`</g>`;
      // Wahl: nur andere Hirten
      g+=`<g opacity="0"><path d="M560,232 C640,232 650,150 545,140" stroke="#8a4f3a" stroke-width="1.8" fill="none" stroke-dasharray="4 3"/>`;
      g+=T(650,196,'Wahl:','#8a4f3a',9,800,'start')+T(650,209,'andere Hirten,','#8a4f3a',9,650,'start')+T(650,222,'gleicher Besitzer','#8a4f3a',9,650,'start')+an(1.4)+`</g>`;
      // harte und weiche Macht
      g+=`<g opacity="0">`+T(92,130,'harte Macht','#7a5a2a',10,800)+T(92,144,'Gewalt, Druck','var(--muted)',8.8,650)+T(92,158,'teuer, weckt Widerstand','var(--muted)',8.8,650);
      g+=pf(150,170,225,215,'#7a5a2a')+an(1.8)+`</g>`;
      g+=`<g opacity="0">`+T(110,52,'weiche Macht','#605791',10,800)+T(110,66,'Medien, Schulen,','var(--muted)',8.8,650)+T(110,79,'Thinktanks, Stiftungen','var(--muted)',8.8,650)+T(110,92,'billiger, unauffällig','var(--muted)',8.8,650);
      g+=`<path d="M140,100 C180,180 200,200 232,212" stroke="#605791" stroke-width="2" fill="none"/>`+an(2.1)+`</g>`;
      return {vb:'0 0 760 290', breit:true, leg:[], svg:g}; },
    machteliten_ruestung(){ seed=7901; let g='';
      const T=(x,y,t,c='var(--ink)',s=10,w=700,a='middle')=>`<text x="${x}" y="${y}" style="fill:${c};font:${w} ${s}px var(--label);text-anchor:${a};paint-order:stroke;stroke:var(--surface);stroke-width:3px">${t}</text>`;
      const an=d=>`<animate attributeName="opacity" from="0" to="1" dur=".45s" begin="${d}s" fill="freeze"/>`;
      g+=T(380,22,'Wer trägt die weltweiten Militärausgaben? (2024)',undefined,12.5,800);
      g+=T(380,38,'Anteile an 2.718 Mrd. US-Dollar – Daten: SIPRI, April 2025','var(--muted)',9.5,600);
      const D=[{n:'USA',w:37,c:'#4a7aa8'},{n:'China',w:12,c:'#b9862b'},{n:'Russland',w:5.5,c:'#8a4f3a'},{n:'Deutschland',w:3.3,c:'#6b8f47'},{n:'Indien',w:3.2,c:'#605791'},{n:'alle übrigen Staaten',w:39,c:'#a89f8f'}];
      const x0=40, W=680, y=90, h=46; let x=x0;
      D.forEach((d,i)=>{ const w=W*d.w/100, j=R((rnd()-.5)*1.5);
        g+=`<g opacity="0"><rect x="${R(x)}" y="${y+j}" width="${R(w)}" height="${h}" rx="3" fill="${lg(shade(d.c,0.6),shade(d.c,0.3),90)}" stroke="${d.c}" stroke-width="1.4"/>`;
        const cx=R(x+w/2);
        if(w>70){ g+=T(cx,y+20,d.n,shade(d.c,-0.5),10,800)+T(cx,y+35,String(d.w).replace('.',',')+' %','var(--ink)',10,700); }
        else { const ly=y+h+22+(i-2)*18; g+=`<path d="M${cx},${y+h} L${cx},${ly-10}" stroke="var(--line)" stroke-width="1"/>`+T(cx,ly,d.n+' '+String(d.w).replace('.',',')+' %','var(--ink)',9,700); }
        g+=an(0.2+i*0.3)+`</g>`; x+=w; });
      // Klammer: übrige Welt ohne USA
      const xu=x0+W*0.37;
      g+=`<g opacity="0"><path d="M${R(xu)},${y-10} L${R(xu)},${y-16} L${x0+W},${y-16} L${x0+W},${y-10}" stroke="var(--muted)" stroke-width="1.2" fill="none"/>`;
      g+=T(R((xu+x0+W)/2),y-21,'alle übrigen zusammen: 63 %','var(--muted)',9,700)+an(2.2)+`</g>`;
      g+=`<g opacity="0">`+T(380,235,'Die USA geben mehr aus als jedes andere Land,','var(--ink)',10,700)+T(380,250,'aber weniger als alle übrigen Staaten zusammen.','var(--ink)',10,700);
      g+=T(380,272,'Im Vortrag [1:10]: „übertreffen praktisch die gesamte Welt“','var(--muted)',9,600)+an(2.6)+`</g>`;
      return {vb:'0 0 760 290', breit:true, leg:[], svg:g}; },
