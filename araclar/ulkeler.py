# Ülke sınırlarını üretir (deneme/ulke.json ve aynısı functions/ulke.json): python3 araclar/ulkeler.py countries-10m.json
# Kaynak: Natural Earth 1:10m (kamu malı), npm "world-atlas" paketi. Türkiye suları TR_SU'dan alınır; önce araclar/turkiye_siniri.py çalışır.
# Biçim: {u: {kod: [halka…]}, tr: [halka…]}; halka: boylam, enlem farkları (u yüzde bir, tr binde bir derece). Okuyan: ccAt (uygulama ve functions/ulke.js).
import json, os, re, sys
import pycountry
from shapely.geometry import Polygon
K=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');d=json.load(open(sys.argv[1]));t=d['transform'];arcs=[]
for a in d['arcs']:
    x=y=0;o=[]
    for p in a:x+=p[0];y+=p[1];o.append((x*t['scale'][0]+t['translate'][0],y*t['scale'][1]+t['translate'][1]))
    arcs.append(o)
# kodu olmayan bölgeler: tanınan devletin kodu (Kosova'nın XK kodu vardır)
AD={'N. Cyprus':'CY','Dhekelia':'CY','Akrotiri':'CY','Cyprus U.N. Buffer Zone':'CY','Kosovo':'XK','Somaliland':'SO','Siachen Glacier':'IN','Baikonur':'KZ','USNB Guantanamo Bay':'CU','Ashmore and Cartier Is.':'AU','Coral Sea Is.':'AU','Clipperton I.':'FR','Indian Ocean Ter.':'AU','Brazilian I.':'BR','Southern Patagonian Ice Field':'AR','Bir Tawil':'EG'}
ATLA={'Spratly Is.','Scarborough Reef','Serranilla Bank','Bajo Nuevo Bank'}
def ring(r):
    o=[]
    for i in r:
        a=arcs[i] if i>=0 else arcs[~i][::-1];o+=a if not o else a[1:]
    return o
def yaz(c):
    v=[];lx=ly=0
    for x,y in c:
        x=round(x*100);y=round(y*100)
        if v and x==lx and y==ly:continue
        v+=[x-lx,y-ly];lx,ly=x,y
    return v
U={};yok=set()
for g in d['objects']['countries']['geometries']:
    n=g['properties']['name'];z=pycountry.countries.get(numeric=g['id']) if g.get('id') else None;k=z.alpha_2 if z else AD.get(n)
    if not k:yok.add(n);continue
    for p in ([g['arcs']] if g['type']=='Polygon' else g['arcs'] if g['type']=='MultiPolygon' else []):
        for i,r in enumerate(p):
            c=ring(r)
            if len(c)<4:continue
            q=Polygon(c).buffer(0);s=q.simplify(.015)
            if s.is_empty or s.area<3e-4:s=q.buffer(.008).envelope
            for e in getattr(s,'geoms',[s]):
                if e.area>1e-5:U.setdefault(k,[]).append(yaz(list(e.exterior.coords)[:-1]))
assert not yok-ATLA,yok-ATLA
TR=json.loads(re.search(r'const TR_SU=(\[\[.*?\]\]);',open(os.path.join(K,'deneme','index.html'),encoding='utf8').read()).group(1))
j=json.dumps({'u':dict(sorted(U.items())),'tr':TR},separators=(',',':'))
for y in('deneme','functions'):open(os.path.join(K,y,'ulke.json'),'w').write(j)
print(len(U),'ülke',len(j)//1024,'KB')
