#!/usr/bin/env python3
"""Setzt den naturnahen Zeichenstil (natur.js) in das Zeichnungs-Modul IL ein. Wiederholbar.
Beim ersten Lauf werden die alten Helfer entfernt; danach wird nur der Block zwischen den Marken ersetzt."""
import os,re,sys
V=os.path.dirname(os.path.abspath(__file__)); Q=os.path.join(V,'..','..','quelle','gruenwissen.html')
h=open(Q).read(); neu=open(os.path.join(V,'natur.js')).read()
A='  /* NATUR-ANFANG */\n'; E='  /* NATUR-ENDE */\n'
i0=h.index('const IL = (()=>{'); i1=h.index('  const Z={\n',i0); kopf=h[i0:i1]
if A in kopf: kopf=kopf[:kopf.index(A)]+A+neu+E+kopf[kopf.index(E)+len(E):]
else:
    Lz=kopf.split('\n'); aus=[]; weg=False
    start=('  function lg(','  function vg(','  function stil(','  const STIFT=','  const stiel=','  function blatt(','  function korb(','  function stern(','  function jblute(','  function aehre(','  const erde=','  function pfahl(')
    fund=set()
    for z in Lz:
        if re.match(r'  \S',z) and not z.startswith('  }'): weg=False
        s=next((k for k in start if z.startswith(k)),None)
        if s: weg=True; fund.add(s)
        if weg:
            if z=='  }': weg=False
            continue
        aus.append(z)
    if len(fund)!=len(start): sys.exit('Helfer fehlt: '+str(set(start)-fund))
    kopf='\n'.join(aus); m="  let DEFS=[], GM={}, FIG='x', GN=0;"; assert kopf.count(m)==1; kopf=kopf.replace(m,"  let DEFS=[], GM={}, FIG='x', GN=0, DIA=false;")
    a='  let seed=1;'; assert kopf.count(a)==1; kopf=kopf.replace(a,A+neu+E+a)
h=h[:i0]+kopf+h[i1:]
def haken(a,b):
    global h
    if b in h: return
    if h.count(a)!=1: sys.exit('Stelle fehlt: '+a[:90]);
    h=h.replace(a,b)
haken("FIG=id.replace(/[^a-z0-9]/gi,''); DEFS=[]; GM={}; GN=0; const d=Z[id]();","FIG=id.replace(/[^a-z0-9]/gi,''); DEFS=[]; GM={}; GN=0; DIA=QWOptik.istDiagramm(id); const d=Z[id](); d.dia=DIA; d.bewegt=/<animate/.test(d.svg);")
haken("d.lagen=QWOptik.trennen(d.svg); return cache[id]=d;","d.lagen=QWOptik.trennen(d.svg); DIA=false; return cache[id]=d;")
haken("${stift?STIFT('st'+d.fig):''}</defs>","${stift&&!d.dia?STIFT('st'+d.fig,d.bewegt):''}</defs>")
haken("""${stift?(d.lagen?`<g filter="url(#st${d.fig})">${d.lagen.bild}</g>""","""${stift?(d.lagen?`<g${d.dia?'':` filter="url(#st${d.fig})"`}>${d.lagen.bild}</g>""")
haken("""`<g filter="url(#st${d.fig})">${inner}</g>`):inner""","""`<g${d.dia?'':` filter="url(#st${d.fig})"`}>${inner}</g>`):inner""")
haken("""<figure class="illu${d.breit?' illu-breit':''}""","""<figure class="illu${d.dia?' illu-dia':''}${d.breit?' illu-breit':''}""")
open(Q,'w').write(h); print('Natur-Stil eingebaut')
