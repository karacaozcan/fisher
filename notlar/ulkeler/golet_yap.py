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
g('Forellenanlage Klein Wall','BB','Klein Wall, 15537 Grünheide (Mark)',None,52.4160,13.8701,'https://klein-wall.de/preise/','işletme sitesi: günlük bilet ve kilo fiyatı, tutulan balık geri bırakılmaz, 25 Ocak-26 Şubat 2027 arası kapalı. Sınır yalnız göletleri alır, Löcknitz deresini almaz'),
g('Fischerhof Berner','BB','Phöbener Chaussee 5a, 14542 Werder (Havel)',1,52.4141,12.9106,'http://www.raeucherfisch-werder.de/','işletme sitesi (Kasım 2026): belge gerekmez, bilet çiftlik dükkânından, yıl sonu saatleri. Sitedeki bilet fiyatlarının gölete mi Havel\'e mi ait olduğu yazmıyor. Sınır yalnız göleti alır, Havel\'i almaz'),
g('Fischzucht Zippelsförde','BB','Rheinshagener Weg 10, 16816 Neuruppin-Zippelsförde',None,52.9931,12.8983,'https://www.fz-zippelsfoerde.de/index.php/angelpark','işletme sitesi: giriş ve kilo fiyatı, Aralık 2026 saatleri; adres Brandenburg turizm sitesinden. Sınır yalnız göletleri alır, Rhin deresini almaz'),
g('Angelteiche Stolpe','BB','Am Süßen Grund, 16278 Angermünde-Stolpe',None,52.9797,14.1052,'https://www.fischerei-angermuende.de/angelteiche/','işletme sitesi: giriş ücretsiz, tutulan balık satın alınır, belge gerekmez; 2026 mevsimi 2 Nisan\'da başladı, Paskalya-Ekim sonu arası açık'),
]
A=[('Forellenhof Buchholz, Gräfenhainichen','ST','işletme sitesi açık ama fiyatı yalnız rehberde görüldü; sabit saati yok, randevuyla'),
('Angelteich Stecklenberg, Thale','ST','işletme sitesi açılmadı; bilgi yalnız rehberde'),
('Forellenhof Möllensdorf, Coswig','ST','yeniden açık (30 Aralık 2026 av günü) ama fiyat sitede yok; göletler dereden besleniyor, kapalı su sayılıp sayılmadığı belirsiz'),
('Belser Forellenzucht, Haigerloch-Gruol','BW','ücretli ve açık, balık çiftliği; belge gerekip gerekmediği işletmenin sayfalarında yok'),
('Forellenhof Rottstock (25 Teiche)','BB','işletme sitesi okunamadı')]
A+=[('Angelsee Zordel, Neuenbürg', 'BW', 'balık çiftliği açık; gölette av koşulu ve belge bilgisi işletme sayfasında yok, turizm idaresine göre istek üzerine açılıyor'),
('Angelpark Diersheim, Rheinau', 'BW', 'turizm idaresine göre belge gerekmez (Şubat 2026); işletme sitesi bulunamadı'),
('Waldsieversdorf göletleri (Rinast)', 'BB', 'yalnız Brandenburg turizm sitesinde, tarihsiz; açık olup olmadığı bilinmiyor'),
('Komthurmühle, Planetal-Dahnsdorf', 'BB', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde'),
('Fischzucht Jamlitz', 'BB', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde'),
('Forellenteich Gandow, Lenzen', 'BB', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde'),
('Angelteiche am Stadion, Pritzwalk', 'BB', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde'),
('Teichwirtschaft Stradow', 'BB', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde'),
('Teichwirtschaft Thalberg', 'BB', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde'),
('Peitzer Edelfisch, Peitz', 'BB', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde'),
('Fischerei Altfriedland', 'BB', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde'),
('Fischerei am Kaniswall', 'BB', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde'),
('Wuggelmühle, Friedland', 'BB', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde'),
('Forellenhof Möllendorf, Mansfeld', 'ST', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde'),
('Fischereibetrieb Riedel, Elbe-Parey (doğal su olabilir)', 'ST', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde'),
('Bodetal-Forellenzucht Zordel, Altenbrak', 'ST', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde'),
('Fischereibetrieb Marx, Wüstenjerichow', 'ST', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde'),
('Kernersee, Seeburg (yalnız balık satışı olabilir)', 'ST', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde'),
('Forellenparadies Crüchern', 'ST', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde'),
('Teichwirtschaft Lochow, Möckern', 'ST', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde'),
('Teichwirtschaft Veckenstedt', 'ST', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde'),
('Teichwirtschaft Timmenrode', 'ST', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde'),
('Ahlumer See (doğal su olabilir)', 'ST', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde'),
('Rohrberger See (doğal su olabilir)', 'ST', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde'),
('Fischzucht Brünner, Esslingen', 'BW', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde'),
('Forellenteich Lellwangen', 'BW', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde'),
('Fischteiche Konrad', 'BW', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde'),
('Zachersmühle', 'BW', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde'),
('Forellenzucht Lurz, Nußloch', 'BW', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde'),
('Böllstrichseen, Neulingen', 'BW', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde'),
('Sonne Hüsle', 'BW', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde'),
('Fischzucht Neumühle, Gschwend', 'BW', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde'),
('Kannen, Mosbach', 'BW', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde'),
('Angelanlage Hirnbachtal, Ruppertshofen', 'BW', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde'),
('Angelteiche Probst, Ühlingen', 'BW', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde'),
('Forellenhof Klinglesmühle, Stimpfach', 'BW', 'işletme sitesi okunamadı ya da yok; bilgi yalnız rehberde')]
R=[('Mellenseer Teiche','BB','halka açık av bitmiş (Brandenburg turizm sitesi)'),('Forellenparadies Weinberger, Karpfensee','BW','belge şart; tesis istisnası kesin değil'),
('Angelteiche Kattenstieg','BB','ücretli ama eyalet dernek suyu numarası da var (P08-107): istisna kesin değil, yazılı cevap gerekir'),
('Zielfinger Angelseen','BW','iki büyük göl, tesis değil; belge şart'),('Hirschfeldsee, Oedheim','BW','kamp alanı gölü, belge şart'),
('Bernau (Staubecken der Panke)','BB','dere üstü baraj, dernek suyu'),
('Forellenhof Ittertal','HE','rehberler Baden-Württemberg yazıyor, gölet Hessen\'de (Sensbachtal)')]
R+=[('Angelparadies Plüderhausen','BW','işletme kuralı: belge şart ve eyaletin boy ve dönem kuralları geçerli')]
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
# Sınırlar: OpenStreetMap (ODbL, uygulamada kaynak yazılmalı), uydu görüntüsüyle tek tek bakıldı (1 Oca 2027). Biçim: no:enlem boylam, sonra farklar (1e-5 derece).
C={'winkel':"Manne's Angelteich im Winkel",'werder':'Angelteiche Werdermühle','maert':'Angelteich Märtensmühle','gahrns':'Fischerhof Gahrns','ermst':'Ermstalfischerei Strobel','oetis':'Angelpark Ötisheim','neuem':'Angelpark Neue Mühle','wedd':'Angelpark Weddendorf','pasch':'Forellenhof Paschlewwer','weiss':'Fischerei Weissenfels','oberm':'Forellenteich Obermarchtal','letsch':'Fischhaus Letscher','klenz':'Forellenpark Kleinenztal','kwall':'Forellenanlage Klein Wall','berner':'Fischerhof Berner','zippel':'Fischzucht Zippelsförde','stolpe':'Angelteiche Stolpe'}
NOT={'weiss':'Üç av göletinden hangileri olduğu sitede yazmıyor; yalnız yapay iki gölet çizildi, eski Saale kolları (Altarm) alınmadı.','klenz':'Büyük göl (8.900 m2) av göleti mi doğrulanmadı, alınmadı.','gahrns':'Yandaki havuzların kime ait olduğu bilinmiyor, alınmadı.','letsch':'Kuzeydeki büyük "Fischweiher" alınmadı.','oberm':'Tuna kıyısındaki eski kol alınmadı.','kwall':'Yalnız üç gölet; dere üstündeki geniş su alınmadı.'}
by={o['ad']:o for o in O};k=None
for l in open(D+'/almanya-golet-cizim.txt').read().split('\n'):
  if not l:continue
  if ':' not in l:
    k=by[C[l]];k['sinir']=[]
    if l in NOT:k['sinirNot']=NOT[l]
    continue
  v=list(map(int,l.split(':')[1].split()));la=lo=0;r=[]
  for i in range(0,len(v),2):la+=v[i];lo+=v[i+1];r.append([la/1e5,lo/1e5])
  k['sinir'].append(r)
by['Forellenparadies Weinberger (yalnız Forellensee)']['sinirNot']='İki göletten hangisinin Forellensee olduğu kesinleşmedi; kesinleşene kadar kullanılmaz.'

json.dump({'aciklama':'onayli: işletmesinin kendi sitesinden doğrulandı. sinir null oldukça uygulamada KULLANILMAZ (yaklasik nokta rehberden gelir, sınır değildir). aday: kanıt eksik. alinmaz: gölet kuralı uygulanmaz.','onayli':O,'aday':f(A),'alinmaz':f(R)},open(D+'/almanya-goletler.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(len(O),len(A),len(R))
