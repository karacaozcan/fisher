# Almanya ücretli göletleri -> almanya-goletler.json ve eyalet denetimi: python3 notlar/ulkeler/golet_yap.py
import json,os
D=os.path.dirname(os.path.abspath(__file__))
def g(ad,ey,adres,sayi,la,lo,site,kanit):return dict(ad=ad,eyalet=ey,adres=adres,golet=sayi,yaklasik=[la,lo] if la else None,sinir=None,site=site,kanit=kanit,bakildi='2026-12-31')
O=[
g("Manne's Angelteich im Winkel",'BB','Am Speicherbecken 1, 14641 Nauen-Markee',1,None,None,'https://www.angelteich-im-winkel.de/','işletme sitesi: tek gölet, 28.000 m², belge gerekmez; fiyat ve saatler 2026 rehberlerinde. Sitede adres "Im Speicherbecken 1" yazıyor'),
g('Angelteiche Werdermühle','BB','Niemegker Straße 3, 14823 Niemegk',6,52.0753,12.6564,'https://www.flaemingforelle.de/standorte/niemegk-werdermuehle','işletme sitesi: bilet ve kilo fiyatı, Aralık 2026 bayram saatleri'),
g('Angelteich Märtensmühle','BB','Lindenallee, 14947 Trebbin-Märtensmühle',None,52.1591,13.1864,'http://angelteich-mmuehle.de/zeiten','işletme sitesi: 1 Kasım 2026 saatleri; bilet fiyatı rehberden'),
g('Fischerhof Gahrns','ST','Am Rottweg 1, 39638 Gardelegen',None,52.5202,11.3853,'https://fischerhof-gahrns.de/','işletme sitesi (10 Kasım 2026): günlük bilet ve kilo fiyatı'),
g('Ermstalfischerei Strobel','BW','Enge 1, 72574 Bad Urach-Seeburg',None,None,None,'https://www.ermstalfischerei.de/','işletme sitesi: kilo fiyatı, belge gerekmez (tesis sayıldığını gösterir), balık geri bırakılmaz'),
g('Angelpark Ötisheim','BW','Im Röhrich 1, 75443 Ötisheim',None,None,None,'https://www.angelnmachtspass.de/','işletme sitesi: 1 Kasım 2026\'dan beri yalnız hafta sonu, belge gerekmez, balık geri bırakılmaz'),
]
A=[('Fischerei Weissenfels','ST','işletme sitesinde 3 gölet var ama site 2021 tarihli; fiyat görülmedi'),
('Forellenhof Buchholz, Gräfenhainichen','ST','işletme sitesi Ekim 2026; fiyat sayfası okunmadı'),
('Forellenhof Paschlewwer, Großpaschleben','ST','işletme sitesinde gölet var; fiyat ve kural görülmedi'),
('Forellensee Weddendorf','ST','yalnız rehberde'),('Angeln im Wurmbachtal Stecklenberg','ST','yalnız rehberde'),
('Forellenhof Möllensdorf','ST','su azlığından av durdurulmuş'),
('Forellenteich Obermarchtal','BW','ücretli ve açık; kanunda "tesis" sayılıp sayılmadığı bilinmiyor'),
('Fischhaus Letscher, Altensteig','BW','ücretli ve açık; tesis sayılıp sayılmadığı bilinmiyor'),
('Belser Forellenzucht, Haigerloch-Gruol','BW','ücretli ve açık; tesis sayılıp sayılmadığı bilinmiyor'),
('Forellenparadies Weinberger, Mainhardt','BW','fiyat görülmedi'),('Forellenpark Kleinenztal','BW','adres ve fiyat görülmedi'),
('Forellenhof Rottstock (25 Teiche)','BB','işletme sitesi açılmadı'),('Mellenseer Teiche','BB','işletme sitesi okunamadı'),('Angelpark Neue Mühle, Brandenburg/Havel','BB','yalnız rehberde')]
R=[('Angelteiche Kattenstieg','BB','ücretli ama eyalet dernek suyu numarası da var (P08-107): istisna kesin değil, yazılı cevap gerekir'),
('Zielfinger Angelseen','BW','iki büyük göl, tesis değil; belge şart'),('Hirschfeldsee, Oedheim','BW','kamp alanı gölü, belge şart'),
('Bernau (Staubecken der Panke)','BB','dere üstü baraj, dernek suyu'),
('Forellenhof Ittertal','HE','rehberler Baden-Württemberg yazıyor, gölet Hessen\'de (Sensbachtal)')]
ey=json.load(open(D+'/almanya-eyaletler.json'))['eyalet']
def ic(la,lo,r):
    s=False
    for (a,b),(c,d) in zip(r,r[1:]):
        if (a>la)!=(c>la) and lo<(d-b)*(la-a)/(c-a)+b:s=not s
    return s
def hangi(la,lo):
    for k,P in ey.items():
        for p in P:
            R_=p if isinstance(p[0][0],list) else [p]
            if ic(la,lo,R_[0]) and not any(ic(la,lo,h) for h in R_[1:]):return k
for o in O:
    if o['yaklasik']:assert hangi(*o['yaklasik'])==o['eyalet'],o['ad']
f=lambda L:[dict(ad=a,eyalet=e,neden=n) for a,e,n in L]
json.dump({'aciklama':'onayli: işletmesinin kendi sitesinden doğrulandı. sinir null oldukça uygulamada KULLANILMAZ (yaklasik nokta rehberden gelir, sınır değildir). aday: kanıt eksik. alinmaz: gölet kuralı uygulanmaz.','onayli':O,'aday':f(A),'alinmaz':f(R)},open(D+'/almanya-goletler.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(len(O),len(A),len(R))
