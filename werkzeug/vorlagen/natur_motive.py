#!/usr/bin/env python3
"""Ausgearbeitete Motive: ersetzt in einzelnen Zeichnungen schlichte Teile durch die Bausteine aus natur.js. Wiederholbar
(schon ersetzte Stellen werden übersprungen, eine unbekannte Stelle bricht ab)."""
import os,re,sys
Q=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','quelle','gruenwissen.html'); h=open(Q).read(); n=0
def funk(name):
    m=re.search(r'\n    '+name+r'\(\)\{',h)
    if not m: sys.exit('Zeichnung fehlt: '+name)
    e=re.compile(r'\n    (?:\w+\s*(?:\(\)\s*\{|:)|/\*)').search(h,m.end()); return m.start(),(e.start() if e else h.index('\n  };\n  const cache',m.end()))
def tausch(name,*paare):
    global h,n; a,b=funk(name); t=h[a:b]
    for von,bis,neu in paare:
        if neu in t: continue
        if t.count(von)!=1: sys.exit(f'{name}: Anfang nicht eindeutig ({t.count(von)}): {von[:70]}')
        i=t.index(von); j=t.find(bis,i+(0 if bis.startswith(von) else len(von)))
        if j<0: sys.exit(f'{name}: Ende fehlt: {bis[:70]}')
        t=t[:i]+neu+t[j:]; n+=1
    h=h[:a]+t+h[b:]
tausch('fliegenpilz',
 ('g+=`<path d="M136,300 C134,250','      g+=`<g transform="translate(36,270)">',"g+=pilzstiel(150,150,304,13,{ring:.18})+pilzhut(150,150,92,82,'#d42a1e',{flocken:58});\n"),
 ('g+=`<g transform="translate(36,270)">','      g+=mk(196,94,1)',"g+=`<ellipse cx=\"36\" cy=\"294\" rx=\"16\" ry=\"20\" fill=\"#f4efdf\" stroke=\"#a89c80\"/>`+pilzhut(36,287,13.5,16,'#d42a1e',{flocken:16,glanz:.2});\n"))
tausch('fliegenpilz_d',
 ("const pilz=(hut,lam,stiel_","      g+=vign(0,","const pilz=(hut,lam,stiel_,ring,knolle,flock)=>pilzstiel(75,108,184,11,{col:stiel_,ring:.14,rc:ring,knolle:knolle?0:1})+(knolle||'')+pilzhut(75,108,54,58,hut,{lam,flocken:flock?34:0});\n"),
 ("pilz('#d42a1e'",");\n      g+=vign(1","pilz('#d42a1e','#f6f2e4','#f4f1e6','#f4efdf','',true)"),
 ("pilz('#e8781e'",");\n      g+=vign(2","pilz('#e8781e','#f2d24a','#f4d860','#eccb54','<path d=\"M50,166 C46,184 52,200 75,201 C98,200 104,184 100,166 Q92,176 86,170 Q75,182 64,170 Q58,177 50,166Z\" fill=\"#fbf7ea\" stroke=\"#a89c80\"/>',false)"),
 ("pilz('#7a5a3a'",");\n      g+=vign(3","pilz('#7a5a3a','#f6f2e4','#f4f1e6','#ece5d2','',true)"))
tausch('aloe',
 ("g+=stiel('M168,250 C172,150","      // Ableger","g+=stiel('M160,250 C168,150 178,40 184,-40',3.4,'#8a9a5a');\n      for(let i=62;i>=0;i--){ const t=i/62, y=-52+Math.pow(t,1.08)*132, x=184.5-t*4.5, s=i%2?1:-1, q=hz(i,3,2), auf=t>.3, seite=Math.sin(i*2.4); g+=t<.1?`<ellipse cx=\"${R(x+seite*2.4)}\" cy=\"${R(y)}\" rx=\"1.7\" ry=\"3\" fill=\"#a8b058\"/>`:glocke(R(x+seite*2),R(y),R(7+t*11),R(2.4+t*2.3),R(90-seite*(auf?26:62)+(auf?0:-20*seite)),auf?(q<.5?'#e3a51c':'#eab62c'):'#c9b03a',{roehre:1,spitze:'#c8641a',staub:auf&&t>.55?'#f6e39a':0}); }\n"))
