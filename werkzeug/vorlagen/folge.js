/* Quellwissen · Folgen-Modul: Kopfkarte, Gesprächsverlauf, aufklappbare Abschnitte, Zeitachse, Balken, Zahlenvergleich, Sprungmarken ins Video; seit 03.12.2026 Überblick neu: Themenfelder, Skala, Größenordnungen, Abgleich-Bilanz */
window.QWFolge=(function(){
  const esc=s=>String(s==null?'':s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const F=['#436d39','#376393','#865324','#794e7f','#8d4a43','#6e6016','#006f79','#5a6826','#605791','#8b4e32'];
  const api={inline:esc};
  const inl=t=>api.inline(t);
  const sek=t=>{ const m=/^(\d+):(\d\d)$/.exec(String(t||'').trim()); return m?(+m[1])*3600+(+m[2])*60:0; };
  const zahl=(v,dez)=>v==null||isNaN(v)?'–':Number(v).toLocaleString('de-DE',{minimumFractionDigits:dez||0,maximumFractionDigits:dez==null?(Math.abs(v)<10&&v%1?1:(v%1?1:0)):dez});
  let S={urls:{},th:null,eintrag:null,pre:''};
  const LM={'💬':'zitat','📌':'merk','🔗':'link','📚':'buch','❓':'frage'};
  const li=x=>{ const m=/^(💬|📌|🔗|📚|❓)\s*/u.exec(x); return m?`<li class="li-m li-${LM[m[1]]}"><span class="li-i">${m[1]}</span><span>${inl(x.slice(m[0].length))}</span></li>`:`<li>${inl(x)}</li>`; };

  /* ---- Seitenstart: Video-Adressen je Reiter merken ---- */
  api.start=function(p,pre){ S={urls:{},th:null,eintrag:p,pre:pre||''};
    (p.reiter||[]).forEach(r=>(r.bloecke||[]).forEach(b=>{ if(b.typ==='folge'&&b.url){ wege(b).forEach(w=>S.urls[w[0]]=b.url); S.urls[r.id]=b.url; } })); };
  api.reiter=function(){ S.th=null; };
  function wege(b){ const k=b.k||''; return b.wege||[[k+'ab','📖','Gespräch im Detail','Abschnitt für Abschnitt, mit Zitaten'],[k+'zeit','📅','Zeitachse & Verzeichnisse','Ereignisse, Personen, Orte, Begriffe'],[k+'abgleich','⚖️','Abgleich & Daten','Aussagen neben Daten, Diagramme, Quellen']]; }

  /* ---- Kopfkarte einer Folge ---- */
  api.folge=function(b,pid){
    const W=wege(b).map(w=>`<a class="fo-weg" href="#${esc(pid)}-${esc(w[0])}"><span class="fo-wi">${w[1]}</span><span class="fo-wt"><strong>${esc(w[2])}</strong><small>${esc(w[3]||'')}</small></span><span class="fo-wp" aria-hidden="true">›</span></a>`).join('');
    const WG=wege(b), ziel=l=>/Abschn/.test(l)?WG[0][0]:/Zeit/.test(l)?WG[1][0]:/Abgleich|Diagramm|Verl|Quelle/.test(l)?WG[2][0]:'';
    const K=(b.kacheln||[]).map(k=>{ const z=ziel(k[1]); if(!z&&b.kompakt) return `<div class="fo-ka"><strong>${esc(k[0])}</strong><span>${esc(k[1])}</span></div>`; return z?`<a class="fo-ka fo-weg0" href="#${esc(pid)}-${esc(z)}"><strong>${esc(k[0])}</strong><span>${esc(k[1])} ›</span></a>`:`<button type="button" class="fo-ka" data-kern="1"><strong>${esc(k[0])}</strong><span>${esc(k[1])} ↓</span></button>`; }).join('');
    return `<section class="fo-kopf${b.kompakt?' fo-kompakt':''}">
      <div class="fo-auge">${esc(b.art||'Podcast-Folge')}${b.kanal?' · '+esc(b.kanal):''}</div>
      <h3 class="fo-titel">${esc(b.titel)}</h3>
      <div class="fo-gast"><strong>${esc(b.gast||'')}</strong>${b.rolle?' · '+esc(b.rolle):''}</div>
      ${b.thema?`<p class="fo-thema">${inl(b.thema)}</p>`:''}
      <div class="fo-zeile">${b.datum?`<span class="fo-chip">📅 ${esc(b.datum)}</span>`:''}${b.dauer?`<span class="fo-chip">⏱ ${esc(b.dauer)}</span>`:''}${b.url?`<a class="fo-play" href="${esc(b.url)}" target="_blank" rel="noopener"><span aria-hidden="true">▶</span> Video ansehen</a>`:''}</div>
      ${K?`<div class="fo-kacheln">${K}</div>`:''}
      ${b.kompakt?'':`<nav class="fo-wege" aria-label="Bereiche dieser Folge">${W}</nav>`}
    </section>`; };

  /* ---- Übersicht aller Folgen als Karten ---- */
  api.folgenkarten=function(b,pid){ const p=S.eintrag; if(!p) return '';
    const L=[]; p.reiter.forEach(r=>r.bloecke.forEach(x=>{ if(x.typ==='folge') L.push([r,x]); }));
    return `<div class="fo-liste">${L.map(([r,x])=>`<a class="fo-karte" href="#${esc(pid)}-${esc(r.id)}"><div class="fo-kg">${esc(x.karte||x.gast||'')}</div><div class="fo-kt">${esc(x.titel)}</div>${x.thema?`<p>${inl(x.thema)}</p>`:''}<div class="fo-km">${x.datum?`<span>📅 ${esc(x.datum)}</span>`:''}${x.dauer?`<span>⏱ ${esc(x.dauer)}</span>`:''}<span class="fo-auf">Auswertung öffnen ›</span></div></a>`).join('')}</div>`; };

  /* ---- Gesprächsverlauf (Band + Themenanteile) ---- */
  api.gespraech=function(b){
    const T=b.teile||[], TH=b.themen||[]; if(!T.length) return '';
    const farbe={}, name={}; TH.forEach((t,i)=>{ farbe[t.k]=t.farbe||F[i%F.length]; name[t.k]=t.n; }); S.th={farbe,name};
    const ende=Math.max(sek(b.dauer),...T.map(t=>sek(t.bis))), ges=ende||1, min={};
    const seg=T.map((t,i)=>{ const d=Math.max(sek(t.bis)-sek(t.von),60); if(t.th) min[t.th]=(min[t.th]||0)+d/60;
      const c=t.th&&farbe[t.th]?farbe[t.th]:(i%2?'var(--muted)':'var(--ink-3,var(--muted))');
      return `<button type="button" class="gv-seg" data-von="${esc(t.von)}" data-th="${esc(t.th||'')}" style="flex:${d} 1 0;background:${c}" title="${esc(t.von+'–'+t.bis+' · '+t.t)}" aria-label="${esc(t.von+' bis '+t.bis+': '+t.t)}"></button>`; }).join('');
    const h=Math.floor(ges/3600), marken=[]; for(let i=0;i<=h;i++) marken.push(`<span style="left:${(i*3600/ges*100).toFixed(2)}%">${i}:00</span>`);
    const sum=Object.values(min).reduce((a,x)=>a+x,0)||1, mx=Math.max(1,...Object.values(min));
    const anteile=TH.filter(t=>min[t.k]).sort((a,c)=>min[c.k]-min[a.k]).map(t=>`<button type="button" class="gv-th" data-th="${esc(t.k)}" aria-pressed="false"><span class="gv-pk" style="background:${farbe[t.k]}"></span><span class="gv-tn">${esc(t.n)}</span><span class="gv-bal"><i style="width:${(min[t.k]/mx*100).toFixed(1)}%;background:${farbe[t.k]}"></i></span><span class="gv-tw">${Math.round(min[t.k])} Min. · ${Math.round(min[t.k]/sum*100)} %</span></button>`).join('');
    return `<figure class="gv" data-gv>
      ${b.titel?`<figcaption class="pd-titel">${esc(b.titel)}</figcaption>`:''}
      <div class="gv-band" role="group" aria-label="Abschnitte entlang der Gesprächszeit">${seg}</div>
      <div class="gv-achse" aria-hidden="true">${marken.join('')}</div>
      <p class="gv-info" aria-live="polite">Band antippen: springt zum Abschnitt. ${T.length} Abschnitte in ${esc(b.dauer||'')} Std.</p>
      ${anteile?`<div class="gv-kopf">Themenanteile <small>antippen filtert die Abschnitte</small></div><div class="gv-themen">${anteile}</div>`:''}
    </figure>`; };

  /* ---- Aufklappbarer Abschnitt (Titel endet mit [h:mm–h:mm]) ---- */
  api.istAbschnitt=b=>!!(b.liste&&/\[\d{1,2}:\d\d(?:\s*[–-]\s*\d{1,2}:\d\d)?\]\s*$/.test(b.titel||''));
  api.abschnitt=function(b,pid,rid){
    const m=/\s*\[(\d{1,2}:\d\d)(?:\s*[–-]\s*(\d{1,2}:\d\d))?\]\s*$/.exec(b.titel), t=b.titel.slice(0,m.index);
    const th=b.th&&S.th?S.th:null, c=th&&th.farbe[b.th]?th.farbe[b.th]:'var(--tc,var(--accent))';
    const L=b.liste.slice(), kopf=L.length&&!/^(💬|📌|🔗|📚|❓)/u.test(L[0])?L.shift():'';
    return `<details class="ab-akk" data-von="${m[1]}" data-th="${esc(b.th||'')}" style="--thc:${c}">
      <summary><span class="ab-zeit">${m[1]}${m[2]?'–'+m[2]:''}</span><span class="ab-t">${esc(t)}</span>${th&&th.name[b.th]?`<span class="ab-th">${esc(th.name[b.th])}</span>`:''}<span class="ab-pf" aria-hidden="true"></span></summary>
      <div class="ab-k">${kopf?`<p class="ab-lead">${inl(kopf)} <span class="ab-sprung">[${m[1]}]</span></p>`:''}${L.length?`<ul>${L.map(li).join('')}</ul>`:''}${b.dazu&&api.block?`<div class="ab-dazu">${spaet(b.dazu.map(x=>api.block(x,pid,rid)).join(''))}</div>`:''}</div>
    </details>`; };

  /* ---- Zeitachse ---- */
  const EPO=[[-1e9,'Vorgeschichte und Antike'],[500,'Mittelalter'],[1500,'Frühe Neuzeit'],[1800,'19. Jahrhundert'],[1914,'1914–1945'],[1945,'1945–1989'],[1990,'1990–2019'],[2020,'Seit 2020']];
  function jahr(z){ const s=String(z||''); let m;
    if((m=/vor\s+(?:ca\.|etwa|rund)?\s*([\d.]+)\s*(Mio\.|Millionen|Mrd\.)?\s*Jahren/i.exec(s))){ const n=+m[1].replace(/\./g,'')*(m[2]?(/Mrd/.test(m[2])?1e9:1e6):1); return 2026-n; }
    if((m=/(\d{1,5})\s*v\.\s*Chr/.exec(s))) return -(+m[1]);
    if((m=/(\d{1,2})\.\s*(?:Jh|Jahrhundert)/.exec(s))) return (+m[1]-1)*100+1;
    if((m=/(?:^|[^\d.])(\d{4})(?!\d)/.exec(' '+s))) return +m[1];
    if((m=/(?:^|\D)(\d{3})(?!\d)\s*(?:n\.\s*Chr)?/.exec(' '+s))&&/n\.\s*Chr|^\D*\d{3}\D*$/.test(s)) return +m[1];
    if(/Steinzeit|Eiszeit|Urzeit/i.test(s)) return -10000; if(/Antike|Altertum|Römer|römisch/i.test(s)) return -100; if(/Mittelalter/i.test(s)) return 1000;
    if(/DDR/i.test(s)) return 1970; if(/Nachkrieg/i.test(s)) return 1950; if(/heute|aktuell|derzeit/i.test(s)) return 2026;
    return null; }
  const epoche=j=>{ let e=EPO[0][1]; for(const [ab,n] of EPO) if(j>=ab) e=n; return e; };
  api.zeitachse=function(b){
    let E;
    if(b.eintraege) E=b.eintraege.map(x=>({z:x.z,t:x.t,j:x.j,e:!!x.e,x:[x.f?['Fundstelle',x.f]:null,x.o?['Ort',x.o]:null].filter(Boolean)}));
    else E=b.zeilen.map(r=>{ let z=String(r[0]||''), t=String(r[1]||''), e=false; if(/^📚\s*/u.test(z)){ e=true; z=z.replace(/^📚\s*/u,''); } if(/^📚\s*/u.test(t)){ e=true; t=t.replace(/^📚\s*/u,''); }
      return {z,t,e,x:r.slice(2).map((v,i)=>v?[String(b.kopf[i+2]||'').replace(/^\P{L}+/u,''),v]:null).filter(Boolean)}; });
    let vor=null; E.forEach(x=>{ const j=x.j!=null?x.j:jahr(x.z); x.j=j; x.ep=j!=null?epoche(j):vor; if(x.ep) vor=x.ep; });
    const erste=E.find(x=>x.ep); E.forEach(x=>{ if(!x.ep) x.ep=erste?erste.ep:''; });
    const gr=[]; E.forEach(x=>{ if(!gr.length||gr[gr.length-1].n!==x.ep) gr.push({n:x.ep,L:[]}); gr[gr.length-1].L.push(x); });
    const mitEp=gr.length>1&&gr.every(g=>g.n), hatErg=E.some(x=>x.e)&&E.some(x=>!x.e), id='za'+Math.random().toString(36).slice(2,8);
    const eintrag=x=>`<li class="za-e${x.e?' za-erg':''}"><div class="za-z">${inl(x.z)}</div><div class="za-p" aria-hidden="true"></div><div class="za-k"><div class="za-t">${inl(x.t)}</div>${x.x.filter(a=>a[1].length>44).map(([k,v])=>`<div class="za-n">${k?`<small>${esc(k)}</small> `:''}${inl(v)}</div>`).join('')}${x.e||x.x.some(a=>a[1].length<=44)?`<div class="za-x">${x.e?'<span class="za-b">📚 ergänzt</span>':''}${x.x.filter(a=>a[1].length<=44).map(([k,v])=>`<span class="za-m">${/Fundstelle|Quelle/.test(k)?'':`<small>${esc(k)}</small> `}${inl(v)}</span>`).join('')}</div>`:''}</div></li>`;
    const titel=b.titel||(b.kopf?String(b.kopf[0]).replace(/^📅\s*/u,'')+' und '+b.kopf[1]:'');
    return `<figure class="za" data-za>
      ${b.titel?`<figcaption class="pd-titel">${esc(b.titel)}</figcaption>`:''}
      <div class="za-leiste">${hatErg?`<div class="za-filter" role="group" aria-label="Einträge filtern"><button type="button" data-zf="alle" aria-pressed="true">Alle <small>${E.length}</small></button><button type="button" data-zf="orig" aria-pressed="false">Im Text genannt <small>${E.filter(x=>!x.e).length}</small></button><button type="button" data-zf="erg" aria-pressed="false">📚 Ergänzt <small>${E.filter(x=>x.e).length}</small></button></div>`:`<span class="za-anz">${E.length} Einträge${titel&&!b.titel?' · '+esc(titel):''}</span>`}
      ${mitEp?`<div class="za-spr" role="group" aria-label="Zu einem Zeitabschnitt springen">${gr.map((g,i)=>`<button type="button" data-zs="${id}-${i}">${esc(g.n)} <small>${g.L.length}</small></button>`).join('')}</div>`:''}</div>
      ${gr.map((g,i)=>`<section class="za-g" id="${id}-${i}">${mitEp?`<h4 class="za-ep"><span>${esc(g.n)}</span></h4>`:''}<ol class="za-l">${g.L.map(eintrag).join('')}</ol></section>`).join('')}
    </figure>`; };

  /* ---- Balken (Kategorienvergleich) ---- */
  api.balken=function(b){ const Z=b.zeilen||[], mx=Math.max(...Z.map(z=>Math.abs(z[1])),1e-9), eh=b.einheit?' '+b.einheit:'';
    return `<figure class="ku-fig fb">${b.titel?`<figcaption class="pd-titel">${esc(b.titel)}</figcaption>`:''}
      <div class="fb-l">${Z.map((z,i)=>`<div class="fb-z"><span class="fb-n">${inl(z[0])}</span><span class="fb-b"><i style="width:${(Math.abs(z[1])/mx*100).toFixed(1)}%;animation-delay:${i*40}ms${z[2]?';background:'+esc(z[2]):''}"></i></span><span class="fb-w">${zahl(z[1],b.dez)}${esc(eh)}</span></div>`).join('')}</div>
      ${b.quelle?`<p class="fb-q">Quelle: ${inl(b.quelle)}</p>`:''}${b.hinweis?`<p class="fb-q">${inl(b.hinweis)}</p>`:''}</figure>`; };

  /* ---- Zahlenvergleich: im Gespräch genannt / Daten laut Quelle ---- */
  api.vergleich=function(b){ const la=b.la||'Im Gespräch genannt', lb=b.lb||'Daten laut Quelle';
    return `<figure class="ku-fig fv">${b.titel?`<figcaption class="pd-titel">${esc(b.titel)}</figcaption>`:''}
      <div class="fv-leg"><span><i class="fv-a"></i>${esc(la)}</span><span><i class="fv-b"></i>${esc(lb)}</span></div>
      ${(b.zeilen||[]).map(z=>{ const mx=Math.max(Math.abs(z.a||0),Math.abs(z.b||0),1e-9), eh=z.einheit?' '+z.einheit:(b.einheit?' '+b.einheit:'');
        const bal=(v,k,t)=>`<div class="fv-r"><span class="fv-b0"><i class="${k}" style="width:${(Math.abs(v||0)/mx*100).toFixed(1)}%"></i></span><span class="fv-w">${t?inl(t):zahl(v,z.dez)+esc(eh)}</span></div>`;
        return `<div class="fv-z"><div class="fv-n">${inl(z.n)}${z.f?` <span class="fv-f">${inl(z.f)}</span>`:''}</div>${bal(z.a,'fv-a',z.at)}${bal(z.b,'fv-b',z.bt)}${z.q?`<div class="fv-q">Quelle: ${inl(z.q)}</div>`:''}</div>`; }).join('')}
      ${b.hinweis?`<p class="fb-q">${inl(b.hinweis)}</p>`:''}</figure>`; };

  /* ---- Reiter fertigstellen: Werkzeugleiste + Sprungmarken ins Video ---- */
  /* ---- Überblick neu (seit 03.12.2026): Themenfelder, Skala, Größenordnungen, Abgleich-Bilanz ---- */
  const ST={g:['deckt sich','Gesagtes und Daten stimmen überein'],t:['teils','stimmt in Teilen überein'],u:['Unterschied','Gespräch und Fachstellen sagen Verschiedenes – ohne Urteil, wer Recht hat'],o:['offen','nicht belegt oder noch nicht geprüft']};
  const stChip=(k,n)=>ST[k]?`<span class="ue-st ue-${k}" title="${esc(ST[k][1])}">${n!=null?`<b>${n}</b> `:''}${ST[k][0]}${k==='o'?' ❓':''}</span>`:'';
  const leg2=(la,lb)=>`<div class="fv-leg"><span><i class="fv-a"></i>${esc(la||'Im Gespräch genannt')}</span><span><i class="fv-b"></i>${esc(lb||'Fachstellen und Studien')}</span></div>`;
  const pz=(v,a,b)=>Math.max(0,Math.min(100,(v-a)/(b-a)*100));
  const fuss=b=>`${b.quelle?`<p class="fb-q">Quelle: ${inl(b.quelle)}</p>`:''}${b.hinweis?`<p class="fb-q">${inl(b.hinweis)}</p>`:''}`;

  /* Themenfelder: Anteile an der Gesprächszeit + eine aufklappbare Karte je Thema */
  api.themenfelder=function(b,pid){ const L=b.felder||[], k=b.k||''; if(!L.length) return '';
    const mins=L.map(f=>f.min!=null?f.min:Math.max(1,Math.round((sek(f.bis)-sek(f.von))/60))), ges=mins.reduce((a,x)=>a+x,0)||1;
    const col=(f,i)=>f.farbe||F[i%F.length], zid=f=>`ue-${esc(k)}-${esc(f.k)}`;
    const band=L.map((f,i)=>`<button type="button" class="ue-seg" data-ue-ziel="${zid(f)}" style="flex:${mins[i]} 1 0;background:${col(f,i)}" title="${esc(f.n+' · '+mins[i]+' Min.')}" aria-label="${esc(f.n+', '+mins[i]+' Minuten')}">${mins[i]>=ges*0.12?mins[i]+'′':''}</button>`).join('');
    const karten=L.map((f,i)=>{ const st=f.st||null, chips=st?['g','t','u','o'].filter(x=>st[x]).map(x=>stChip(x,st[x])).join(''):'';
      return `<details class="ue-feld" id="${zid(f)}" style="--thc:${col(f,i)}"${b.offen?' open':''}>
        <summary><span class="ue-fi" aria-hidden="true">${esc(f.i||'•')}</span><span class="ue-ft"><b>${esc(f.n)}</b><span class="ue-fz">${mins[i]} Min. · ${Math.round(mins[i]/ges*100)} % · ab ${esc(f.von)}</span></span><i class="ue-pf" aria-hidden="true"></i>
          ${f.satz?`<span class="ue-fs">${inl(f.satz)}</span>`:''}
          ${chips||f.folgt?`<span class="ue-chips">${chips}${f.folgt?`<span class="ue-cl">${esc(f.folgt)}</span>`:''}</span>`:''}</summary>
        <div class="ue-fk">${f.kt||b.kerntitel?`<p class="ue-kh">${esc(f.kt||b.kerntitel)}</p>`:''}<ul class="ue-kern">${(f.kern||[]).map(x=>`<li>${inl(x)}</li>`).join('')}</ul>
          <div class="ue-links"><span class="ue-zeit">${(f.zeiten||[[f.von,f.bis]]).slice(0,5).map(z=>`[${esc(z[0])}–${esc(z[1])}]`).join(' ')}</span><a class="fo-weg0 ue-l" href="#${esc(pid)}-${esc(k)}ab">Gespräch ›</a><a class="fo-weg0 ue-l" href="#${esc(pid)}-${esc(k)}abgleich">Abgleich ›</a></div></div>
      </details>`; }).join('');
    return `<section class="ue-themen">${b.titel?`<h3 class="ue-h">${esc(b.titel)}</h3>`:''}${b.text?`<p class="ue-bt">${inl(b.text)}</p>`:''}
      <div class="ue-band">${band}</div>
      <div class="ue-felder">${karten}</div></section>`; };

  /* Skala: Zonen (Einteilung einer Fachstelle) + nummerierte Marken (a = im Gespräch, b = Daten) */
  api.skala=function(b){ const a=b.min||0, e=b.max||100, Z=b.zonen||[];
    const M=(b.marken||[]).map((m,i)=>Object.assign({nr:i+1,x:pz(m.w!=null?m.w:(m.von+m.bis)/2,a,e)},m));
    let von=a; const zonen=Z.map(z=>{ const bis=z.bis==null?e:z.bis, h=`<i class="ue-zo" style="left:${pz(von,a,e).toFixed(2)}%;width:${(pz(bis,a,e)-pz(von,a,e)).toFixed(2)}%;--zc:${z.f||'var(--muted)'}"></i>`; von=bis; return h; }).join('');
    const ticks=Z.filter(z=>z.bis!=null).map(z=>`<span style="left:${pz(z.bis,a,e).toFixed(2)}%">${zahl(z.bis)}</span>`).join('');
    const bahn=[]; const pins=M.slice().sort((p,q)=>p.x-q.x).map(m=>{ let l=bahn.findIndex(x=>m.x-x>=9); if(l<0) l=bahn.length<3?bahn.length:bahn.indexOf(Math.min(...bahn)); bahn[l]=m.x;
      const ber=m.von!=null?`<i class="ue-ber ue-${m.art||'b'}" style="left:${pz(m.von,a,e).toFixed(2)}%;width:${(pz(m.bis,a,e)-pz(m.von,a,e)).toFixed(2)}%;bottom:${l*24+13}px"></i>`:'';
      return `${ber}<span class="ue-pin ue-${m.art||'b'}" style="left:${m.x.toFixed(2)}%;--l:${l}">${m.nr}</span>`; }).join('');
    const liste=M.map(m=>`<li><span class="ue-nr ue-${m.art||'b'}">${m.nr}</span><span><strong>${m.wt?esc(m.wt):(m.von!=null?zahl(m.von)+'–'+zahl(m.bis):zahl(m.w))+(b.einheit?' '+esc(b.einheit):'')}</strong> – ${inl(m.t)}${m.q?` <small>${inl(m.q)}</small>`:''}</span></li>`).join('');
    const zl=Z.map(z=>`<span><i style="background:color-mix(in srgb,${z.f||'var(--muted)'} 50%,var(--surface))"></i>${esc(z.t)}</span>`).join('');
    return `<figure class="ku-fig ue-sk">${b.titel?`<figcaption class="pd-titel">${esc(b.titel)}</figcaption>`:''}${leg2(b.la,b.lb)}
      <div class="ue-sk-f" style="--bahnen:${Math.max(1,bahn.length)}"><div class="ue-sk-pins">${pins}</div><div class="ue-sk-bahn">${zonen}</div><div class="ue-sk-ticks"><span style="left:0">${zahl(a)}</span>${ticks}<span style="left:100%">${zahl(e)}${b.einheit?' '+esc(b.einheit):''}</span></div></div>
      ${zl?`<div class="ue-sk-zl">${zl}</div>`:''}<ol class="ue-sk-l">${liste}</ol>${fuss(b)}</figure>`; };

  /* Größenordnungen: Balken auf gemeinsamer Achse, wahlweise logarithmisch */
  api.groessen=function(b){ const Z=(b.zeilen||[]).filter(z=>z.w>0); if(!Z.length) return ''; const W=Z.map(z=>z.w), log=!!b.log;
    const lo=log?Math.log10(Math.min(...W))-0.45:0, hi=log?Math.log10(Math.max(...W))+0.06:Math.max(...W)*1.02, pos=w=>pz(log?Math.log10(w):w,lo,hi);
    let achse='', raster='';
    if(log){ for(let d=Math.ceil(lo);d<=Math.floor(hi);d++){ const x=pz(d,lo,hi).toFixed(2); achse+=`<span style="left:${x}%">${zahl(Math.pow(10,d),d<0?-d:0)}</span>`; raster+=`<i style="left:${x}%"></i>`; } }
    return `<figure class="ku-fig ue-gr">${b.titel?`<figcaption class="pd-titel">${esc(b.titel)}</figcaption>`:''}${leg2(b.la,b.lb)}
      <div class="ue-gr-l">${Z.map((z,i)=>`<div class="ue-gr-z"><div class="ue-gr-k"><span>${inl(z.n)}</span><b>${z.wt?esc(z.wt):zahl(z.w)+(b.einheit?' '+esc(b.einheit):'')}</b></div><div class="ue-gr-b"><i class="${z.art==='a'?'fv-a':'fv-b'}" style="width:${pos(z.w).toFixed(1)}%;animation-delay:${i*60}ms"></i>${raster?`<span class="ue-gr-r">${raster}</span>`:''}</div>${z.u?`<div class="ue-gr-u">${inl(z.u)}</div>`:''}</div>`).join('')}</div>
      ${log?`<div class="ue-gr-achse">${achse}</div><p class="fb-q">${esc(b.einheit||'')} · Achse logarithmisch: von Strich zu Strich das Zehnfache</p>`:''}${fuss(b)}</figure>`; };

  /* Abgleich-Bilanz: Zählung nach Stand + Punkte (zeige = nur die ersten n mit top, zugeklappt; filter = Schalter, aufgeklappt) */
  api.bilanz=function(b,pid){ const P=b.punkte||[], n={g:0,t:0,u:0,o:0}, k=b.k||''; P.forEach(p=>{ if(n[p.st]!=null) n[p.st]++; });
    const R=['g','t','u','o'].filter(x=>n[x]), ohne=!R.length;
    const band=R.map(x=>`<i class="ue-${x}" style="flex:${n[x]} 1 0" title="${n[x]} ${ST[x][0]}"></i>`).join('');
    const zaehl=b.filter?`<button type="button" class="ue-fb" data-ue-f="" aria-pressed="true">Alle <b>${P.length}</b></button>`+R.map(x=>`<button type="button" class="ue-fb ue-${x}" data-ue-f="${x}" aria-pressed="false">${ST[x][0]}${x==='o'?' ❓':''} <b>${n[x]}</b></button>`).join(''):R.map(x=>stChip(x,n[x])).join('');
    const Z=b.zeige?P.filter(p=>p.top).slice(0,b.zeige):P;
    const zeilen=Z.map((p,i)=>`${b.gruppen&&(i===0||Z[i-1].th!==p.th)?`<h4 class="ue-gh">${esc(p.th||'')} <small>${(n=>n===1?'1 Punkt':n+' Punkte')(Z.filter(x=>x.th===p.th).length)}</small></h4>`:''}<details class="ue-p" data-st="${esc(p.st)}"${b.zeige||b.zu?'':' open'}><summary><span class="ue-pk">${p.st?stChip(p.st):''}<span class="ue-pth">${esc(p.th||'')}</span></span><i class="ue-pf" aria-hidden="true"></i><strong>${inl(p.a)}</strong></summary>
      <div class="ue-pb"><p>${inl(p.s)}</p><small>${p.f?'['+esc(p.f)+'] ':''}${p.q?inl(p.q):''}</small></div></details>`).join('');
    return `<section class="ue-bil"${b.filter?' data-ue-bil="1"':''}>${b.titel?`<h3 class="ue-h">${esc(b.titel)}</h3>`:''}${b.text?`<p class="ue-bt">${inl(b.text)}</p>`:''}
      ${ohne?'':`<div class="ue-bband">${band}</div><div class="ue-filter">${zaehl}</div>`}
      <div class="ue-pl">${zeilen}</div>${b.mehr?`<a class="fo-weg0 ue-l ue-mehr" href="#${esc(pid)}-${esc(k)}abgleich">${esc(b.mehr)} ›</a>`:''}</section>`; };

  /* Diagramm-Reiter: mehrere Bausteine, immer einer sichtbar (tafeln[{n,b}]) – nicht für kurs-Bausteine */
  /* Kurs-Diagramme brauchen eine sichtbare Breite: in verborgenen Bereichen erst beim Öffnen zeichnen */
  const spaet=h=>h.replace(/data-kurs="/g,'data-kurs-spaeter="');
  const wecken=el=>{ el.querySelectorAll('[data-kurs-spaeter]').forEach(f=>{ if(f.closest('[hidden]')||f.closest('details:not([open])')) return; f.setAttribute('data-kurs',f.getAttribute('data-kurs-spaeter')); f.removeAttribute('data-kurs-spaeter'); }); if(window.QWKurs) QWKurs.init(el); };
  api.diagramme=function(b,pid,rid){ const T=b.tafeln||[], bl=x=>api.block?api.block(x,pid,rid):''; if(!T.length) return '';
    return `<section class="ue-dg" data-ue-dg="1">${b.titel?`<h3 class="ue-h">${esc(b.titel)}</h3>`:''}${b.text?`<p class="ue-bt">${inl(b.text)}</p>`:''}
      <div class="ue-tabs" role="tablist">${T.map((t,i)=>`<button type="button" role="tab" class="ue-tab" aria-selected="${i===0}">${esc(t.n)}</button>`).join('')}</div>
      ${T.map((t,i)=>`<div class="ue-taf" role="tabpanel"${i?' hidden':''}>${i?spaet(bl(t.b)):bl(t.b)}</div>`).join('')}</section>`; };

  /* Klapp-Gruppe: Bausteine hinter einer Zeile zum Aufklappen (titel, unter, offen, bloecke[]) */
  api.klapp=function(b,pid,rid){ const bl=x=>api.block?api.block(x,pid,rid):'';
    return `<details class="ue-klapp"${b.offen?' open':''}><summary><span class="ue-kt"><b>${esc(b.titel||'')}</b>${b.unter?`<small>${esc(b.unter)}</small>`:''}</span><i class="ue-pf" aria-hidden="true"></i></summary><div class="ue-kb">${b.liste?`<ul class="ue-kl">${b.liste.map(li).join('')}</ul>`:''}${b.offen?(b.bloecke||[]).map(bl).join(''):spaet((b.bloecke||[]).map(bl).join(''))}</div></details>`; };

  api.panel=function(r,html){
    const n=(html.match(/<details class="ab-akk"/g)||[]).length;
    if(n>=4) html=html.replace('<details class="ab-akk"',`<div class="ab-werk"><span>${n} Abschnitte</span><button type="button" data-ab-alle="1">Alle öffnen</button></div><details class="ab-akk"`);
    let url=S.urls[r.id]; if(!url) return html;
    const basis=url+(url.indexOf('?')<0?'?':'&')+'t=';
    let tief=0; const zu=/^<(a|summary|svg|button|script|figcaption)\b/i, auf=/^<\/(a|summary|svg|button|script|figcaption)>/i;
    return html.split(/(<[^>]+>)/).map(s=>{ if(s[0]==='<'){ if(zu.test(s)&&!/\/>$/.test(s)) tief++; else if(auf.test(s)) tief=Math.max(0,tief-1); return s; }
      if(tief) return s;
      return s.replace(/\[(\d{1,2}):(\d\d)((?:\s*[–-]\s*\d{1,2}:\d\d)?)\]/g,(m,h,mi,rest)=>`<a class="zs" href="${esc(basis)}${(+h)*3600+(+mi)*60}s" target="_blank" rel="noopener" title="Im Video an diese Stelle springen">▸ ${h}:${mi}${rest}</a>`); }).join(''); };

  /* ---- Bedienung nach dem Seitenaufbau ---- */
  api.init=function(main){
    main.querySelectorAll('[data-kern]').forEach(k=>k.addEventListener('click',()=>{ const P=k.closest('.panel'), z=P&&[...P.querySelectorAll('table')].find(t=>{ const th=t.querySelector('th'); return th&&th.textContent.trim()==='#'; }); if(z){ const kp=document.querySelector('.kopf'), y=z.getBoundingClientRect().top+scrollY-((kp&&kp.offsetHeight)||60)-110; scrollTo({top:y,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'}); } }));
    main.querySelectorAll('a.fo-weg,a.fo-weg0').forEach(a=>a.addEventListener('click',ev=>{ const rid=a.getAttribute('href').split('-').pop(), k=main.querySelector('.reiter button[data-r="'+rid+'"]'); if(k){ ev.preventDefault(); k.click(); const an=document.getElementById('reiteranker'); if(an) an.scrollIntoView(); } }));
    main.querySelectorAll('[data-ab-alle]').forEach(k=>k.addEventListener('click',()=>{ const P=k.closest('.panel'), D=[...P.querySelectorAll('details.ab-akk:not([hidden])')], auf=D.some(d=>!d.open); D.forEach(d=>d.open=auf); k.textContent=auf?'Alle schließen':'Alle öffnen'; }));
    main.querySelectorAll('[data-gv]').forEach(g=>{ const P=g.closest('.panel')||main, info=g.querySelector('.gv-info');
      g.querySelectorAll('.gv-seg').forEach(s=>s.addEventListener('click',()=>{ const d=P.querySelector('details.ab-akk[data-von="'+s.dataset.von+'"]'); g.querySelectorAll('.gv-seg').forEach(x=>x.classList.toggle('an',x===s)); if(info) info.textContent=s.title;
        if(d){ d.hidden=false; d.open=true; const k=document.querySelector('.kopf,header'), y=d.getBoundingClientRect().top+scrollY-((k&&k.offsetHeight)||60)-70; scrollTo({top:y,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'}); d.classList.add('ab-blink'); setTimeout(()=>d.classList.remove('ab-blink'),1600); } }));
      g.querySelectorAll('.gv-th').forEach(t=>t.addEventListener('click',()=>{ const an=t.getAttribute('aria-pressed')!=='true'; g.querySelectorAll('.gv-th').forEach(x=>x.setAttribute('aria-pressed',x===t&&an)); const th=an?t.dataset.th:'';
        g.querySelectorAll('.gv-seg').forEach(x=>x.classList.toggle('aus',!!th&&x.dataset.th!==th)); let z=0; P.querySelectorAll('details.ab-akk').forEach(d=>{ d.hidden=!!th&&d.dataset.th!==th; if(!d.hidden) z++; });
        const w=P.querySelector('.ab-werk span'); if(w) w.textContent=z+' Abschnitte'+(th?' · Thema „'+t.querySelector('.gv-tn').textContent+'“':''); })); });
    main.querySelectorAll('[data-za]').forEach(z=>{
      z.querySelectorAll('[data-zf]').forEach(k=>k.addEventListener('click',()=>{ z.querySelectorAll('[data-zf]').forEach(x=>x.setAttribute('aria-pressed',x===k)); const f=k.dataset.zf;
        z.querySelectorAll('.za-e').forEach(e=>{ const erg=e.classList.contains('za-erg'); e.hidden=f==='orig'?erg:f==='erg'?!erg:false; }); z.querySelectorAll('.za-g').forEach(g=>g.hidden=!g.querySelector('.za-e:not([hidden])')); }));
      z.querySelectorAll('[data-zs]').forEach(k=>k.addEventListener('click',()=>{ const d=document.getElementById(k.dataset.zs); if(d&&!d.hidden){ const kp=document.querySelector('.kopf,header'), y=d.getBoundingClientRect().top+scrollY-((kp&&kp.offsetHeight)||60)-64; scrollTo({top:y,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'}); } })); });
    main.querySelectorAll('[data-ue-dg]').forEach(g=>{ const T=[...g.querySelectorAll('.ue-tab')], P=[...g.querySelectorAll('.ue-taf')]; T.forEach((t,i)=>t.addEventListener('click',()=>{ T.forEach((x,j)=>x.setAttribute('aria-selected',j===i)); P.forEach((x,j)=>x.hidden=j!==i); wecken(P[i]); })); });
    main.querySelectorAll('details.ue-klapp,details.ab-akk').forEach(d=>d.addEventListener('toggle',()=>{ if(d.open) wecken(d); }));
    main.querySelectorAll('[data-ue-ziel]').forEach(k=>k.addEventListener('click',()=>{ const d=document.getElementById(k.dataset.ueZiel); if(d){ if('open' in d) d.open=true; const kp=document.querySelector('.kopf,header'), y=d.getBoundingClientRect().top+scrollY-((kp&&kp.offsetHeight)||60)-70; scrollTo({top:y,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'}); d.classList.add('ab-blink'); setTimeout(()=>d.classList.remove('ab-blink'),1600); } }));
    main.querySelectorAll('[data-ue-bil]').forEach(s=>s.querySelectorAll('.ue-fb').forEach(k=>k.addEventListener('click',()=>{ const f=k.dataset.ueF; s.querySelectorAll('.ue-fb').forEach(x=>x.setAttribute('aria-pressed',x===k)); s.querySelectorAll('.ue-p').forEach(p=>p.hidden=!!f&&p.dataset.st!==f); })));
  };
  return api;
})();
