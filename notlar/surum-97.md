# Sürüm 97: yeni Keşfet, tek ekran Av raporu, "Haber ver" (30 Ara)

**Durum (30 Ara):** KODLANDI, bütün testler geçti. Kural, sunucu, test ve not dosyaları `main`'de; kurallar ve functions'ı Claude sohbeti yayınlayacak. Uygulama (`deneme/`) dalda, Özcan'ın "yayınla" onayı bekleniyor. Dal: `claude/zealous-bohr-z0dr2s`.
**Yayın sırası:** 1) `kurallar/firestore.txt` (yeni `hab`, `msgs` içinde `k:'post'`), 2) `functions/` (yeni `habAlerts` ve `score.js`; değişen `onMsg`, `onUserDel`), 3) uygulama `main`'e. Yeni dizin, Storage kuralı ve APK gerekmez.
Kodlarken alınan kararlar (Özcan görsün):
- Dikey fotoğraf ekranı doldurmak için kenarlardan biraz kırpılır; yatay ve kareye yakın olan kırpılmaz.
- "Konumu gizli tut" ya da "Konumsuz kaydet" ile kaydedilen av, paylaşırken elle bölge seçilse bile saatsiz gider.
- Gizlenen gönderinin konumu sonradan yeniden açılırsa saatler geri gelmez; avın bilgisi yeniden seçilirse gelir.
- Ölçülerinden biri eksik olan avda (eski gönderiler, puansız av) "Haber ver" kutusu çıkmaz.
- Şartlar oluşup haber verilince takip bitmez, 60 gün dolana kadar yeniden haber verir. Hiç oluşmadan dolan için "Takip süresi doldu" bildirimi gider; o da gece gitmez.
- Aynı gün iki farklı avın şartları oluşsa da tek bildirim gider. Son 12 saatte ilk kez oluşan şart için bir bildirim gider.
- Gece ertelenen değil öne alınan bildirim: 23:00-07:30 arasına denk gelen aynı akşam 21:00'de gider; gece içinde ilk kez oluşan şart 07:30'dan sonra.
- Sarı "benzer şartlar" kutusu çıkınca "2 av takip ediliyor" satırı onun yerine geçer; kutuya dokununca takip listesi açılır.
- "Gönder" ile giden gönderi günlük 20 mesaj sınırına sayılır; 18 yaş altı gönderemez ve alamaz (mesaj kuralı).
- Dar ekranda ya da büyük yazıda Av raporu kaydırılmaz, içindekiler küçülür.
Bilinen eksik: Pro bilgisi `hab.pr` içinde telefondan geliyor; ödeme sistemi olmadığı için sunucu doğrulayamıyor. Google Play aboneliği gelince sunucu doğrulayacak (magaza-oncesi.md).
**Bu sürümde YOK:** yeni balık kartları, yeni balık resimleri ve ülkeye göre balık listesi. Resimler onaylanınca hepsi birlikte sürüm 98'de gelecek (bkz. madde 8).
**Kural:** taslaklar bağlayıcı. Taslakta olmayan ekranlar değişmez. Yeni yazıların İngilizcesi de eklenir.

