"""Rezept-Bildleiste (Z.rezept_leiste) um Symbole für Plätzchen erweitern. Wiederholbar: bricht ab, wenn schon eingebaut.
Neu: waffeleisen, wolf (Fleischwolf), blech (form: 'spritz' | 'kipferl'), waelzen, dose, rost; ofen mit inhalt:'blech';
kalt mit ruhe:true (Teig ruht, geht nicht auf) und f (Teigfarbe); teilen und kneten mit f (Teigfarbe).
Aufruf aus dem Repo-Hauptordner: python3 werkzeug/gen/rezepte/leiste_plaetzchen.py"""
import os, sys
Q = os.environ.get('QW_Q', 'quelle/gruenwissen.html')
h = open(Q).read()
if 'waffeleisen:p=>' in h: sys.exit('schon eingebaut')

def tausch(alt, neu):
    global h
    assert h.count(alt) == 1, (h.count(alt), alt[:70])
    h = h.replace(alt, neu)

# vorhandene Symbole: Teigfarbe und ruhender Teig
tausch("+txt(75,58,'❄ 4–7 °C',12,'#5a7a9a')+auf(teig(75,150,30,14),75,162),",
       "+txt(75,58,'❄ 4–7 °C',12,'#5a7a9a')+(p&&p.ruhe?teig(75,150,30,14,p.f):auf(teig(75,150,30,14),75,162)),")
tausch("teig(30+(k%3)*45,104+Math.floor(k/3)*44,18,13)).join('')",
       "teig(30+(k%3)*45,104+Math.floor(k/3)*44,18,13,p&&p.f||undefined)).join('')")
tausch("kneten:p=>teig(75,120,40,18)+schuessel", "kneten:p=>teig(75,120,40,18,p&&p.f||undefined)+schuessel")
# Ofen mit Blech voller Plätzchen
tausch(":p&&p.inhalt==='kasten'?kasten(75,118,'#c8904a')",
       r""":p&&p.inhalt==='blech'?`<rect x="30" y="124" width="90" height="5" rx="2" fill="#22262a"/>`+[38,56,74,92,110].map(x=>`<ellipse cx="${x}" cy="119" rx="8" ry="4.5" fill="${p.f||'#e8c070'}" stroke="#9a6a2a" stroke-width=".8"/>`).join(''):p&&p.inhalt==='kasten'?kasten(75,118,'#c8904a')""")