tausch('beinwell',
 ("for(const [cx,cy,s] of [[120,56,-1],[186,58,1]])","      g+=mk(52,262,1)","for(const [cx,cy,s] of [[120,56,-1],[186,58,1]]){ g+=stiel(`M${cx},${cy} q${s*22},-2 ${s*36},10 q${s*9},12 ${s*-1},16 q${s*-8},1 ${s*-6},-7`,1.5,'#6a8a44'); for(let k=0;k<7;k++){ const x=R(cx+s*(k*6.2-2)), y=R(cy+(k<4?0:(k-3)*3)), l=k<5?17-k*1.3:7; g+=glocke(x,y,l,k<5?8.5-k*.5:4.5,R(90+s*(k*3-8)),k%3===1?'#b58ac4':'#8a5aa0',{kelch:'#5f8040',staub:k<4?'#f4ecc8':0}); } }\n"))
tausch('holunder',
 ("g+=stiel('M40,335 C80,280","      const fieder=","g+=rinde([150,172],[135,162],[118,156],[104,151],5,C.wood)+rinde([40,335],[90,270],[165,130],[228,72],11,'#86705a',{spitz:.5,warzen:34});\n"),
 ("for(let i=0;i<11;i++){ const d=i-5","      for(let i=0;i<15;i++)","{ const B=[]; for(let i=0;i<9;i++){ const d=i-4, ex=R(106+d*9.5), ey=R(186+(16-d*d)*1.25); g+=stiel(`M106,152 Q${R(106+d*4)},168 ${ex},${ey}`,1.1,C.berryS); for(let k=0;k<9;k++){ const a=k*2.4, q=1.6+Math.sqrt(k)*4.1, bx=R(ex+Math.cos(a)*q), by=R(ey+4+Math.sin(a)*q*.85); g+=stiel(`M${ex},${ey-3} L${bx},${by}`,.5,C.berryS); B.push([bx,by,R(3.1+hz(i,k,2)*1.1)]); } } B.sort((p,q)=>p[1]-q[1]).forEach(([bx,by,r],i)=>{ g+=`<circle cx=\"${bx}\" cy=\"${by}\" r=\"${r}\" fill=\"${i%7===3?'#6a2a4a':C.berry}\" stroke=\"#17101f\" stroke-width=\".4\"/><ellipse cx=\"${R(bx-r*.32)}\" cy=\"${R(by-r*.36)}\" rx=\"${R(r*.26)}\" ry=\"${R(r*.18)}\" fill=\"#cfc4e2\" opacity=\".85\" data-s=\"1\"/>`; }); }\n"),
 ("for(let i=0;i<15;i++){ const ex=R(176","      g+=mk(230,22,1)","for(let i=0;i<5;i++){ const d=i-2, kx=R(228+d*15), ky=R(56-Math.abs(d)*-1.5); g+=stiel(`M228,74 Q${R(228+d*6)},64 ${kx},${ky}`,1.3,C.stem); for(let k=0;k<14;k++){ const a=k*2.4, q=Math.sqrt(k)*4.4, ex=R(kx+Math.cos(a)*q*1.05), ey=R(ky-13+Math.sin(a)*q*.42); g+=stiel(`M${kx},${ky} L${ex},${ey}`,.45,C.stem)+stern(ex,ey,3.7,5,C.white,C.whiteS,'#e2cf74'); } }\n"))