## 1. Keşfet (taslak: `kesfet-gizlenen-hikaye-taslak.png`, ONAYLI; `kesfet-diger-haller-taslak.png`, ONAYLI: "bu halde görelim, gerekirse yeni sürümde düzeltiriz")
1. [x] Her kaydırmada tek gönderi (bugünkü yapışma kalır), fotoğraf tam ekran, alt menü koyu. Bilgi kutuları fotoğrafın üstünde.
2. [x] İlk açılışta üstte yalnız "Keşfet", "+" (Avını paylaş), zil, mesaj ve hikayeler. Aşağı kaydırınca hepsi kaybolur, av tam ekran kalır. Yukarı kaydırınca (önceki gönderiye geçerken) kendiliğinden geri açılır.
3. [x] Altta solda: profil resmi, ad, unvan, süre; altında TEK küçük satır "Minekop · 57 cm · 4,2 kg" (ad kalın). Balık adının yanında ya da üstünde ayrı balık çizimi YOK.
4. [x] SAĞ ÜSTTE yan yana, aynı boyda (40 px) ve aynı hizada: "Av raporu" düğmesi + aktivite puanı halkası. Halkada YALNIZ SAYI, "Aktivite puanı" yazısı yok (ekran okuyucu için etiket kalır). Hikayeler açıkken ikisi hikayelerin hemen altına iner. Halkanın rengi uygulamanın puan rengiyle aynı (`col()`).
5. [x] En altta tek çubuk: beğeni, yorum, gönder, beğenenlerin resimleri + "12 beğeni", "⋯".
6. [x] Yatay fotoğraf kırpılmaz; boş kalan yer aynı fotoğrafın bulanığıyla dolar. Kullanıcının seçtiği arka plan (`pbg`) varsa o kullanılır.
7. [x] Rüzgâr ve hava değeri Keşfet'te yazılmaz (yalnız Av raporunda).
8. [x] Kaybolmaması gerekenler (yerleri `kesfet-diger-haller-taslak.png`): "+ Takip et" / "Mesaj yaz" adın yanında; konum küçük satırda (tam konumsa dokununca yol tarifi); not tek satır, dokununca açılır; etiketlenen kişiler notun altında; "Sadece arkadaşlar" işareti; "Hikayene ekle" "⋯" menüsünde; yem yalnız raporda.
9. [x] Fotoğrafsız avda bizim balık çizimimiz; mera paylaşımında mera adı ortada, puan ve rapor yok; balıksız gönderide puan ve rapor yok; boş akış, yükleniyor ve "Örnek paylaşımlar" hâlleri de çalışır.
10. [x] "Gönder": arkadaş listesi açılır, gönderi mesaj olarak gider; mesajda küçük resim + balık adı, dokununca gönderi açılır. Bugünkü mesaj kuralı yalnız `k:'mera'` kabul ediyor; `k:'post'` + gönderi kimliği için kural değişir. Sadece arkadaşlara açık gönderi, onu göremeyecek kişiye gönderilemez. Gönderi silinmişse "Bu paylaşım kaldırılmış".
11. [x] Profildeki tek gönderi görünümü (`pvOpen`) aynı kartı kullanıyor; bozulmadığı test edilir.
12. [x] Koyu ve açık tema, 320-430 px genişlik, yazısı büyütülmüş telefon, çentikli ekran.

## 2. Av raporu (taslak: `av-raporu-tek-ekran-taslak.png`, ONAYLI)
1. [x] Alttan açılan pencere kalır, İÇİNDE KAYDIRMA YOK; her şey tek ekranda. 360x640'ta takım dolu iken de sığar; daha dar ekranda yazılar kısalır ("Doğuş", "Batış"), ekipman tek satırda kesilir.
2. [x] Üstte "Minekop · 57 cm" (KİLO YAZMAZ), altında paylaşan · bölge. "2 sa önce paylaşıldı" ve "AV RAPORU" yazısı kalkar.
3. [x] Puan kutusu: puan, "Çok hareketli", "O saatteki aktivite puanı"; sağında avın saati ve tarihi.
4. [x] 3'lü iki sıra: Basınç (ok + gidiş), Rüzgâr (yön), Dalga, Su sıcaklığı, Hava, Ay evresi. Olmayan değer (tatlı suda dalga gibi) boş kutu bırakmaz.
5. [x] Gün doğumu ve gün batımı; altında "Solunar saat": av Majör ya da Minör içindeyse "Minör 11:48–12:48", değilse "Pasif 07:15–11:48" (iki dönem arası; gece yarısını aşarsa önceki ya da sonraki günle). Majör ±60 dk, Minör ±30 dk. "Denk geldi / gelmedi" yazılmaz.
6. [x] KARAR (Özcan, 30 Ara; önceki kararın yerine): konumu gizli avda gün doğumu, gün batımı ve solunar saatler yazılmaz, çünkü bu saatlerden yaklaşık bölge bulunabilir. Raporda yalnız "Majör", "Minör" ya da "Pasif" yazar, saat aralığı yazmaz. Saatler paylaşılan kaydın içine de hiç yazılmaz (`cxPub`, `cxHide`); paylaşılmış avın konumu sonradan gizlenirse kayıttan da silinir (`poSave`). Kullanıcı kendi av kaydında saatleri görmeye devam eder. KARAR (Özcan, 30 Ara): konumu açık avda elle "Başka bölge" yazılınca da aynısı geçerli; "Sadece bölge" ve "Tam konum"da saatler yazılır.
7. [x] Yem, disiplin, ekipman altta.
8. [x] En altta: "Meranda benzer şartlar oluşunca haber almak ister misin?" + düğme:
   - Pro olmayan: SARI, kilitli "Pro" → Pro tanıtımı.
   - Pro: MAVİ "Haber ver" → basınca SARI "✓ Haber verilecek" → tekrar basınca yine MAVİ "Haber ver". Pro alınınca hemen değişir.
   - Eski "Bu şartlar senin meranda ne zaman tekrar oluşacak?" bölümü ve `cmNext` kalkar.
