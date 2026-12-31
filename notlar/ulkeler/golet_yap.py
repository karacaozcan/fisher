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
g('Angelpark Neue Mühle','BB','Neue Mühle 3, 14776 Brandenburg an der Havel',2,None,None,'https://www.angelpark-neue-muehle.de/','işletme sitesi: ava açık 2 gölet (26.000 ve 6.000 m²), bilet fiyatı, kış arası 25 Şubat 2027\'ye kadar; belge şart. İşletmenin kendi boy kuralı var (Teichordnung)'),
g('Angelpark Weddendorf','ST','Wassensdorfer Straße 9, 39646 Oebisfelde-Weferlingen',1,52.4415,11.0124,'https://angelpark-weddendorf.de/','işletme sitesi (20 Aralık 2026): bilet fiyatı, saatler; belge şart'),
g('Forellenhof Paschlewwer','ST','Trinumer Weg 4, 06386 Osternienburger Land-Großpaschleben',None,51.7666,11.9318,'https://freizeit-ferienhof.de/forellenteiche/','işletme sitesi: yapay göletler (50 x 25 m), bilet fiyatı, kış saatleri'),
g('Fischerei Weissenfels','ST','Weg nach der Marienmühle 8, 06667 Weißenfels',3,51.2091,11.9482,'https://www.fischerei-weissenfels.de/aktuelles.htm','işletme sitesi: 3 gölet, saatlik ve günlük bilet, Kasım-Aralık 2026 saatleri. Göletler eski Saale kolunun yanında: sınır yalnız göletleri alır'),
g('Forellenteich Obermarchtal','BW','Datthausen 40, 89611 Obermarchtal',4,None,None,'https://forellenteich-obermarchtal.jimdofree.com/','işletme sitesi: belgesiz av, kilo fiyatı, Aralık 2026 saatleri'),
g('Fischhaus Letscher','BW','Zinsbachwiesen 7, 72213 Altensteig',6,48.5814,8.5739,'https://fischhaus-letscher.de/angelpark/','işletme sitesi: aile balık çiftliği, kilo fiyatı, her gün açık; belge gerekmediği Schwarzwald turizm idaresinin sayfasında'),
g('Forellenpark Kleinenztal','BW','Kleines Enztal 15, 75389 Neuweiler',None,None,None,'https://www.forellenpark-kleinenztal.com/hinweise-fuer-angler/','işletme sitesi: belge gerekmez, kilo fiyatı, balık geri bırakılmaz. Sınır yalnız gölü alır, Kleine Enz ırmağını almaz'),
g('Forellenparadies Weinberger (yalnız Forellensee)','BW','Frohnfalls 51, 74535 Mainhardt',1,None,None,'https://www.forellenparadies.de/angeln/','işletme sitesi: Forellensee\'de belge gerekmez, kilo fiyatı; Palmiye Pazarı-1 Kasım arası açık. Yandaki Karpfensee alınmaz'),
]
A=[('Forellenhof Buchholz, Gräfenhainichen','ST','işletme sitesi açık ama fiyatı yalnız rehberde görüldü; sabit saati yok, randevuyla'),
('Angelteich Stecklenberg, Thale','ST','işletme sitesi açılmadı; bilgi yalnız rehberde'),
('Forellenhof Möllensdorf, Coswig','ST','yeniden açık (30 Aralık 2026 av günü) ama fiyat sitede yok; göletler dereden besleniyor, kapalı su sayılıp sayılmadığı belirsiz'),
('Belser Forellenzucht, Haigerloch-Gruol','BW','ücretli ve açık, balık çiftliği; belge gerekip gerekmediği işletmenin sayfalarında yok'),
('Forellenhof Rottstock (25 Teiche)','BB','işletme sitesi okunamadı')]
R=[('Mellenseer Teiche','BB','halka açık av bitmiş (Brandenburg turizm sitesi)'),('Forellenparadies Weinberger, Karpfensee','BW','belge şart; tesis istisnası kesin değil'),
('Angelteiche Kattenstieg','BB','ücretli ama eyalet dernek suyu numarası da var (P08-107): istisna kesin değil, yazılı cevap gerekir'),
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