tausch('kiefer',
 ("g+=stiel('M20,330 C90,300 160,260 270,214',7","      const nadel=","g+=rinde([20,330],[90,300],[160,260],[270,214],11,'#9b5a34',{spitz:.5});\n"),
 ('for(let i=0;i<46;i++){ const t=0.15',"      g+=stiel('M270,214 L270,92'","for(let i=0;i<96;i++){ const t=0.13+i/108, x=R(20+250*t), y=R(330-116*t-8*Math.sin(Math.PI*t)); g+=nadel(x,y,-90-(i%2?50:-50)-rnd()*26+(i%2?0:-180)+180,28+rnd()*13); }\n"),
 ('for(let k=0;k<16;k++){ const y=R(206',"      g+=`<path d=\"M264,96","for(let k=0;k<30;k++){ const y=R(207-k*3.7); g+=nadel(270,y,-120+(k%2?60:0)-rnd()*12,14+k*.16); }\n"),
 ('g+=`<g transform="translate(150,268) rotate(28)">',"      for(let k=0;k<7;k++)","g+=`<g transform=\"translate(158,288) rotate(24)\">${zapfen(0,0,34,48,'#8f6238')}</g>`;\n"))
SCHEIDE="`<path d=\"M${x-27},${y-30} C${x-36},${y-6} ${x-24},${y+10} ${x},${y+11} C${x+24},${y+10} ${x+36},${y-6} ${x+27},${y-30} Q${x+19},${y-18} ${x+11},${y-27} Q${x},${y-12} ${x-10},${y-26} Q${x-19},${y-17} ${x-27},${y-30}Z\" fill=\"#f7f1e2\" stroke=\"#9c8f72\" stroke-width=\".8\"/>`"
tausch('pilz_doppelgaenger',
 ("const pilz=(cx,hut,lam,knolle,ring)=>{","      g+=pilz(190,","const scheide=(x,y)=>"+SCHEIDE+";\n      const pilz=(cx,hut,lam,knolle,ring)=>pilzstiel(cx,112,236,13,{ring:knolle?.16:.24,knolle:0})+(knolle?scheide(cx,234):'')+pilzhut(cx,112,92,64,hut,{lam,glanz:knolle?.3:.2});\n"))
tausch('pilz_aufbau',
 ("g+=`<path d=\"M226,302 C214,270","      // Stiel",""+"/* Stiel und Hut siehe unten */\n"),
 ("g+=`<path d=\"M238,256 C240,200","      // Ring","g+=pilzstiel(250,122,300,14,{ring:.18,knolle:0})+((x,y)=>"+SCHEIDE+")(250,298);\n"),
 ("g+=`<path d=\"M236,150 C236,166","      // Hut","/* Ring im Stiel enthalten */\n"),
 ("g+=`<path d=\"M120,122 C130,50 370,50","      g+=`<path d=\"M124,122","g+=pilzhut(250,122,130,58,'#a4ae6c',{lam:'#f4eedc'});\n"))
tausch('mk_juglon',("+`<path d=\"M110,150 C110,60","      g+=`<path d=\"M110,150 V262","+stiel('M350,190 Q300,150 250,120 M350,180 Q400,140 460,110 M350,170 L345,90',8,'#5a4232')+krone(350,140,240,122,'#4f7a36',.12);\n"))
tausch('bluetentafel',("blatt(70,200,90,40,-150,","{teeth:5,deep:1.25","blatt(110,212,84,36,-158,"))
tausch('holunder_d',("for(const [x,y,r] of [[40,64,22]","      g+=vign(0,","s+=krone(77,60,56,42,C.leaf,.75);\n"))
def boden(m):
    global n; n+=1; return f"{m.group(1)}erde({m.group(2)},{m.group(4)},{m.group(3)})"+(';' if m.group(5) else '+`')
h=re.sub(r'((?:let g=|g\+=))`<rect x="0" y="(\d+|\$\{G\})" width="(\d+)" height="(\d+)" fill="#8b6a45" opacity="\.1\d"/>(?:<path d="M0,\d+ H\d+" class="boden"/>)?(`;)?',lambda m:boden(m).replace('${G}','G'),h)
open(Q,'w').write(h); print('Motive ersetzt:',n)
