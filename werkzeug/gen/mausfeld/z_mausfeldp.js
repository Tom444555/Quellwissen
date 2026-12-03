    mausfeldp_hirte(){ seed=7850; let g='';
      const T=(x,y,t,c='var(--ink)',s=10,w=700,a='middle')=>`<text x="${x}" y="${y}" style="fill:${c};font:${w} ${s}px var(--label);text-anchor:${a};paint-order:stroke;stroke:var(--surface);stroke-width:3px">${t}</text>`;
      const F=(i,inner)=>`<g opacity="0">${inner}<animate attributeName="opacity" from="0" to="1" dur=".45s" begin="${(0.15+i*0.3).toFixed(2)}s" fill="freeze"/></g>`;
      const K=(x,y,b,t1,t2,c)=>`<rect x="${x-b/2}" y="${y-22}" width="${b}" height="44" rx="12" fill="${lg(c,shade(c,-0.12),90)}" stroke="${shade(c,-0.35)}" stroke-width="1.2"/>`+T(x,y-3,t1,'var(--ink)',11,800)+T(x,y+12,t2,'var(--ink)',8.5,650);
      const A=(x1,y1,x2,y2)=>`<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${shade('#8a8170',-0.1)}" stroke-width="1.8" marker-end="url(#mfp_pf)"/>`;
      g+=`<defs><marker id="mfp_pf" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#8a8170"/></marker></defs>`;
      g+=T(380,22,'Hirte, Herde – und der Besitzer: die politische Metapher (Darstellung laut Mausfeld, schematisch)',undefined,12,800);
      g+=F(0,K(380,66,190,'Besitzer','in der Metapher nicht erwähnt','#d8c49a'));
      g+=F(1,A(380,90,380,120)+K(380,144,190,'Hirte','„sorgt für das Wohl der Herde“','#c9b48a'));
      g+=F(2,A(470,150,560,190)+K(600,214,150,'Hund','hält die Herde zusammen','#b9a98f'));
      let s=''; for(let i=0;i<11;i++){ const x=225+i*28+(rnd()-.5)*5, y=246+(rnd()-.5)*14; s+=`<ellipse cx="${x}" cy="${y}" rx="13" ry="9" fill="#f1ece2" stroke="#b8ae9c" stroke-width="1"/><circle cx="${x+11}" cy="${y-4}" r="4.5" fill="#7d7468"/>`; }
      g+=F(3,A(380,168,380,222)+s+T(380,284,'Herde („Lämmer“): schweigt, wehrt sich nicht','var(--ink)',10,750));
      g+=F(4,T(150,140,'Seit der Antike Bild','var(--muted)',9,650)+T(150,153,'für Führung zum','var(--muted)',9,650)+T(150,166,'Wohl des Volkes','var(--muted)',9,650));
      g+=F(5,T(380,312,'Seine Deutung: Die Metapher verdeckt, wem die Herde gehört – kein empirischer Befund.','var(--muted)',9,600));
      return {vb:'0 0 760 326', breit:true, leg:[], svg:g}; },
    mausfeldp_stationen(){ seed=7851; let g='';
      const T=(x,y,t,c='var(--ink)',s=10,w=700,a='middle')=>`<text x="${x}" y="${y}" style="fill:${c};font:${w} ${s}px var(--label);text-anchor:${a};paint-order:stroke;stroke:var(--surface);stroke-width:3px">${t}</text>`;
      const F=(i,inner)=>`<g opacity="0">${inner}<animate attributeName="opacity" from="0" to="1" dur=".4s" begin="${(0.15+i*0.18).toFixed(2)}s" fill="freeze"/></g>`;
      g+=T(380,22,'Stationen von Rainer Mausfeld (belegte Jahre)',undefined,12.5,800);
      const x=j=>70+(j-1945)*(620/85), y0=150;
      g+=`<line x1="50" y1="${y0}" x2="710" y2="${y0}" stroke="var(--line)" stroke-width="2"/>`;
      [1950,1970,1990,2010].forEach(j=>{ g+=`<line x1="${x(j)}" y1="${y0-4}" x2="${x(j)}" y2="${y0+4}" stroke="var(--line)"/>`+T(x(j),y0+16,j,'var(--muted)',8.5,600); });
      const S=[[1949,'geboren','#c9b48a',-1,0],[1979,'Diplom Bonn','#a9c79a',1,-14],[1984,'Promotion','#a9c79a',-1,-22],[1990,'Habilitation','#a9c79a',2,-26],[1992,'Prof. Mannheim','#9fb4cc',-2,0],[1993,'Prof. Kiel','#9fb4cc',1,44],[2004,'Leopoldina','#d2b07a',-1,0],[2018,'„Lämmer“-Buch','#c79a8a',1,-44],[2019,'„Angst und Macht“','#c79a8a',-2,0],[2023,'„Hybris und Nemesis“','#c79a8a',2,36]];
      S.forEach((s,i)=>{ const xx=x(s[0]), lx=xx+s[4], ly=s[3]<0?y0-24-(Math.abs(s[3])-1)*34:y0+40+(s[3]-1)*34;
        g+=F(i,`<polyline points="${xx},${y0} ${xx},${s[3]<0?y0-12:y0+12} ${lx},${s[3]<0?ly+6:ly-14}" fill="none" stroke="${shade(s[2],-0.3)}" stroke-width="1.2"/><circle cx="${xx}" cy="${y0}" r="6" fill="${s[2]}" stroke="${shade(s[2],-0.4)}" stroke-width="1.2"/>`
          +T(lx,ly-10,s[0],'var(--ink)',10,800)+T(lx,ly+3,s[1],'var(--ink)',8.5,650)); });
      g+=T(380,262,'Quellen: Universität Kiel (Graduiertenschule), Leopoldina, Westend Verlag.','var(--muted)',9,600);
      return {vb:'0 0 760 276', breit:true, leg:[], svg:g}; },
