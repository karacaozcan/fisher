# Sürüm 97: yeni Keşfet, tek ekran Av raporu, "Haber ver" (30 Ara)

**Durum:** kapsam tamam, bütün taslaklar ONAYLI; kodlanmadı. Özcan "sürüm 97'yi kodla" deyince başlanır; yayın için ayrıca "yayınla" beklenir. 96 yayında; telefon testi 30 Ara'da geçti (Haritada göster ve geri dönüş, balık adının kendiliğinden seçilmesi, yakın mera kartı, meraya ekleme, ayrı mera, en yeni üstte, Kılıç resmi).
**Kural:** taslaklar bağlayıcı. Taslakta olmayan ekranlar değişmez. Yeni yazıların İngilizcesi de eklenir.

## 1. Keşfet (taslak: `kesfet-gizlenen-hikaye-taslak.png`, ONAYLI; `kesfet-diger-haller-taslak.png`, ONAYLI: "bu halde görelim, gerekirse yeni sürümde düzeltiriz")
1. [ ] Her kaydırmada tek gönderi (bugünkü yapışma kalır), fotoğraf tam ekran, alt menü koyu. Bilgi kutuları fotoğrafın üstünde.
2. [ ] İlk açılışta üstte yalnız "Keşfet", "+" (Avını paylaş), zil, mesaj ve hikayeler. Aşağı kaydırınca hepsi kaybolur, av tam ekran kalır. Yukarı kaydırınca (önceki gönderiye geçerken) kendiliğinden geri açılır.
3. [ ] Altta solda: profil resmi, ad, unvan, süre; altında TEK küçük satır "Minekop · 57 cm · 4,2 kg" (ad kalın). Balık adının yanında ya da üstünde ayrı balık çizimi YOK.
4. [ ] SAĞ ÜSTTE yan yana, aynı boyda (40 px) ve aynı hizada: "Av raporu" düğmesi + aktivite puanı halkası. Halkada YALNIZ SAYI, "Aktivite puanı" yazısı yok (ekran okuyucu için etiket kalır). Hikayeler açıkken ikisi hikayelerin hemen altına iner. Halkanın rengi uygulamanın puan rengiyle aynı (`col()`).
5. [ ] En altta tek çubuk: beğeni, yorum, gönder, beğenenlerin resimleri + "12 beğeni", "⋯".
6. [ ] Yatay fotoğraf kırpılmaz; boş kalan yer aynı fotoğrafın bulanığıyla dolar. Kullanıcının seçtiği arka plan (`pbg`) varsa o kullanılır.
7. [ ] Rüzgâr ve hava değeri Keşfet'te yazılmaz (yalnız Av raporunda).
8. [ ] Kaybolmaması gerekenler (yerleri `kesfet-diger-haller-taslak.png`): "+ Takip et" / "Mesaj yaz" adın yanında; konum küçük satırda (tam konumsa dokununca yol tarifi); not tek satır, dokununca açılır; etiketlenen kişiler notun altında; "Sadece arkadaşlar" işareti; "Hikayene ekle" "⋯" menüsünde; yem yalnız raporda.
9. [ ] Fotoğrafsız avda bizim balık çizimimiz; mera paylaşımında mera adı ortada, puan ve rapor yok; balıksız gönderide puan ve rapor yok; boş akış, yükleniyor ve "Örnek paylaşımlar" hâlleri de çalışır.
10. [ ] "Gönder": arkadaş listesi açılır, gönderi mesaj olarak gider; mesajda küçük resim + balık adı, dokununca gönderi açılır. Bugünkü mesaj kuralı yalnız `k:'mera'` kabul ediyor; `k:'post'` + gönderi kimliği için kural değişir. Sadece arkadaşlara açık gönderi, onu göremeyecek kişiye gönderilemez. Gönderi silinmişse "Bu paylaşım kaldırılmış".
11. [ ] Profildeki tek gönderi görünümü (`pvOpen`) aynı kartı kullanıyor; bozulmadığı test edilir.
12. [ ] Koyu ve açık tema, 320-430 px genişlik, yazısı büyütülmüş telefon, çentikli ekran.

