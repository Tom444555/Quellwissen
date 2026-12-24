#!/usr/bin/env python3
"""Baut die Bildtexturen der Weltkarte aus gemeinfreien Quellen (Aufruf: python3 welt_bilder_prep.py <ordner>):
  bmng.jpg          NASA Blue Marble Next Generation, 5400×2700 (Paket basemap-data, matplotlib/basemap)
  shadedrelief.jpg  Natural Earth, Shaded Relief 10800×5400 (Tom Patterson, gemeinfrei; ebenda)
  etopo1.jpg        NOAA ETOPO1, Relief mit Meeresboden 5400×2700 (US-Behörde, gemeinfrei; ebenda)
  wolken.png        „Fair clouds“, Tom Patterson (gemeinfrei), 4096×2048
  lights.png        NASA Earth at Night (Stadtlichter), 2048×1024
Ergebnis in welt_daten/: relief.webp (8192×4096: Satellitenfarben, Geländeschummerung, Meeresboden), wolken.jpg, nacht.jpg"""
import sys,os
import numpy as np, cv2
ROH=sys.argv[1]; WD=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); B,H=8192,4096
def lade(n,fl=cv2.IMREAD_COLOR):
    i=cv2.imread(os.path.join(ROH,n),fl); assert i is not None,n; return i
def breit(i,interp=cv2.INTER_AREA): return cv2.resize(i,(B,H),interpolation=interp)
def hoch(i,s):  # Feinzeichnung: Helligkeit geteilt durch weichgezeichnete Helligkeit (am 180. Meridian nahtlos)
    g=cv2.cvtColor(i,cv2.COLOR_BGR2GRAY); p=int(s*4); g=cv2.copyMakeBorder(cv2.copyMakeBorder(g,0,0,p,p,cv2.BORDER_WRAP),p,p,0,0,cv2.BORDER_REPLICATE).astype(np.float32)
    w=cv2.GaussianBlur(g,(0,0),s); return ((g+6)/(w+6))[p:-p,p:-p]
bm=breit(lade('bmng.jpg'),cv2.INTER_CUBIC)
sr=breit(lade('shadedrelief.jpg')); f=hoch(sr,14); del sr
et=breit(lade('etopo1.jpg'),cv2.INTER_CUBIC); fe=hoch(et,16); fg=cv2.GaussianBlur(hoch(et,90),(0,0),4); del et
x=bm.astype(np.float32); b,g,r=x[...,0],x[...,1],x[...,2]
meer=np.clip((b-r-6)/16,0,1)*np.clip((b-g+10)/14,0,1)*np.clip((150-r)/40,0,1); meer=cv2.GaussianBlur(meer,(0,0),.8)[...,None]
# Land: Blue Marble ist sehr dunkel – Tonwerte heben, Farben erhalten, Schummerung einrechnen
land=255*np.power(x/255,.74); grau=land.mean(2,keepdims=True); land=grau+(land-grau)*1.12; land*=np.clip(1+(f-1)*1.25,.45,1.6)[...,None]
# Meer: Farbe nach Tiefe (hoehe.jpg), Rücken, Gräben und Hänge aus ETOPO1 in zwei Größen
hh=cv2.GaussianBlur(breit(cv2.imread(os.path.join(WD,'hoehe.jpg'),0),cv2.INTER_CUBIC),(0,0),3).astype(np.float32)/255; t=np.clip((.5-hh)/.4,0,1)
st=[0,.05,.16,.36,.62,1]; F=[(150,142,62),(148,124,42),(130,92,24),(98,60,14),(70,38,9),(44,22,5)]
see=np.stack([np.interp(t,st,[c[k] for c in F]) for k in range(3)],-1).astype(np.float32); see*=np.clip((1+(fe-1)*1.0)*(1+(fg-1)*.45),.5,1.75)[...,None]
o=np.clip(land*(1-meer)+see*meer,0,255).astype(np.uint8)
cv2.imwrite(os.path.join(WD,'relief.webp'),o,[cv2.IMWRITE_WEBP_QUALITY,int(os.environ.get('Q','62'))])
cv2.imwrite(os.path.join(ROH,'vorschau.png'),cv2.resize(o,(2048,1024),interpolation=cv2.INTER_AREA)); cv2.imwrite(os.path.join(ROH,'europa.png'),o[850:1450,3950:4950])
from PIL import Image
w=np.array(Image.open(os.path.join(ROH,'wolken.png')).convert('RGBA')); a=w[...,3] if w[...,3].min()<250 else w[...,0]
cv2.imwrite(os.path.join(WD,'wolken.jpg'),cv2.resize(a,(2048,1024),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,66])
licht=lade('lights.png').max(2).astype(np.float32); licht=np.clip((licht-66)*1.6,0,255)
cv2.imwrite(os.path.join(WD,'nacht.jpg'),np.clip(licht,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,70])
cv2.imwrite(os.path.join(ROH,'wn.png'),np.vstack([cv2.resize(cv2.imread(os.path.join(WD,x),0),(1024,512)) for x in ('wolken.jpg','nacht.jpg')]))
for x in ('relief.webp','wolken.jpg','nacht.jpg'): print(x,os.path.getsize(os.path.join(WD,x))//1024,'KB')
