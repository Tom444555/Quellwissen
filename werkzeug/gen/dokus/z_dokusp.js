    dokusp_aufbau(){ seed=8162; let g='';
      const T=(x,y,t,c='var(--ink)',s=10,w=700,a='middle')=>`<text x="${x}" y="${y}" style="fill:${c};font:${w} ${s}px var(--label);text-anchor:${a};paint-order:stroke;stroke:var(--surface);stroke-width:3px">${t}</text>`;
      const W=(x,y,t,s=12)=>`<text x="${x}" y="${y}" style="fill:#fff;font:800 ${s}px var(--label);text-anchor:middle">${t}</text>`;
      const an=d=>`<animate attributeName="opacity" from="0" to="1" dur=".45s" begin="${d}s" fill="freeze"/>`;
      g+=T(210,22,'So wird ein Dokumentarfilm ausgewertet',undefined,13.5,800);
      g+=T(210,38,'vier Reiter je Film (schematisch)','var(--muted)',10,600);
      const S=[['Überblick','Worum es geht, Zahlen','#8a6d1a'],['Interviews','Szene für Szene','#a0522d'],['Zeitachse','Ereignisse, Personen','#6b4f7a'],['Abgleich','Daten und Gegenseite','#3f6e8c']];
      S.forEach((s,i)=>{ const x=30+(i%2)*184, y=52+Math.floor(i/2)*68; g+=`<g opacity="0"><rect x="${x}" y="${y}" width="176" height="58" rx="10" fill="${lg(shade(s[2],0.82),shade(s[2],0.62),90)}" stroke="${s[2]}" stroke-width="1.3"/><circle cx="${x+22}" cy="${y+22}" r="12" fill="${s[2]}"/>`+W(x+22,y+26.5,i+1)+T(x+100,y+26,s[0],shade(s[2],-0.45),12.5,800)+T(x+88,y+45,s[1],'var(--ink)',10,600)+an(0.2+i*0.3)+`</g>`; });
      g+=T(210,208,'Im Abgleich steht nebeneinander:',undefined,11,800);
      g+=`<g opacity="0"><rect x="30" y="218" width="360" height="42" rx="10" fill="${lg('#efe6d6','#e0d3bb',90)}" stroke="#a0522d" stroke-width="1.2"/>`+T(210,236,'Was im Film gesagt wird','#5c2f18',11.5,800)+T(210,252,'in eigenen Worten, mit Zeitmarke','var(--ink)',9.5,600)+an(1.5)+`</g>`;
      g+=`<path d="M200,264 v8 M196,268 l4,-5 l4,5 M220,264 v8 M216,268 l4,5 l4,-5" stroke="#7a6a58" stroke-width="1.6" fill="none"/>`;
      g+=`<g opacity="0"><rect x="30" y="276" width="360" height="42" rx="10" fill="${lg('#dfe8ee','#c9d8e2',90)}" stroke="#3f6e8c" stroke-width="1.2"/>`+T(210,294,'Was Daten und die andere Seite sagen','#23475c',11.5,800)+T(210,310,'mit Quelle und Stand','var(--ink)',9.5,600)+an(1.8)+`</g>`;
      const C=[['deckt sich','#376393'],['teils','#a07a1c'],['Unterschied','#794e7f'],['offen ❓','#6f6f6f']];
      C.forEach((c,i)=>{ const x=29+i*92; g+=`<g opacity="0"><rect x="${x}" y="334" width="86" height="24" rx="12" fill="${shade(c[1],0.8)}" stroke="${c[1]}" stroke-width="1.2"/>`+T(x+43,350,c[0],shade(c[1],-0.3),10.5,800)+an(2.1+i*0.2)+`</g>`; });
      g+=T(210,378,'Stand je Punkt – ohne Urteil, wer Recht hat','var(--muted)',10,600);
      return {vb:'0 0 420 390', breit:true, leg:[], svg:g}; },
    dokusp_fragen(){ seed=8163; let g='';
      const T=(x,y,t,c='var(--ink)',s=10,w=700,a='middle')=>`<text x="${x}" y="${y}" style="fill:${c};font:${w} ${s}px var(--label);text-anchor:${a};paint-order:stroke;stroke:var(--surface);stroke-width:3px">${t}</text>`;
      const W=(x,y,t,c='#fff',s=12)=>`<text x="${x}" y="${y}" style="fill:${c};font:800 ${s}px var(--label);text-anchor:middle">${t}</text>`;
      const an=d=>`<animate attributeName="opacity" from="0" to="1" dur=".45s" begin="${d}s" fill="freeze"/>`;
      g+=T(210,22,'Fünf Fragen an jeden Dokumentarfilm',undefined,13.5,800);
      g+=T(210,38,'Lesehilfe (schematisch) – gilt für jeden Film','var(--muted)',10,600);
      g+=`<path d="M210,116 V136" stroke="#7a6a58" stroke-width="1.5" stroke-dasharray="4 4"/>`;
      g+=`<rect x="146" y="50" width="128" height="66" rx="8" fill="${lg('#4a4540','#2f2b27',90)}" stroke="#2b2622" stroke-width="1.4"/><rect x="160" y="61" width="100" height="44" rx="4" fill="${lg('#f1eadc','#dccfb6',90)}"/>`;
      for(let i=0;i<5;i++) g+=`<rect x="${153+i*24}" y="53" width="10" height="5" rx="1" fill="#f1eadc"/><rect x="${153+i*24}" y="108" width="10" height="5" rx="1" fill="#f1eadc"/>`;
      g+=W(210,88,'Film','#3a332c',14);
      const Q=[['Wer spricht – und wer nicht?','#a0522d'],['Was ist zu sehen, was wird nur erzählt?','#8a6d1a'],['Woher kommen die Zahlen?','#3f6e8c'],['Kommt die Gegenseite zu Wort?','#6b4f7a'],['Wer hat gedreht und bezahlt?','#5a7a4a']];
      Q.forEach((q,i)=>{ const y=136+i*54; g+=`<g opacity="0"><rect x="30" y="${y}" width="360" height="44" rx="10" fill="${lg(shade(q[1],0.84),shade(q[1],0.64),90)}" stroke="${q[1]}" stroke-width="1.3"/><circle cx="56" cy="${y+22}" r="13" fill="${q[1]}"/>`+W(56,y+26.5,i+1)+T(80,y+27,q[0],shade(q[1],-0.45),11.5,800,'start')+an(0.3+i*0.3)+`</g>`; });
      return {vb:'0 0 420 408', breit:true, leg:[], svg:g}; },
