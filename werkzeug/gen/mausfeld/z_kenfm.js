    mkenfm_blocker(){ seed=7800; let g='';
      const T=(x,y,t,c='var(--ink)',s=10,w=700,a='middle')=>`<text x="${x}" y="${y}" style="fill:${c};font:${w} ${s}px var(--label);text-anchor:${a};paint-order:stroke;stroke:var(--surface);stroke-width:3px">${t}</text>`;
      const F=(i,inner)=>`<g opacity="0">${inner}<animate attributeName="opacity" from="0" to="1" dur=".45s" begin="${(0.15+i*0.3).toFixed(2)}s" fill="freeze"/></g>`;
      const P=(x1,y1,x2,y2,c,d='')=>`<path d="M${x1} ${y1} Q ${(x1+x2)/2+(rnd()-.5)*6} ${(y1+y2)/2-18} ${x2} ${y2}" fill="none" stroke="${c}" stroke-width="2.4" stroke-linecap="round" ${d}/><circle cx="${x2}" cy="${y2}" r="3.6" fill="${c}"/>`;
      g+=T(380,22,'Der „Aggressionsblocker“ – Darstellung laut Mausfeld (schematisch, keine Messwerte)',undefined,12.5,800);
      // Machtpyramide hinter Nebel
      g+=F(0,`<polygon points="380,52 300,170 460,170" fill="${lg('#c9b48a','#a88d5c',90)}" stroke="${shade('#a88d5c',-0.3)}" stroke-width="1.3"/>`+T(380,118,'Zentren der Macht',shade('#5a4320',-0.2),11,800)+T(380,132,'Netzwerke, Vorstände,','var(--ink)',9,650)+T(380,144,'Denkfabriken','var(--ink)',9,650));
      let n=''; for(let i=0;i<9;i++){ n+=`<ellipse cx="${290+i*22+(rnd()-.5)*4}" cy="${(i%2?60:168)+(rnd()-.5)*6}" rx="${30+(rnd()-.5)*8}" ry="${10+(rnd()-.5)*4}" fill="#e8e2d6" opacity=".6"/>`; }
      g+=F(1,n+T(380,194,'unsichtbar gemacht – keine Adresse für Wut',shade('#6b6255',-0.2),9.5,700));
      // Bevölkerung
      let p=''; for(let i=0;i<14;i++){ const x=232+i*21, y=262+(rnd()-.5)*4; p+=`<circle cx="${x}" cy="${y-13}" r="5" fill="${shade('#8a9b78',(rnd()-.5)*0.15)}"/><rect x="${x-5}" y="${y-7}" width="10" height="15" rx="4" fill="${shade('#8a9b78',(rnd()-.5)*0.15)}"/>`; }
      g+=F(2,p+T(380,292,'Bevölkerung: Unbehagen, Wut, Wunsch nach Veränderung','var(--ink)',10,750));
      // Umgelenkte Pfeile
      g+=F(3,P(300,236,140,150,'#b5674a')+T(130,132,'Ablenkziele',shade('#8a3f28',-0.1),11,800)+T(130,146,'„die Schwächsten“','var(--ink)',9,650));
      g+=F(4,P(460,236,620,150,'#5f7fa6')+T(630,132,'Wahlurne',shade('#33507a',-0.1),11,800)+T(630,146,'„Revolutions-','var(--ink)',9,650)+T(630,158,'prophylaxe“','var(--ink)',9,650));
      g+=F(5,`<line x1="380" y1="232" x2="380" y2="200" stroke="${shade('#8a8170',-0.1)}" stroke-width="2" stroke-dasharray="4 4"/>`+T(380,222,'✕',shade('#8a3f28',-0.1),14,800));
      g+=F(6,T(380,316,'Seine These: Macht wurde abstrakt organisiert, Meinungsmanagement lenkt Energie um – Deutung, kein Befund.','var(--muted)',9,600));
      return {vb:'0 0 760 330', breit:true, leg:[], svg:g}; },
    mkenfm_militaer(){ seed=7801; let g='';
      const T=(x,y,t,c='var(--ink)',s=10,w=700,a='middle')=>`<text x="${x}" y="${y}" style="fill:${c};font:${w} ${s}px var(--label);text-anchor:${a};paint-order:stroke;stroke:var(--surface);stroke-width:3px">${t}</text>`;
      const F=(i,inner)=>`<g opacity="0">${inner}<animate attributeName="opacity" from="0" to="1" dur=".45s" begin="${(0.15+i*0.25).toFixed(2)}s" fill="freeze"/></g>`;
      g+=T(380,22,'Militärausgaben 2016 in Milliarden US-Dollar (belegte Werte)',undefined,12.5,800);
      const Z=[['NATO zusammen',911.7,'#7d8fa8','NATO 2018'],['davon USA',656.1,'#9aaac0','NATO 2018'],['davon Europa und Kanada',255.6,'#b6c2d2','NATO 2018'],['Russland',69.2,'#c49a6c','SIPRI 2017'],['im Gespräch: „NATO-Etat“',850,'#9a948a','[1:12]'],['im Gespräch: Russland',66,'#b3ada3','[1:12]']];
      const x0=230, sk=400/950;
      Z.forEach((z,i)=>{ const y=48+i*40, w=Math.max(2,z[1]*sk);
        g+=F(i,`<rect x="${x0}" y="${y}" width="${w.toFixed(1)}" height="24" rx="5" fill="${lg(z[2],shade(z[2],-0.15),0)}" stroke="${shade(z[2],-0.35)}" stroke-width="1"/>`
          +T(x0-10,y+16,z[0],'var(--ink)',10,700,'end')
          +T(x0+w+8,y+16,z[1].toLocaleString('de-DE')+' Mrd.','var(--ink)',10,800,'start')
          +T(x0+w+68,y+16,z[3],'var(--muted)',8.5,600,'start')); });
      g+=F(6,`<line x1="${x0}" y1="44" x2="${x0}" y2="292" stroke="var(--line)" stroke-width="1"/>`
        +T(380,308,'Quellen: NATO, Defence Expenditure 2010–2017 (15.03.2018); SIPRI Fact Sheet April 2017.','var(--muted)',9,600)
        +T(380,322,'NATO gesamt ist rund 13-mal so hoch wie Russland. Grau: im Gespräch genannt.','var(--muted)',9,600));
      return {vb:'0 0 760 334', breit:true, leg:[], svg:g}; },