9. [x] HATA: `fillCx`, konumsuz kaydedilen avda kullanıcının O ANKİ yerinin havasını yazıyor. Şartlar av kaydedilirken formdaki yerden alınır; konum yine saklanmaz.

## 3. "Haber ver" bildirimi
1. [x] Kontrol SUNUCUDA (`functions`, saat başı; hava uyarısındaki düzen gibi), uygulama kapalıyken de gider. Kullanıcının kayıtlı (⭐) BÜTÜN meralarına bakılır, mera seçtirilmez.
2. [x] BENZERLİK: HEPSİ tutmalı, biri eksikse bildirim yok:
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
3. [x] Puan sunucuda da uygulamadaki `hourScore` ile AYNI çıkmalı: aynı girdilerle ikisini karşılaştıran test yazılır. Hava kaynağı da aynı.
4. [x] İki bildirim: 1 gün önce ve 12 saat önce. İkincisinden önce yeniden bakılır, şartlar bozulduysa gitmez.
5. [x] Gece kuralı (Özcan onayladı): bildirim saati 23:00-07:30 arasına denk gelirse aynı akşam 21:00'de gider (kullanıcının yerel saati). YALNIZ bu bildirim için; mesaj, beğeni, yorum, takip ve sert hava bildirimleri her saatte bugünkü gibi gider.
6. [x] Aynı gün birden çok merada oluşursa TEK bildirim: "Yarın 2 meranda benzer şartlar var". Tek merada: "Mendirek ucu: yarın 06:00–09:00 benzer şartlar bekleniyor".
7. [x] Dokununca: tek mera → o meranın tahmini, o saat seçili. Birden çok → Meralarım.
8. [x] Meralarım'da işaret (taslak `mera-isaret-taslak.png`, ÖRNEK 2 ONAYLI): üstte "Yarın 2 meranda benzer şartlar var" + hangi avdan geldiği; o meralar en üstte, kartta sarı saat etiketi. Saat geçince kendiliğinden kalkar.
9. [x] Karşılaştırma (taslak `haber-ver-taslak.png` 1, ONAYLI): meranın tahmini penceresinin üstünde "Yarın 06:00–09:00 benzer şartlar" + hangi avdan geldiği + Avda / Yarın sütunları (rüzgâr, dalga, su, basınç, aktivite puanı; tatlı suda hava sıcaklığı). Altındaki bugünkü tahmin aynen kalır.
10. [x] Takip listesi (taslak `haber-ver-taslak.png` 2 ve 3, ONAYLI): Meralarım'ın üstünde "2 av takip ediliyor ›"; dokununca "Takip ettiğin avlar" penceresi, kalan gün ve "Kaldır". Bekleyen yoksa satır çıkmaz. En çok 5 av bekler; altıncıda "En çok 5 av bekleyebilir" denir ve listeden biri kaldırılabilir. 60 GÜNDE oluşmazsa kapanır ve haber verilir. Beklerken: "Takip ediliyor, şartlar henüz oluşmadı".
11. [x] Merası yoksa: "Önce bir mera kaydet" → harita açılır.
12. [x] Pro biterse bekleyenler durur, yeniden Pro olunca sürer. Paylaşan gönderiyi silse de bekleme sürer (şartlar kaydın içinde). Hesap silinince hepsi silinir. Telefon bildirimi kapalıysa basınca izin istenir.
13. [x] Kayıt kullanıcının kendi hesabında durur, başkası okuyamaz; kural + kural testi. Hava istekleri meraları toplu sorar, aynı yer bir kez istenir.

**Deneme sonucu (30 Ara, geçmiş gerçek hava, 4 kıyı x 237 av):** bu sınırlarla 60 günde avların yaklaşık %38'i en az bir kez eşleşiyor. Az ama isabetli bildirim Özcan'ın tercihi; sınırlar kendiliğinden gevşetilmez.