## 2. Av raporu (taslak: `av-raporu-tek-ekran-taslak.png`, ONAYLI)
1. [ ] Alttan açılan pencere kalır, İÇİNDE KAYDIRMA YOK; her şey tek ekranda. 360x640'ta takım dolu iken de sığar; daha dar ekranda yazılar kısalır ("Doğuş", "Batış"), ekipman tek satırda kesilir.
2. [ ] Üstte "Minekop · 57 cm" (KİLO YAZMAZ), altında paylaşan · bölge. "2 sa önce paylaşıldı" ve "AV RAPORU" yazısı kalkar.
3. [ ] Puan kutusu: puan, "Çok hareketli", "O saatteki aktivite puanı"; sağında avın saati ve tarihi.
4. [ ] 3'lü iki sıra: Basınç (ok + gidiş), Rüzgâr (yön), Dalga, Su sıcaklığı, Hava, Ay evresi. Olmayan değer (tatlı suda dalga gibi) boş kutu bırakmaz.
5. [ ] Gün doğumu ve gün batımı; altında "Solunar saat": av Majör ya da Minör içindeyse "Minör 11:48–12:48", değilse "Pasif 07:15–11:48" (iki dönem arası; gece yarısını aşarsa önceki ya da sonraki günle). Majör ±60 dk, Minör ±30 dk. "Denk geldi / gelmedi" yazılmaz.
6. [ ] Konumu gizli avda da bu saatler yazılır (Özcan'ın kararı).
7. [ ] Yem, disiplin, ekipman altta.
8. [ ] En altta: "Meranda benzer şartlar oluşunca haber almak ister misin?" + düğme:
   - Pro olmayan: SARI, kilitli "Pro" → Pro tanıtımı.
   - Pro: MAVİ "Haber ver" → basınca SARI "✓ Haber verilecek" → tekrar basınca yine MAVİ "Haber ver". Pro alınınca hemen değişir.
   - Eski "Bu şartlar senin meranda ne zaman tekrar oluşacak?" bölümü ve `cmNext` kalkar.
9. [ ] HATA: `fillCx`, konumsuz kaydedilen avda kullanıcının O ANKİ yerinin havasını yazıyor. Şartlar av kaydedilirken formdaki yerden alınır; konum yine saklanmaz.

## 3. "Haber ver" bildirimi
1. [ ] Kontrol SUNUCUDA (`functions`, saat başı; hava uyarısındaki düzen gibi), uygulama kapalıyken de gider. Kullanıcının kayıtlı (⭐) BÜTÜN meralarına bakılır, mera seçtirilmez.
2. [ ] BENZERLİK: HEPSİ tutmalı, biri eksikse bildirim yok:
   | Ölçü | En çok fark |
   |---|---|
   | Rüzgâr | 3 km/s |
   | Dalga (deniz) | 20 cm |
   | Deniz suyu (deniz) | 2 °C |
   | Hava sıcaklığı (yalnız tatlı su; dalga ve su yerine) | 2 °C |
   | Basınç | 2 hPa, 3 saatlik gidiş yönü AYNI (düşüyor / sabit / yükseliyor; sınır 0,5) |
   | Ay | 3 gün; büyüyen ve küçülen aynı görünüm bir sayılır (ilk dördün = son dördün) |
   | Saat (meranın yerel saati) | 1 saat |
   | Aktivite puanı | 10 |
   Deniz avı yalnız deniz meralarıyla, tatlı su avı yalnız tatlı su meralarıyla karşılaştırılır.
3. [ ] Puan sunucuda da uygulamadaki `hourScore` ile AYNI çıkmalı: aynı girdilerle ikisini karşılaştıran test yazılır. Hava kaynağı da aynı.
4. [ ] İki bildirim: 1 gün önce ve 12 saat önce. İkincisinden önce yeniden bakılır, şartlar bozulduysa gitmez.
5. [ ] Gece kuralı (Özcan onayladı): bildirim saati 23:00-07:30 arasına denk gelirse aynı akşam 21:00'de gider (kullanıcının yerel saati). YALNIZ bu bildirim için; mesaj, beğeni, yorum, takip ve sert hava bildirimleri her saatte bugünkü gibi gider.
6. [ ] Aynı gün birden çok merada oluşursa TEK bildirim: "Yarın 2 meranda benzer şartlar var". Tek merada: "Mendirek ucu: yarın 06:00–09:00 benzer şartlar bekleniyor".
7. [ ] Dokununca: tek mera → o meranın tahmini, o saat seçili. Birden çok → Meralarım.
8. [ ] Meralarım'da işaret (taslak `mera-isaret-taslak.png`, ÖRNEK 2 ONAYLI): üstte "Yarın 2 meranda benzer şartlar var" + hangi avdan geldiği; o meralar en üstte, kartta sarı saat etiketi. Saat geçince kendiliğinden kalkar.
9. [ ] Karşılaştırma (taslak `haber-ver-taslak.png` 1, ONAYLI): meranın tahmini penceresinin üstünde "Yarın 06:00–09:00 benzer şartlar" + hangi avdan geldiği + Avda / Yarın sütunları (rüzgâr, dalga, su, basınç, aktivite puanı; tatlı suda hava sıcaklığı). Altındaki bugünkü tahmin aynen kalır.
10. [ ] Takip listesi (taslak `haber-ver-taslak.png` 2 ve 3, ONAYLI): Meralarım'ın üstünde "2 av takip ediliyor ›"; dokununca "Takip ettiğin avlar" penceresi, kalan gün ve "Kaldır". Bekleyen yoksa satır çıkmaz. En çok 5 av bekler; altıncıda "En çok 5 av bekleyebilir" denir ve listeden biri kaldırılabilir. 60 GÜNDE oluşmazsa kapanır ve haber verilir. Beklerken: "Takip ediliyor, şartlar henüz oluşmadı".
11. [ ] Merası yoksa: "Önce bir mera kaydet" → harita açılır.
12. [ ] Pro biterse bekleyenler durur, yeniden Pro olunca sürer. Paylaşan gönderiyi silse de bekleme sürer (şartlar kaydın içinde). Hesap silinince hepsi silinir. Telefon bildirimi kapalıysa basınca izin istenir.
13. [ ] Kayıt kullanıcının kendi hesabında durur, başkası okuyamaz; kural + kural testi. Hava istekleri meraları toplu sorar, aynı yer bir kez istenir.

**Deneme sonucu (30 Ara, geçmiş gerçek hava, 4 kıyı x 237 av):** bu sınırlarla 60 günde avların yaklaşık %38'i en az bir kez eşleşiyor. Az ama isabetli bildirim Özcan'ın tercihi; sınırlar kendiliğinden gevşetilmez.

## 4. Meralarım (taslak: `mera-pencere-taslak.png`, ONAYLI)
1. [ ] Mera kartında adın altında TEK satır: "**3 balık** · 12 Kas – 30 Ara 2026 · en büyük **48 cm**". Tür tür döküm ve "son av" kalkar. Tek gün varsa tek tarih; yıllar farklıysa ikisi de yazılır; boy girilmemişse "en büyük" yazılmaz; av yoksa bugünkü "Henüz bu merada av kaydın yok".
2. [ ] Karta dokununca (düğmeler hariç) alttan pencere: her av ayrı satır, en yeni üstte; balık resmimiz, ad, boy, kilo, tarih ve saat, o anki puan. Aynı gün tutulanlar da ayrı satır. Satıra dokununca o avın raporu. Liste uzunsa pencere içinde kayar. Avı olmayan merada pencere açılmaz.
3. [ ] Kart ve pencere klavye/ekran okuyucuyla da açılır; geri tuşu pencereyi kapatır.

## 5. Balık adı kutuları (Av ekle, Balıklar)
1. [ ] "mez" yazınca kutuda adın kalanı mavi tamamlanıyor; kullanıcı kutudaki bu YAZIYA dokununca o balık seçilir ve Av ekle'de boy kutusuna geçilir (Balıklar'da kart açılır). Tamamlanmış yazı yokken dokunma yalnız imleci koyar.
2. [ ] Adı sonuna kadar yazınca kendiliğinden seçilme ve öneri satırına dokunma bugünkü gibi KALIR.

