# Almanya iç su kuralları -> almanya-sinirlar.json, eyalet sınırları -> almanya-eyaletler.json
# python3 notlar/ulkeler/almanya_yap.py [ne_10m_admin_1_states_provinces.geojson]  (Natural Earth 1:10m, kamu malı)
# Satır: "Kart: en az[-en çok] cm | gg.aa-gg.aa | not". X = yıl boyu yasak. Tür adı köşeli parantezdeyse uygulamada kartı yok.
import json,sys,os
D=os.path.dirname(os.path.abspath(__file__))
S='Pullu sazan+Aynalı sazan'
E={
'SH':('Schleswig-Holstein','R','BiFVO; bakanlık bilgi notu, Şubat 2026',f'''Tatlı su turnası: 45 | 15.02-15.04
Sudak: 45 | 15.03-15.05
Alabalık (doğal): 30 | 01.10-28.02
Yılan balığı: 50
{S}: 35
Kadife: 25
Bıyıklı balık: X
[Äsche]: 35 | 01.01-30.04
[Rapfen]: 50
[Quappe]: 35 | 01.01-28.02
[Meerforelle]: 40 | 01.10-28.02
[Lachs]: 60 | 01.10-28.02
[Große Maräne]: 30'''),
'MV':('Mecklenburg-Vorpommern','R','BiFVO M-V',f'''Tatlı su turnası: 45 | | kapanışı su sahibi belirler
Sudak: 45 | | kapanışı su sahibi belirler
Perch: 17
Alabalık (doğal): 30 | 01.10-31.03
Yılan balığı: 50 | 01.12-28.02
{S}: 40
Kadife: 25
Yayın: 70 | 01.05-30.06
Bıyıklı balık: X
[Äsche]: 30
[Rapfen]: 35
[Quappe]: 30 | 01.01-15.02
[Meerforelle]: 45 | 01.09-31.03
[Lachs]: 60 | 01.09-31.03
[Große Maräne]: 30 | 01.10-31.12
[Aland]: 25
[Nase]: X'''),
'NI':('Niedersachsen','R','Binnenfischereiordnung (LAVES resmî metni)','''Tatlı su turnası: 40 | 01.02-15.04
Sudak: 35 | 15.03-30.04
Alabalık (doğal): 25 | 15.10-15.02
Gökkuşağı alabalığı: 25
Yılan balığı: 35 | | Leer, Aurich, Friesland, Wittmund, Ammerland, Wesermarsch, Cuxhaven, Stade, Emden ve Wilhelmshaven'da 28 cm
Yayın: 50
Bıyıklı balık: 35
[Äsche]: 30 | 01.03-15.05
[Quappe]: 35
[Rapfen]: X | | yalnız aşılandığı suda, en az 40 cm
[Nase]: X | | yalnız aşılandığı suda, en az 25 cm
[Lachs]: X | | yalnız aşılandığı suda, en az 50 cm, 15 Eki-15 Mar kapalı
[Meerforelle]: X | | yalnız aşılandığı suda, en az 40 cm, 15 Eki-15 Şub kapalı'''),
'HB':('Bremen','R','Bremische Binnenfischereiverordnung, 30 Eyl 2011','''Tatlı su turnası: 60 | 01.02-15.05
Sudak: 40 | 01.02-15.05
Perch: 15 | 01.02-15.05
Alabalık (doğal): 30 | 15.10-15.03 | yalnız aşılanmış sularda
Yılan balığı: 45
Kasna: 30
[Äsche]: | 01.03-15.05 | resmî metinde boy "35 m" diye yanlış basılmış
[Rapfen]: 40
[Quappe]: 35
[Meerforelle]: 50 | 15.10-15.03
[Lachs]: 60 | 15.10-15.03'''),
'HH':('Hamburg','R','HmbFAnGDVO, Anlage 1 ve 2',f'''Tatlı su turnası: 45-75 | 01.02-31.05 | günde 2
Sudak: 45-75 | 01.02-31.05 | günde 2
Perch: 10-35
Alabalık (doğal): 20-40 | 15.10-15.02
Yılan balığı: 45-75 | | günde 3
{S}: 35
Kadife: 25-45
[Äsche]: | 01.01-15.05
[Rapfen]: 50-70 | | günde 1
[Quappe]: 30-50 | | günde 3
[Meerforelle]: 40-65 | 15.10-15.02 | günde 2
[Lachs]: X'''),
'BE':('Berlin','R','LFischO Anlage 1, 21 Kas 2025',f'''Tatlı su turnası: 45 | 01.01-30.04
Sudak: 45 | 01.01-31.05 | yılan balığı ile toplam günde 3
Alabalık (doğal): 30 | 01.10-30.04
Gökkuşağı alabalığı: 25 | 01.10-30.04
Yılan balığı: 50 | | sudak ile toplam günde 3
{S}: 35
Kadife: 25
Yayın: 75
Kasna: 30
Bıyıklı balık: X
Karabalık: X
[Äsche]: 30 | 01.12-31.05
[Rapfen]: 40 | 01.04-30.06
[Quappe]: 30
[Bachsaibling]: 25 | 01.10-30.04
[Seeforelle]: 60 | 01.10-31.05
[Aland]: 30
[Hasel]: 15
[Zope]: 20 | 01.03-31.05
[Große Maräne]: 30 | 01.10-31.12 | akarsuda yıl boyu yasak
[Kleine Maräne]: 15
[Nase]: X
[Meerforelle]: X
[Lachs]: X
[Gründling]: X'''),
'BB':('Brandenburg','R','BbgFischO, 24 Ağu 2026',f'''Tatlı su turnası: 45 | 01.02-31.03
Sudak: 45 | 01.04-31.05
Alabalık (doğal): 30 | 16.10-15.04
Yılan balığı: 50 | | günde 3
{S}: 35
Kadife: 25
Bıyıklı balık: 40 | 01.05-31.07
[Äsche]: 30 | 01.12-31.05
[Rapfen]: 40 | 01.04-30.06
[Quappe]: 30
[Aland]: 30
[Nase]: X
[Lachs]: X | | aşılanmış balık en az 60 cm, 16 Eki-15 Nis kapalı
[Meerforelle]: X | | aşılanmış balık en az 60 cm, 16 Eki-15 Nis kapalı
[Seeforelle]: X | | aşılanmış balık en az 60 cm, 16 Eki-15 Nis kapalı
[Gründling]: X'''),
'ST':('Sachsen-Anhalt','R','FischO LSA, 6 Mar 2013 (31 Ara 2026 itibarıyla geçerli son metin)',f'''Tatlı su turnası: 50 | 15.02-30.04
Sudak: 50 | 15.02-31.05
Alabalık (doğal): 25 | 15.09-31.03
Gökkuşağı alabalığı: 25
Yılan balığı: 50
{S}: 35
Kadife: 25
Bıyıklı balık: 45 | 01.04-30.06
[Äsche]: 30 | 01.12-15.05
[Rapfen]: 40
[Quappe]: 30
[Zährte]: 30
[Große Maräne]: 30
[Kleine Maräne]: 12
[Nase]: X
[Meerforelle]: X
[Lachs]: X'''),
'SN':('Sachsen','R','SächsFischVO, 22 Nis 2022',f'''Tatlı su turnası: 50 | 01.02-30.04
Sudak: 50 | 01.02-31.05
Alabalık (doğal): 28 | 01.10-30.04
Gökkuşağı alabalığı: 25 | 01.10-30.04 | kapanış yalnız akarsuda
Yılan balığı: 50
{S}: 40
Kadife: 25
Kızılkanat: 20 | | yalnız akarsuda
Karabalık: 15 | 01.02-30.06
[Seesaibling]: 28 | 01.10-30.04
[Große Maräne]: 30 | 01.10-31.12
Bıyıklı balık: 50 | 15.04-30.06
[Äsche]: 35 | 01.01-15.06
[Rapfen]: 40 | 01.01-31.05
[Quappe]: X | | Elbe, birleşik Mulde ve Weiße Elster'de en az 30 cm, 1 Oca-31 Mar kapalı
[Bachsaibling]: 25 | 01.10-30.04
[Seeforelle]: 60 | 01.10-30.04
[Meerforelle]: 60 | 01.10-30.04
[Lachs]: 60 | 01.10-30.04
[Aland]: 20
[Nase]: X | | Elbe'de en az 40 cm, 1 Oca-15 Haz kapalı'''),
'TH':('Thüringen','R','ThürFischAVO, 11 Ağu 2020',f'''Tatlı su turnası: 50 | 15.02-30.04
Sudak: 45 | 01.04-31.05
Alabalık (doğal): 30 | 01.10-31.03
Yılan balığı: 50 | 01.11-28.02
{S}: 35
Kadife: 25
Yayın: 50
Kasna: 20
Kızılkanat: 15
Bıyıklı balık: 40 | 01.04-31.08
[Äsche]: 35 | 01.02-31.05
[Quappe]: 30 | 01.11-31.03
[Rapfen]: X
[Aland]: X
[Nase]: X
[Meerforelle]: X
[Lachs]: X'''),
'NW':('Nordrhein-Westfalen','R','LFischVO, 3 Tem 2026',f'''Tatlı su turnası: 45 | 15.02-30.04
Sudak: 40 | 01.04-31.05
Alabalık (doğal): 25 | 20.10-15.03
Yılan balığı: 50 | | Ren ana kolunda 1 Eki-1 Mar kapalı
{S}: 35
Kadife: 25
Bıyıklı balık: 35 | 15.05-15.06
[Äsche]: 30 | 01.03-30.04 | bazı akarsu bölümlerinde yıl boyu yasak
[Nase]: 30 | 01.03-30.04
[Seeforelle]: 50 | 20.10-15.03
[Seesaibling]: 30 | 20.10-15.03
[Aland]: 25
[Quappe]: X
[Meerforelle]: X
[Lachs]: X'''),
'HE':('Hessen','R','HFischV, 14 Nis 2023 (Aralık 2025 değişikliği bunlara dokunmuyor)','''Tatlı su turnası: 50-90 | 01.02-15.04
Sudak: 50
Alabalık (doğal): 25-60 | 01.10-31.03
Yılan balığı: 50-70 | 15.09-01.03
Pullu sazan: 45-60 | 15.03-31.05 | yalnız yabani sazan
Kadife: 25-45 | 01.05-30.06
Kızılkanat: 20-30 | 15.03-31.05
Bıyıklı balık: 40-60 | 01.05-30.06
Karabalık: X
[Äsche]: 30-45 | 01.03-15.05
[Nase]: 25-40 | 15.03-30.04
[Meerforelle]: 25-60 | 01.10-31.03
[Seeforelle]: 25-60 | 01.10-31.03
[Quappe]: X
[Lachs]: X'''),
'RP':('Rheinland-Pfalz','R','LFischO, 11 Şub 2026 (31 Ara 2026 itibarıyla geçerli son metin)',f'''Tatlı su turnası: 50 | 01.02-31.05
Sudak: 45 | 15.03-15.05 | Lahn'da 1 Nis-31 May
Alabalık (doğal): 25 | 15.10-15.03
Yılan balığı: 50
{S}: 35
Kadife: 25
Kızılkanat: 15
Kızılgöz: 15
Bıyıklı balık: 35 | 01.05-15.06
Karabalık: X
[Äsche]: 30 | 15.02-30.04
[Nase]: 30 | 15.03-30.04 | Ren, Mosel ve Lahn'da kapanış yok
[Seeforelle]: 60
[Blaufelchen]: 25
[Hasel]: 15
[Güster]: 15
[Quappe]: X
[Aland]: X
[Meerforelle]: X
[Lachs]: X'''),
'SL':('Saarland','R','LFO, 27 Şub 2020',f'''Tatlı su turnası: 50 | 15.02-31.05
Sudak: 45 | 15.02-31.05
Alabalık (doğal): 25 | 01.10-31.03
Yılan balığı: 50
{S}: 35
Kadife: 25
Bıyıklı balık: 40 | 15.03-15.06
[Äsche]: 30 | 01.03-30.04
[Nase]: 35 | 15.03-15.06
[Quappe]: X
[Meerforelle]: X
[Lachs]: X'''),
'BW':('Baden-Württemberg','R','LFischVO, 2022 metni',f'''Tatlı su turnası: 50 | 15.02-15.05 | Main'de 1 Şub-30 Nis
Sudak: 45 | 01.04-15.05 | Main'de en az 50 cm, 1 Şub-30 Nis
Alabalık (doğal): 25 | 01.10-28.02 | 800 m üstünde 20 cm, Hochrhein'da 35 cm
Gökkuşağı alabalığı: | 01.10-28.02
Yılan balığı: 50 | 15.09-01.03 | yalnız Ren havzasında
{S}: 35
Kadife: 25 | 15.05-30.06
Bıyıklı balık: 40 | 01.05-15.06
[Äsche]: 30 | 01.02-30.04
[Rapfen]: 40 | 01.03-31.05 | yalnız Tuna havzasında
[Quappe]: 30 | 01.11-28.02
[Seeforelle]: 50 | 01.10-28.02
[Seesaibling]: 25 | 01.10-28.02
[Bachsaibling]: | 01.10-28.02
[Felchen]: 30 | 15.10-10.01
[Huchen]: 70 | 01.02-31.05 | yalnız Tuna havzasında
[Nase]: 35 | 15.03-31.05
[Aland]: 25 | 01.04-31.05
[Meerforelle]: X
[Lachs]: X'''),
'BY':('Bayern','R','AVBayFiG eki, 1 Haz 2025; ilçe (Bezirk) kuralı daha sıkı olabilir',f'''Tatlı su turnası: 50 | 15.02-30.04
Sudak: 50 | 15.02-30.04
Alabalık (doğal): 26 | 01.10-15.03
Gökkuşağı alabalığı: 26 | 15.12-15.03
Yılan balığı: 50 | 01.10-31.12
{S}: 35
Kadife: 26 | 01.05-30.06
Bıyıklı balık: 40 | 01.05-30.06
Karabalık: X
[Äsche]: 35 | 01.01-30.04
[Rapfen]: 40 | 01.03-30.04
[Quappe]: 40
[Huchen]: 90 | 15.02-30.06
[Renke]: 30 | 15.10-31.12
[Seeforelle]: 60 | 01.10-15.03
[Seesaibling]: 30 | 01.10-31.12
[Nase]: 30 | 01.03-30.04
[Aland]: 30 | 01.03-30.04
[Meerforelle]: X | | Elbe, Ren ve Weser havzası
[Lachs]: X | | Elbe, Ren ve Weser havzası'''),
}
# bütün türleri ilgilendiren dönem ve yem yasakları
SINIR='Lüksemburg sınırındaki Mosel, Sauer ve Our ayrı (Grenzfischereiverordnung): Mosel ve Sauer 1 Mar-14 Haz, Our 1 Oca-31 Mar her türlü av yasak; turna (50 cm) ve sudak (45 cm) 1 Oca-14 Haz kapalı; günde en çok 3 alabalık türü ve 1 turna'
G={'RP':['15 Eki-15 Mar: § 18 bahar listesinde olmayan bütün açık sularda (küçük dere ve ırmaklar) her türlü av yasak','15 Nis-31 May: Ren, Mosel, Lahn, Nahe, Saar, Sieg ve § 18\'deki öteki sularda sahte yem yasak (yapay sinek serbest)',SINIR],
'SL':[SINIR],'HE':['Bütün balıkları geri bırakarak yapılan av (catch and release) yasak'],
'HB':['1 Şub-15 May: sahte yem ve balık yemi yasak'],'HH':['1 Şub-31 May: sahte yem ve ölü balık yemi yasak (yapay sinek; Elbe ana akıntısı; Bille ve Alster\'in yukarısı hariç)','Kleine Alster, Stadtparksee, Eppendorfer Mühlenteich ve § 9\'daki öteki sularda yıl boyu av yasak'],
'BE':['1 Oca-30 Nis: yırtıcı balık yemi yasak'],'BY':['Kapanış saat 12:00\'de başlar ve biter','Ölçüsü tutan balık nedensiz geri bırakılamaz'],
'ST':['30 hektardan küçük suda sırtı avı yasak'],'BB':['Ortak kullanılan sularda gece avı yasak (gün batımından 1 saat sonra, gün doğumundan 1 saat önceye kadar)']}
# Ücretli gölet (Angelteich, Forellensee): kanun: 0 boy/kapanış uygulanmaz, 1 uygulanır, null belirsiz; belge: 1 Fischereischein gerekir, 0 gerekmez, null işletmeye bağlı
P={'ST':(0,1,'R','FischO LSA § 24: balığı sahipli kapalı özel göletlerde boy ve kapanış uygulanmaz'),
'BB':(0,None,'R','Eyalet broşürü 2026: ticari göletlerde boy ve kapanış uygulanmaz; yırtıcı balık avında belge aranabilir'),
'BY':(None,1,'2','Yalnız balık yetiştirilen kapalı sular muaf; olta göleti için işletmeye sorulur'),
'NI':(1,0,'R','Eyalet göletlere boy, kapanış ve yasak tür kurallarını uygular; belge şart değil, bilgisi olmayan gözetim altında avlanır'),
'NW':(1,1,'2','Olta avı yapılan gölet kanun kapsamında'),'SH':(1,0,'2','Ticari gölette belge gerekmez; işletme gözetmen bulundurur, boy ve kapanışa uyulur'),
'HH':(None,1,'2','Alabalık kapanışı ticari balık çiftliğinde uygulanmaz'),'BW':(0,0,'R','LFischVO § 23: balık çiftliği sayılan tesiste boy ve kapanış uygulanmaz; tesis sayılmayan göletlerde uygulanır'),'HE':(None,1,'R','HFischV § 15: ticari tesis yalnız olta avı için değilse muaf; yalnız olta göletinde kural uygulanır'),
'SN':(None,0,'2','İdareye bildirilmiş, gözetimli tesiste belge gerekmez'),'BE':(None,None,'2','Çelişkili kaynak; işletmeye sorulur'),
**{k:(None,1,'2','') for k in('MV','HB','RP','SL','TH')}}
def b(x):
    a,c=x.split('-');d1,m1=map(int,a.split('.'));d2,m2=map(int,c.split('.'))
    return [[m1,d1,m2,d2]] if (m1,d1)<=(m2,d2) else [[m1,d1,12,31],[1,1,m2,d2]]