## 4. Meralarım (taslak: `mera-pencere-taslak.png`, ONAYLI)
1. [x] Mera kartında adın altında TEK satır: "**3 balık** · 12 Kas – 30 Ara 2026 · en büyük **48 cm**". Tür tür döküm ve "son av" kalkar. Tek gün varsa tek tarih; yıllar farklıysa ikisi de yazılır; boy girilmemişse "en büyük" yazılmaz; av yoksa bugünkü "Henüz bu merada av kaydın yok".
2. [x] Karta dokununca (düğmeler hariç) alttan pencere: her av ayrı satır, en yeni üstte; balık resmimiz, ad, boy, kilo, tarih ve saat, o anki puan. Aynı gün tutulanlar da ayrı satır. Satıra dokununca o avın raporu. Liste uzunsa pencere içinde kayar. Avı olmayan merada pencere açılmaz.
3. [x] Kart ve pencere klavye/ekran okuyucuyla da açılır; geri tuşu pencereyi kapatır.
4. [x] Mera adı YALNIZ bir balık adı olamaz (taslak: `mera-adi-taslak.png`, ONAYLI): kutunun altında uyarı: "**“Barakuda” bir balık adı.** Avlarınla karışmasın diye yanına bir kelime ekler misin?" Hazır öneri düğmesi YOK. Uyarı varken Kaydet soluk ve çalışmaz; kelime eklenince uyarı kalkar.
   - Balık adları ve öteki adları (`ALIAS`), Türkçe ve İngilizce; büyük-küçük harf, baştaki/sondaki boşluk ve noktalama fark etmez. "Barakuda koyu", "Kalkan iskelesi" serbest.
   - Av ekle, haritadan mera kaydetme ve ad düzenleme. Eski meralar değişmez; yalnız adı düzenlenip kaydedilirken sorulur.

## 5. Balık adı kutuları (Av ekle, Balıklar)
1. [x] "mez" yazınca kutuda adın kalanı mavi tamamlanıyor; kullanıcı kutudaki bu YAZIYA dokununca o balık seçilir ve Av ekle'de boy kutusuna geçilir (Balıklar'da kart açılır). Tamamlanmış yazı yokken dokunma yalnız imleci koyar.
2. [x] Adı sonuna kadar yazınca kendiliğinden seçilme ve öneri satırına dokunma bugünkü gibi KALIR.

3. [x] "Seç" listesi (taslak: `balik-liste-taslak.png`, ONAYLI): telefonun tam ekran seçicisi yerine "Seç" kutusunun hemen altında açılan küçük liste (ekranın yarısını geçmez), içinde kayar. Satırda balık resmi (66x44, BELİRGİN) + ad (16 px, kalın, NET; soluk ya da üstü gölgeli satır yok). Boş yere dokununca ve geri tuşuyla kapanır. Tümü / Deniz / Tatlı su süzgecine uyar, seçili balık görünür yerde açılır. Klavye ve ekran okuyucuyla kullanılır. Resimler görünür oldukça yüklenir. Av ekle'deki balık listesi de aynı olur ("Diğer" satırı resimsiz kalır).
4. [x] Balık bilgi kartı DEĞİŞMEZ; yalnız zehir uyarısı (madde 7) ve su etiketi (madde 9) eklenir.
5. [x] Listenin satırlarında YALNIZ resim ve ad olur; adın altında açıklama, işaret ya da su türü YAZMAZ (`tatli-tuzlu-taslak.png`, 4. ekran).
6. [x] Ortak ad (`ALIAS`) ekleri, bugünkü kartlar için:
   - Kum gridası: "ak lagos", "ak lahoz", "beyaz lagos", "beyaz grida" ("beyaz lahoz" zaten var). Bu adlar sonuna kadar yazılınca doğrudan Kum gridası seçilir.
   - Çizgili lahoz - Plaka gridası: "lagos". Böylece yalnız "lagos" yazınca Kum gridası ve Çizgili lahoz birlikte listelenir, kendiliğinden seçilmez.
   - İstavrit: "eşek istavriti".

## 6. Bu sürümde ayrıca
- [x] İngilizcede mera adı çevrilmesin ("Barakuda" adlı mera "Yellowmouth barracuda" oluyor): kullanıcının yazdığı ad hiçbir yerde çevrilmez. (Özcan onayladı.)
- [x] `testler/test_v97.py` + eski testlerin hepsi. Kural ve sunucu işlevi değişir: yayın sırası kural → işlev → uygulama; Özcan'ın yapacağı adımlar ayrıca yazılır.

