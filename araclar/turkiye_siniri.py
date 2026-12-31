# Türkiye ve kıyı sularının sınırını üretir (deneme/index.html içindeki TR_SU): python3 araclar/turkiye_siniri.py countries-10m.json
# Kaynak: Natural Earth 1:10m (kamu malı), npm "world-atlas" paketi. Denizde: en yakın kara Türkiye ise ve kıyıya karasuyu genişliğinden yakınsa Türkiye:
# Ege'de 6, Karadeniz ve Akdeniz'de 12 deniz mili; Marmara'nın tamamı. Ege-Akdeniz ayrımı Marmaris-Rodos hattı (28,27 D).
import json, sys, math
from shapely.geometry import shape, Polygon, MultiPolygon, MultiPoint, Point
from shapely.ops import unary_union, voronoi_diagram
from shapely.strtree import STRtree
d=json.load(open(sys.argv[1]));t=d['transform'];K=math.cos(math.radians(39))
arcs=[]
for a in d['arcs']:
    x=y=0;o=[]
    for p in a:x+=p[0];y+=p[1];o.append(((x*t['scale'][0]+t['translate'][0])*K,y*t['scale'][1]+t['translate'][1]))
    arcs.append(o)
def ring(r):
    o=[]
    for i in r:
        a=arcs[i] if i>=0 else arcs[~i][::-1];o+=a if not o else a[1:]
    return o
box=Polygon([(24*K,34),(47*K,34),(47*K,44),(24*K,44)]);tr=[];ot=[]
for g in d['objects']['countries']['geometries']:
    P=[g['arcs']] if g['type']=='Polygon' else g['arcs'] if g['type']=='MultiPolygon' else []
    for p in P:
        R0=[r for r in map(ring,p) if len(r)>3]
        if not R0:continue
        s=Polygon(R0[0],R0[1:]).buffer(0)
        if not s.intersects(box):continue
        (tr if g['properties']['name']=='Turkey' else ot).append(s.intersection(box))
# haritada bulunmayan küçük Yunan adaları: enlem, boylam, yarıçap (km)
ADA=[(36.143,29.583,2.2),(36.125,29.51,.6),(37.29,27.09,1.6),(37.46,26.97,2.2),(36.935,27.14,2.4),(38.52,26.23,2.6),(37.065,27.08,1),(37.38,26.735,1.6)]
TR=unary_union(tr);R=22.224/111.2;EGE=Polygon([(x*K,y) for x,y in [(22,34),(28.27,34),(28.27,39),(27.5,39.9),(26.2,40.0),(26.35,40.25),(26.75,40.5),(27.0,40.75),(26.5,41),(22,41)]])
Z=unary_union([TR.buffer(R/2,8),TR.buffer(R,8).difference(EGE)]);ot+=[a for a in (Point(o*K,e).buffer(r/111.2,4) for e,o,r in ADA)]
OT=unary_union([o.intersection(Z.envelope.buffer(R)) for o in ot]);YK=Z.buffer(R,8)
def pts(g):
    o=[]
    for p in getattr(g,'geoms',[g]):
        for r in [p.exterior,*p.interiors]:
            n=int(r.length/.009)+1;o+=[r.interpolate(i*r.length/n) for i in range(n)]
    return o
A=pts(TR);B=[p for p in pts(OT) if YK.contains(p)]
q=lambda p:(round(p.x,6),round(p.y,6));TA={q(p) for p in A};U=TA|{q(p) for p in B}
V=voronoi_diagram(MultiPoint(sorted(U)),envelope=box);T=STRtree([Point(u) for u in sorted(U)]);L=sorted(U);C=[]
for c in V.geoms:
    i=[L[k] for k in T.query(c,predicate='contains')]
    if i and i[0] in TA:C.append(c)
S=unary_union([TR,unary_union(C).intersection(Z)]).difference(OT).simplify(.0035);out=[]
for p in getattr(S,'geoms',[S]):
    if p.area<1e-5:continue
    for r in [p.exterior]: # Marmara'nın ortası gibi delikler de Türkiye'dir
        v=[];lx=ly=0
        for x,y in list(r.coords)[:-1]:
            x=round(x/K*1000);y=round(y*1000);v+=[x-lx,y-ly];lx,ly=x,y
        out.append(v)
print(json.dumps(out,separators=(',',':')))