M={'Lachs':'Somon','Äsche':'Gölge balığı','Rapfen':'Kocaağız','Quappe':'Tatlı su gelinciği','Seesaibling':'Alp alabalığı','Bachsaibling':'Kaynak alabalığı','Seeforelle':'Göl alabalığı','Meerforelle':'Deniz alabalığı','Große Maräne':'Koregon','Blaufelchen':'Koregon','Felchen':'Koregon','Renke':'Koregon','Nase':'Karaburun','Aland':'Orfe','Huchen':'Tuna alabalığı'} # 1 Oca 2027: kartı yapılan türler
YENI={k['ad'] for k in json.load(open(D+'/../yeni-kartlar.json',encoding='utf8'))['kartlar']}
out={'aciklama':'Almanya iç suları, eyalet eyalet. Biçim uygulamadaki LIMITS ile aynı (cm en az, max en çok, ban [ay,gün,ay,gün], banned). kartsiz: uygulamada kartı olmayan türler (Almanca adıyla). genel: bütün türleri ilgilendiren yasaklar. golet: ücretli gölet. kaynak R: resmî metinden, 2: ikinci el. Üreten: almanya_yap.py','tarih':'2026-12-31','izin':'Su sahibinin izin belgesi (Erlaubnisschein) daha sıkı olabilir; o geçerlidir.','eyalet':{}}
n=0
for k,(ad,ks,ky,t) in E.items():
    e={'ad':ad,'kaynak':ks,'metin':ky,'tur':{},'kartsiz':{},'genel':G.get(k,[])}
    for l in t.split('\n'):
        a,r=l.split(':',1);r=[x.strip() for x in r.split('|')]+['','']
        o={}
        if r[0]=='X':o['banned']=True
        elif r[0]:
            q=r[0].split('-');o['cm']=int(q[0])
            if len(q)>1:o['max']=int(q[1])
        if r[1]:o['ban']=b(r[1])
        if r[2]:o['not']=r[2]
        assert o,l
        for x in a.split('+'):
            h=e['kartsiz'] if x[0]=='[' else e['tur'];x=x.strip('[]')
            if x in M:h,x=e['tur'],M[x]
            assert x not in h,(k,x);h[x]=o;n+=1
    p=P[k];e['golet']={'kanun':p[0],'belge':p[1],'kaynak':p[2],'not':p[3]};out['eyalet'][k]=e