NEU = r"""        waffeleisen:p=>{ const f=p&&p.f||'#7a4a26';
          return `<path d="M24,94 L126,94 L136,50 L14,50 Z" fill="${lg('#6a7078','#3a3e44',90)}" stroke="#22262a" stroke-width="1.3"/>`
            +['M32,88 L26,56 L52,56 L56,88 Z','M62,88 L60,56 L90,56 L88,88 Z','M94,88 L98,56 L124,56 L118,88 Z'].map(d=>`<path d="${d}" fill="#2a2e34" stroke="#15181c" stroke-width=".8"/>`).join('')
            +`<rect x="14" y="98" width="122" height="78" rx="8" fill="${lg('#6a7078','#3a3e44',90)}" stroke="#22262a" stroke-width="1.3"/>`
            +[0,1,2].map(c=>[0,1].map(r=>`<rect x="${22+c*36}" y="${106+r*33}" width="32" height="29" rx="3" fill="#2a2e34" stroke="#15181c" stroke-width=".8"/>`+teig(38+c*36,121+r*33,9,8,f)).join('')).join('')
            +`<rect x="60" y="176" width="30" height="9" rx="4" fill="#1e2226"/>`+(p&&p.t?txt(75,38,p.t,12):''); },
        wolf:p=>`<path d="M60,54 h40 l-7,30 h-26 z" fill="${lg('#d8dce0','#9aa0a8',0)}" stroke="#5a6068" stroke-width="1.3"/>`
          +`<rect x="50" y="84" width="60" height="36" rx="7" fill="${lg('#c8ccd2','#8a9098',90)}" stroke="#5a6068" stroke-width="1.3"/>`
          +`<rect x="73" y="120" width="14" height="44" fill="${lg('#b0b4ba','#7a8088',0)}" stroke="#5a6068" stroke-width="1"/><rect x="52" y="164" width="56" height="9" rx="3" fill="#5a6068"/>`
          +`<g><path d="M110,102 h16 v-24" stroke="#4a4f56" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="126" cy="76" r="6" fill="#8a5a34" stroke="#4a2a14" stroke-width="1"/><animateTransform attributeName="transform" type="rotate" values="0 110 102;360 110 102" dur="3s" repeatCount="indefinite"/></g>`
          +`<path d="M50,102 H12" stroke="#b8862e" stroke-width="12" stroke-linecap="round"/><path d="M50,102 H12" stroke="#ecc878" stroke-width="9" stroke-linecap="round"/><path d="M48,99 H12 M48,102 H12 M48,105 H12" stroke="#b8862e" stroke-width=".9"/>`
          +(p&&p.t?txt(75,40,p.t,12):''),
        blech:p=>{ const k=(x,y,a)=>`<path d="M${x-15},${y+7} Q${x},${y-17} ${x+15},${y+7} Q${x},${y-3} ${x-15},${y+7} Z" fill="${lg('#f2e2b8','#d8bc80',90)}" stroke="#a8844a" stroke-width="1" transform="rotate(${a} ${x} ${y})"/>`;
          const s=d=>`<path d="${d}" stroke="#b8862e" stroke-width="9" fill="none" stroke-linecap="round"/><path d="${d}" stroke="#ecc878" stroke-width="6" fill="none" stroke-linecap="round"/><path d="${d}" stroke="#b8862e" stroke-width=".9" fill="none" stroke-linecap="round"/>`;
          return `<rect x="12" y="62" width="126" height="118" rx="8" fill="${lg('#c8ccd2','#8a9098',90)}" stroke="#5a6068" stroke-width="1.3"/><rect x="19" y="69" width="112" height="104" rx="3" fill="#f6f1e4" stroke="#d8ceb4" stroke-width=".8"/>`
            +(p&&p.form==='kipferl'?[[46,94,-12],[102,98,14],[44,138,10],[100,144,-8],[74,118,0]].map(([x,y,a])=>k(x,y,a)).join('')
              :s('M30,90 q10,-12 20,0 q10,12 20,0')+s('M86,90 h34')+s('M32,136 a14,14 0 1,0 28,0 a14,14 0 1,0 -28,0')+s('M82,126 q10,-12 20,0 q10,12 20,0')+s('M86,156 h34'))
            +(p&&p.t?txt(75,48,p.t,12):''); },
        waelzen:p=>{ const k=(x,y,a,f)=>`<path d="M${x-15},${y+7} Q${x},${y-17} ${x+15},${y+7} Q${x},${y-3} ${x-15},${y+7} Z" fill="${f}" stroke="#b8a070" stroke-width="1" transform="rotate(${a} ${x} ${y})"/>`;
          return schuessel(75,126,108,54)+`<ellipse cx="75" cy="126" rx="48" ry="12" fill="#fbfaf6" stroke="#d8d4c8" stroke-width=".8"/>`+k(58,117,-14,'#ead9ae')+k(94,119,12,'#f0e2bc')
            +[...Array(16)].map(()=>`<circle cx="${R(40+rnd()*70)}" cy="${R(62+rnd()*42)}" r="${R(.9+rnd()*1.2)}" fill="#ffffff" stroke="#c8c4b8" stroke-width=".4"><animate attributeName="opacity" values="0;1;0" dur="${R(1.6+rnd()*1.4)}s" repeatCount="indefinite"/></circle>`).join('')
            +(p&&p.t?txt(75,44,p.t,12):''); },
        dose:p=>`<rect x="26" y="104" width="98" height="70" rx="8" fill="${lg('#b8443a','#7a2420',90)}" stroke="#4a1410" stroke-width="1.3"/><path d="M27,120 H123 M27,158 H123" stroke="#e8c860" stroke-width="2"/>`
          +`<path d="M75,127 l3.5,7.5 8,1 -6,5.5 1.6,8 -7.1,-4 -7.1,4 1.6,-8 -6,-5.5 8,-1 z" fill="#e8c860" stroke="#a8842e" stroke-width=".8"/>`
          +`<path d="M20,98 Q75,70 130,98 L126,106 Q75,84 24,106 Z" fill="${lg('#c8544a','#8a2c26',90)}" stroke="#4a1410" stroke-width="1.3" transform="rotate(-8 75 100)"/>`
          +(p&&p.t?txt(75,52,p.t,12):''),
        rost:p=>{ const f=p&&p.f||'#e8c070';
          return `<path d="M16,150 H134 M16,150 v12 M134,150 v12" stroke="#5a6068" stroke-width="3"/>${[30,50,70,90,110].map(x=>`<path d="M${x},150 v6" stroke="#5a6068" stroke-width="2"/>`).join('')}`
            +[[34,143],[62,143],[90,143],[118,143],[48,133],[76,133],[104,133]].map(([x,y])=>`<ellipse cx="${x}" cy="${y}" rx="12" ry="5" fill="${lg(shade(f,0.1),shade(f,-0.25),90)}" stroke="${shade(f,-0.5)}" stroke-width=".9"/>`).join('')
            +dampf(54,114)+(p&&p.t?txt(75,44,p.t,12):''); },
"""
anker = "        gitter:p=>"
assert h.count(anker) == 1, h.count(anker)
h = h.replace(anker, NEU + anker)
open(Q, 'w').write(h); print('Bildleiste erweitert: waffeleisen, wolf, blech, waelzen, dose, rost; ofen/kalt/teilen/kneten ergänzt')