## 7. Zehir uyarısı (taslak: `zehir-uyarisi-taslak.png`, ONAYLI)
1. Balık kartında ad ve Latince adın hemen altında yalnız BAŞLIK satırı görünür (üçgen ünlem, ad, sağda ▾). Dokununca altında açıklama ve ilk yardım açılır, tekrar dokununca kapanır. Kart her açılışta kapalı gelir. Dokunma alanı en az 44 px, `aria-expanded` doğru.
2. KIRMIZI "Dikenleri zehirli": İskorpit, Lipsöz. Bu iki kartın "İpucu" metnindeki zehir cümlesi (Türkçe ve İngilizce) silinir, ipucunun kalanı durur.
   - Açıklama: "Sırt yüzgecindeki dikenler zehirlidir. Ölü balık da sokabilir. Çıplak elle tutma; iğneyi penseyle çıkar."
   - Ara başlık: "Batarsa ne yapmalı?"
     1) "Yarayı temizle, görünen dikeni çıkar."
     2) "Batan yeri, haşlamayacak sıcaklıkta suya sok (en fazla 45 °C), 30–90 dakika tut. Suyu önce başka biri denesin."
     3) "Yarayı kesme, emme; amonyak ya da idrar dökme."
     4) "Nefes darlığı, yüzde şişme, bayılma ya da göğüs ağrısı olursa hemen acil servisi ara (Türkiye’de 112)."
     5) "Ağrı geçmezse ya da yara kötüleşirse doktora git."
3. SARI "Yumurtası yenmez": Maya, Fırat turnası. Açıklama: "Bu balığın akrabalarında yumurta (havyar) kusma ve ishal yapıyor. Temizlerken yumurtasını ayır ve at." İlk yardım bölümü yok.
4. SARI "Nadiren zehirleyebilir": Sarpa. Açıklama: "Çok nadir de olsa yiyende halüsinasyon görülmüştür. İç organlarını ve başını yeme." İlk yardım bölümü yok.
5. Kırmızı metin açık temada #C0271D; koyu temalarda okunur bir kırmızı kullanılsın. Bütün metinlerin İngilizcesi eklenir.
6. Uyarılar tek bir veri tablosundan gelsin (tür → renk, başlık, metin); sürüm 98'de yeni türler (Trakonya, Sokar, Vatoz, balon balıkları vb.) bu tabloya eklenecek. Bu sürümde yalnız yukarıdaki beş kart.

## 8. Balık listesi ülkeye göre (taslak: `balik-ulke-taslak.png`, ONAYLI) — BU SÜRÜMDE KODLANMAZ, sürüm 98
Bugünkü 68 kartın hepsi Türkiye'de de bulunduğu için düğme şimdi bir şey değiştirmez; yeni kartlar ve tür → ülke tablosuyla birlikte gelecek. "Seç" listesi (madde 5.3) sonradan başlık ve alt düğme eklenebilecek biçimde yazılsın.
1. "Seç" listesinin (madde 5.3) başında "Türkiye suları", altında hep duran "Tüm dünyayı göster" düğmesi. Basınca başlık "Tüm dünya", düğme "Yalnız Türkiye suları". Her ülkede ülkenin kendi adıyla ("Fransa suları", "Yalnız Fransa suları").
2. Ülke: uygulamada seçili konumun ülkesi; konum yoksa telefonun bölge ayarı. Ülke değişince liste değişir. Tür listesi olmayan ülkede "Tüm dünya" açık gelir.
3. Arama süzülmez: listede olmayan tür de adıyla bulunur; o ülkede yasaksa altında kırmızı "Türkiye’de avı yasak".
4. Tümü / Deniz / Tatlı su süzgeçleri aynen çalışır. Av ekle'deki balık listesi de aynı düzende.
5. Tür → ülke tablosu ayrıca verilecek.

## 9. Tuzlu su / tatlı su etiketi (taslak: `tatli-tuzlu-taslak.png`, ONAYLI)
1. [x] Bugün yalnız tatlı su balıklarında duran "Tatlı su" etiketi (`.fwt`) HER kartta, aynı yerde ve aynı renkte olur; solunda küçük çizgi simge:
   - dalga simgesi + "Tuzlu su"
   - damla simgesi + "Tatlı su"
   - iki simge + "Tuzlu ve tatlı su"
2. [x] "Tuzlu ve tatlı su" olanlar (ayrı liste, `BOTH`): Levrek, Kefal, Karadeniz alabalığı. `FRESH` listesindekiler "Tatlı su", geri kalanlar "Tuzlu su".
3. [x] `BOTH` türleri hem "Deniz" hem "Tatlı su" süzgecinde çıkar (Balıklar ve Av ekle'deki liste). Yasal sınır, aktivite puanı ve öteki hesaplarda bugünkü gibi deniz balığı sayılırlar; yalnız süzgeç ve etiket değişir.
4. [x] Etiket yalnız kartın içinde. "Seç" listesinde ve önerilerde yazmaz.
5. [x] İngilizcesi: "Saltwater", "Freshwater", "Salt and freshwater". Koyu ve açık tema.