assert len(E)==16
h=open(D+'/../../deneme/index.html',encoding='utf8').read()
for c in {c for e in out['eyalet'].values() for c in e['tur']}:assert c in YENI or "'"+c+"'" in h or '"'+c+'"' in h,c
json.dump(out,open(D+'/almanya-sinirlar.json','w',encoding='utf8'),ensure_ascii=False,indent=1);print(n,'kayıt')
if len(sys.argv)>1:
    import shapely;from shapely.geometry import shape,mapping,Point
    d=json.load(open(sys.argv[1]));F=[f for f in d['features'] if f['properties'].get('iso_a2')=='DE' or f['properties'].get('adm0_a3')=='DEU']
    K=[f['properties']['iso_3166_2'].split('-')[1] for f in F];assert sorted(K)==sorted(E),K
    s=shapely.coverage_simplify([shape(f['geometry']) for f in F],.004) if hasattr(shapely,'coverage_simplify') else [shape(f['geometry']).simplify(.002) for f in F]
    o={}
    for k,g in zip(K,s):
        o[k]=[[[round(y,3),round(x,3)] for x,y in p.exterior.coords] if not p.interiors else [[[round(y,3),round(x,3)] for x,y in r.coords] for r in [p.exterior,*p.interiors]] for p in (g.geoms if g.geom_type=='MultiPolygon' else [g]) if p.area>1e-5]
    json.dump({'aciklama':'Eyalet sınırları [enlem, boylam]; delikli parça iç içe liste (Brandenburg içinde Berlin). Natural Earth 1:10m, kamu malı; 1-2 km sapabilir.','eyalet':o},open(D+'/almanya-eyaletler.json','w'),ensure_ascii=False,separators=(',',':'))
    G2=dict(zip(K,s))
    for ad,la,lo,k in [('Berlin Müggelsee',52.435,13.65,'BE'),('Potsdam',52.40,13.05,'BB'),('Müritz',53.42,12.70,'MV'),('Hamburg',53.55,10.0,'HH'),('Bremen',53.08,8.8,'HB'),('Bremerhaven',53.54,8.59,'HB'),('Köln',50.94,6.96,'NW'),('Mainz',50.0,8.26,'RP'),('Edersee',51.18,9.0,'HE'),('Chiemsee',47.88,12.4,'BY'),('Geiseltalsee',51.31,11.87,'ST'),('Leipzig',51.34,12.37,'SN'),('Bleilochtalsperre',50.52,11.72,'TH'),('Bostalsee',49.56,7.07,'SL'),('Stuttgart',48.78,9.18,'BW'),('Steinhuder Meer',52.47,9.33,'NI'),('Plöner See',54.13,10.41,'SH')]:
        r=[x for x,g in G2.items() if g.contains(Point(lo,la))];print('ok' if r==[k] else 'HATA',ad,r)