3. [ ] "Seç" listesi (taslak: `balik-liste-taslak.png`, ONAYLI): telefonun tam ekran seçicisi yerine "Seç" kutusunun hemen altında açılan küçük liste (ekranın yarısını geçmez), içinde kayar. Satırda balık resmi (66x44, BELİRGİN) + ad (16 px, kalın, NET; soluk ya da üstü gölgeli satır yok). Boş yere dokununca ve geri tuşuyla kapanır. Tümü / Deniz / Tatlı su süzgecine uyar, seçili balık görünür yerde açılır. Klavye ve ekran okuyucuyla kullanılır. Resimler görünür oldukça yüklenir. Av ekle'deki balık listesi de aynı olur ("Diğer" satırı resimsiz kalır).
4. [ ] Balık bilgi kartının kendisi DEĞİŞMEZ.

## 6. Bu sürümde ayrıca
- [ ] İngilizcede mera adı çevrilmesin ("Barakuda" adlı mera "Yellowmouth barracuda" oluyor): kullanıcının yazdığı ad hiçbir yerde çevrilmez. (Özcan onayladı.)
- [ ] `testler/test_v97.py` + eski testlerin hepsi. Kural ve sunucu işlevi değişir: yayın sırası kural → işlev → uygulama; Özcan'ın yapacağı adımlar ayrıca yazılır.
