# Bekleyen işler ve verilen kararlar

Güncel durum: deneme sürüm 91 yayında (28 Ara 2026); kurallar ve sunucu işlevleri uygulamadan önce yayınlandı (28 işlev, `srv/av` n=3). APK 1.8 Özcan'ın telefonunda kurulu. Sırada: v91 karşılıklı testi (test-notlari.md). Yayındaki sürümü söylemeden önce siteden kontrol et. Biten sürümler için surum-arsivi.md.

## Toplu güncelleme notları (Özcan "güncelle" deyince hepsi tek seferde)
- **v88** (28 Ara, Claude sohbetinden yüklendi): hikaye ve gönderi düzenleme, Hikayene ekle, tek sayfa Keşfet, mesaj istekleri, otomatik takip, yeni kişi profili. Ayrıntı: surum-arsivi.md. Kurallar: `kurallar/firestore.txt` (tam dosya; konsoldakiyle aynı tutulur). Testler: `testler/test_v88.py`, `node testler/test_bildirim.js`, kurallar için `testler/kural_testi.js` (Firestore benzeticisi ister).
- Kalan: bildirimden açılış gecikmesi (APK), hikaye ve gönderide #etiket (ertelendi), video ile birlikte müzik.

## Sürüm 90 kapsamı (Özcan 28 Ara'da "yeni versiyona geçelim" dedi: kodlanır, yayın için ayrıca "yayınla" onayı beklenir)
1. test-notlari.md › "v89 karşılıklı test" › Yapılacaklar'ın hepsi.
2. Aşağıdaki "v89 testinde" kararı: Arkadaş bul'da görünen ad ve tam e-posta ile arama.
3. Balık kartları: Çinekop Latince adı, Barakuda derinliği, hiçbir kartta fotoğraf kaynağı yazmaması.
4. Yeni balık kartı resimleri: `cizim/onayli/` içindekiler `deneme/img/` altına konur ve `local:img/...` ile bağlanır (Levrek, Kefal, Minekop gibi). Hepsi 1000x667, sola bakar, aynı lacivert fon; kesmeden, renk değiştirmeden. Eşleşme: akya=Akya, alabalik=Alabalık (doğal), albakor=Albakor, aynali-sazan=Aynalı sazan, bakalyaro=Bakalyaro, barakuda=Barakuda, barbun=Barbun, cin-sazani=Çin sazanı, cinekop=Çinekop, cipura=Çipura, cizgili-lahoz=Çizgili lahoz - Plaka gridası, dil-baligi=Dil balığı, eskina=Eşkina, fangri=Fangri, firat-turnasi=Fırat turnası, gokkusagi-alabaligi=Gökkuşağı alabalığı, kuzu=Kuzu balığı. iskarmoz=Iskarmoz, iskatarya=İskatarya, iskorpit=İskorpit, isparoz=İsparoz, istavrit=İstavrit, izmarit=İzmarit, kalkan=Kalkan balığı, karagoz=Karagöz, kirlangic=Kırlangıç, kolyoz=Kolyoz, kum-gridasi=Kum gridası, kupez=Kupez, lambuka=Lambuka. Klasörde granyoz.jpg varsa Granyöz. Dil balığının ağzı üstte, gözleri altta görünür: doğru, çevrilmez.
5. HATA: Bluehook Pro uygulamasında "3 günlük Pro denemen bitti" ekranı çıkıyor (Pro açık kalıyor, yalnız uyarı yanlış). `freeEndCheck` ve `freeStart` `bhPlan()`'a bakmıyor; uygulama 'pro' ya da 'free' ise deneme başlatılmaz, "3 gün Pro senin" ve "denemen bitti" yazıları çıkmaz. Test: plan 'pro' + süresi geçmiş `bit_pro`.
- Taslağı henüz gösterilmemiş görünümler (yazı renkleri, Ayarlar'daki e-posta anahtarı) kodlanmadan önce Özcan'a resimle gösterilir.
- Bildirimin telefon çubuğundan kalkması yeni APK ister; kodu hazırlanır, APK ayrıca kurulur.
- Yasal sınırların ülkeye göre çıkması bu sürümde yok (veri hazırlanıyor).
- **Durum (28 Ara):** hepsi kodlandı ve testlerden geçti. Yazı renkleri ve Ayarlar › Gizlilik › "E-posta adresimle bulunabileyim" (`prefs.em`) taslakları onaylandı ve kodlandı. KARAR: anahtar başta kapalı; e-postayla yalnız açanlar bulunur.
- **Yayın sırası:** 1) `kurallar/firestore.txt` (`pub.nk` yalnız sunucu, `prefs.em`), 2) `functions/` (yeni `findMail`; `onPub`, `onPubUpd`, `stClean` değişti), 3) `stClean` bir kez çalışsın (saat başı :17; eski profillerin ad araması dolar), 4) uygulama `main`'e, 5) APK 1.8 (`apk.yml` elle çalıştırılır, telefona kurulur). Yeni dizin gerekmez.
- `findMail` uygulamadan çağrılabilmeli: Cloud Run'da herkese açık çağrı izni olmalı (`firebase deploy` kendisi verir). Giriş ve doğrulanmış e-posta şartını işlev kendisi denetler.
- Firestore kuralı, dizin ya da sunucu işlevi değişirse yayın sırası burada yazılır; konsol işini Claude sohbeti yapar.

## Sürüm 91 (28 Ara): yayında
- KARAR (28 Ara, Özcan): 18 yaş altının profil fotoğrafı yayınlanmaz, harfler kalır; yaş değişince sunucu fotoğrafı açar ya da siler.
- Storage kurallarında `avatars` için izin olmamalı; dosyayı yalnız sunucu yazar, resim adresindeki anahtarla okunur.

## Sıradaki işler
1. **Karşılıklı test (v89 ile)**: v89 maddeleri (surum-arsivi.md), mesaj istekleri ekranı, profil sekmeleri ve takipçi sayıları. İki farklı arkadaş arasında hikaye geçişi için üçüncü hesap gerekir.
2. **Tanışma ekranında ülke/bölge**: şu an sadece Türkiye bölgeleri (Akdeniz, Ege, Marmara, Karadeniz, Göl ve nehirler); global uygulamayla tutarsız. Bölge seçimi dünya geneline göre olacak; ülke kendiliğinden bulunup kaydedilir (konum izni varsa konumdan, yoksa telefonun dil/bölge ayarından), "Ülken X olarak kaydedildi, değiştirmek ister misin?" diye sorulur; değiştirmek isterse listede önce kendi ülkesi çıkar. Önce resim göster.
3. **Sert hava Pro bildirimi**: 7 gün içindeki sert hava için tarihli telefon bildirimi (olay başına bir kez); Bildirimler'de tarihiyle durur, gün geçince silinir; zil sayısı yalnız yeni uyarıda yanar. Bugün kutusu şu an bugün + 3 gün; Pro'da 7 gün. Sunucu bildirimi de uygulamadaki gibi gün gün yazmalı ("Bugün gök gürültülü sağanak, Yarın kuvvetli rüzgâr"); şu an eski cümleyi kullanıyor. Sunucu değişikliği gerekir.
4. **Elle girilen ekipmanın öğrenilmesi (sunucu işi)**: listede olmayan marka/model/varyant elle girilince sunucuya kaydedilir; küfür filtresinden geçer; aynı model (varyantlarıyla) 4'ten fazla farklı kullanıcı tarafından girilince herkesin öneri listesine eklenir; yazım farkları birleştirilir.
5. **Kural denetiminin kalanı** (28 Ara; yeni Firestore kuralları yayında). Özcan "güncelle" deyince:
   - Uygulama yorum yazarken ve silerken gönderideki `lc` alanına yorumun kimliğini de yazar (silme ile sayı düşürme tek işlemde). Herkes yeni sürüme geçince kurallardaki "GEÇİŞ" satırı silinir.
   - Günlük mesaj ve paylaşım sayımı sunucuda yapılır, sonucu `quota/{uid}` kaydına yazılır (`mu` mesaj, `su` paylaşım; kural hazır). Önce sunucunun Pro üyeliği nasıl doğrulayacağı kararlaştırılır.

## Kod uzantıları
Kurulum ve kontrol listesi: uzantilar.md.

## Onay bekleyen küçük fikirler
- Av ekle'de kamış seçilince Av disiplini boşsa kamışın tipi öneri olarak dolabilir.
- Ekipmanlar'da birimler şimdilik metrik (m, g, mm, kg); ayarlardaki birime göre değişmiyor.
- Sıcak koyu temalarda kurumsal mavi düğmeler uyumsuz (bilinçli bırakıldı).

## Ekipman kararları (v82–v84, kalıcı)
- Bölümler: Kamış, Makine, İp, Yem ("-larım" eki yok). Marka/model serbest yazı; yazmaya başlayınca öneri çıkar (dokununca liste açılmaz). Yem listesi hazır gelir, yoksa "Diğer"e elle yazılır.
- Olta seti (kamış + makine + ip): av eklerken seçilince üçü dolar; set ve ekipman seçimi zorunlu değil; Keşfet'te fotoğraf üstünde değil, av raporunun ayrıntılarında görünür. Av ekle'de set tek satır, yanındaki okla ayrıntı küçük pencerede açılır.
- Model veritabanı: Shimano (surf/spin/LRF: 71 kamış, 43 makine, 16 ip), Daiwa (46 kamış, 32 makine, 8 ip), Veret (17 surfcasting kamışı). Başka marka toplanmayacak; kullanıcı girişlerinden öğrenilecek.
- Kamış: Boy cm girilir, "4,20 m" gösterilir; model önerisi boylarıyla çıkar, seçilince boy, atış ağırlığı ve tip (disiplin) otomatik dolar, elle düzeltilebilir. "Atış ağırlığı" aralıkla ("100–225 g"), sadece üst limit verilmişse "en fazla 150 g"; üretici ideal + üst sınır verirse "150 g, en fazla 200 g". Aynı boyda birden fazla atış gramı olan serilerde her varyant ayrı satır ("4,25 m · 150 g"). Aksiyon ve Parça alanları yok.
- Makine: Makine türü ve Dişli oranı yok; model ve boy (35, 45 gibi) kalır; öneride aynı isimli modellerin boy kısmı farklı renkte.
- İp: Kullanım, Dayanım ve Uzunluk yok. Kalanlar: Marka, Model, Tip, İp türü, Kalınlık, PE no.
- Av disiplinleri (tanışma + Av ekle aynı liste, bu sırayla): Surfcasting, Spin, LRF, Jig, Sırtı avı (EN Trolling), Canlı yem (EN Live bait), Yemli dip, Şamandıralı, Sazan avı (EN Carp fishing), Fly fishing (tenkara dahil), Buz avı (EN Ice fishing). Zıpkın, feeder, eging, Kıyıdan/Tekneden yok. Av ekle'de alan boş gelir. Tanışma sorusu: "Tercih ettiğin av disiplinleri nelerdir?"

## Topluluk kararları (kalıcı)
- Arkadaş ekleme ve takip herkese ücretsiz. Mesaj: ücretsizde günde 20 özel mesaj (yorumlar sayılmaz), sınıra gelince "Pro ile sınırsız mesaj"; Pro'da sınırsız.
- Keşfet'te görme engeli yok (bulanıklık ve günlük sınır kalktı). "Avını paylaş" ücretsizde günde 3, Pro'da sınırsız.
- Beğenenler listesi herkese açık (sayıya basınca açılır); fotoğrafa çift dokunuş beğenir. Yorumu sadece gönderi sahibi ve yazan silebilir. Yoruma "Yanıtla" (v85): cevap girintili, bildirim yalnız cevap verilen kişiye.
- "Takip ediliyor" her yerde çerçeveli; dolu mavi sadece "Takip et".
- Engelleme: engellenen kişinin gönderi/hikayesi kaybolur, aramada çıkmaz, arkadaşlık/takip ve mesaj listesi silinir.

## Sonra konuşulacaklar
- Basit ve Pro özellik karşılaştırma tablosu; yukarıdaki topluluk kararları mutlaka tabloya girsin.
- Balık kartı çizimleri (Gemini, kurumsal çizim): liste kesinleşince komutlarıyla tam çizim listesi, toplu üretim kodla (ücretliyse önce tahmin ve onay); kartlarda en sonda Bluehook filigranı (önce levrek/kefal/minekop ile 3-4 örnek; çizimler fisher/cizim/onayli). Resim kopyalama koruması askıda. Özcan hatırlatılmasını istedi.
- Logo: ay çıkarıldı (logo 3 uygulandı); Instagram profilindeki altın şafak aylı logo uygulama simgelerine de uygulanacak.
- Video paylaşımı (tam genişlik dikey, kaydırınca sessiz başlar): Av ekle'de en fazla 30 sn, Cloudflare Stream (ödeme önce konuşulur); müzik için lisanslı kendi kütüphane + doğal ses. Önce taslak ve maliyet onayı.
- Sunucuda ikinci küfür kontrolü ve tekrar edene kısıtlama.
- "Av raporum › Senin analizin" şimdilik yapılmayacak; Pro özellik önerilerinin 6–14. maddeleri seçim bekliyor.
- Yasak bölge sırası: İspanya'nın kalanı ve Fransa hazır (aşağıda), sonra Hırvatistan, Portekiz, Birleşik Krallık, Norveç. Çizim düzeltmeleri gece 03:00'te yapılır.
- KARAR (29 Ara, Özcan): Yasak olup olmadığından ya da sınırından emin olunamayan yer bütün ülkelerde boş bırakılmaz; haritada "Yasak bölge olabilir. Resmî kaynaklardan kontrol edin." notu konur. Bundan sonra eklenen her ülkede de geçerli. Kesin olanlar onay beklenmeden hazırlanır.
- **İspanya'nın kalanı ve Fransa bölgeleri (29 Ara, Claude sohbeti hazırladı; "güncelle" denince kodlanır):** veri `notlar/ispanya-fransa-bolgeler.json`.
  1. `zones` (38 kayıt, 36 bölge) `BINTL.zones` sonuna eklenir; biçim aynı (`rod` yoksa tam yasak, `ho` ada boşlukları). Kimlikler mevcutlarla çakışmıyor, çizimler gerçek kıyıda bitiyor (OpenStreetMap kıyısı).
  2. `en` sözlüğü İngilizce metinlere eklenir (Türkçe metin → İngilizce).
  3. ONAYLANDI (29 Ara, Özcan taslağı gördü): `notes` (28 kayıt, `x:1`) `BINTL.notes` sonuna eklenir. `x:1` notunda şerit "Yasak bölge olabilir." kalın başlığıyla açılır (mevcut "Bu bölgede yerel av yasakları var." yerine), kapatılınca küçük düğme "ⓘ Yasak bölge olabilir" yazar; haritada kesik turuncu daire çizilir (dolgu çok hafif, taralı değil). Yasak alanlar katmanı kapalıysa daire çizilmez. Av kaydını ve paylaşımı engellemez.
  4. Mevcut `x`'siz notlar aynen kalır. Test: nokta içeride/dışarıda, bir bölge ve bir not için TR ve EN şerit, bütün eski bölgeler duruyor.
  - İspanya ve Fransa'nın boy sınırı, günlük adet ve av yasağı dönemleri henüz tamam değil; bu veriyle gelmedi.
- KARAR (28 Ara): Balık kartındaki yasal sınırlar (en küçük boy, günlük adet, av yasağı dönemi, tamamen yasak tür) kullanıcının bulunduğu ülkeye göre çıkar. Şu an `LIMITS` yalnız Türkiye'nin kuralı; Av ekle uyarısı ve paylaşım engeli (`cmBlock`) her ülkede bununla çalışıyor, bu yanlış. Veri ülke koduna göre tutulmalı; kart, Av ekle uyarısı ve paylaşım engeli aynı ülke verisini kullanmalı. Kuralı girilmemiş ülkede Türkiye sınırı gösterilmez, engel çalışmaz. Kartın altındaki "Türkiye'deki kurallara göredir" cümlesi de ülkeye göre değişir. İspanya ve Fransa verisi Claude sohbetinde hazırlanıyor; veri gelmeden kodlanmaz, görünüm önce taslak olarak gösterilir. (Haritadaki yasak bölgeler zaten ülke ülke var.)
- KARAR (28 Ara, v89 testinde): Arkadaş bul araması yalnız kullanıcı adında (`usernames`) arıyor. Şunlarla da bulunsun:
  - Görünen ad ("bluehook" yazınca adı bluehook olan @claude çıksın): `pub` kaydında aranabilir küçük harfli ad alanı gerekir (ad ve soyad ayrı ayrı da bulunsun, Türkçe harfler sadeleşsin); kural ve eski kayıtların doldurulması birlikte yapılır. Kullanıcı adı ve ad sonuçları birleşir, aynı kişi iki kez çıkmaz.
  - E-posta: yalnız adresin tamamı yazılınca o kişi çıkar; yarım adreste öneri olmaz. Adres hiçbir yerde gösterilmez, arama sunucuda yapılır, deneme sayısı sınırlanır. Ayarlar'a "E-posta adresimle bulunabileyim" anahtarı (önce taslak gösterilir).
  - Arama kutusundaki yazı da değişir: "Kullanıcı adı, ad ya da e-posta" (TR ve EN).
- Çinekop kartı: Latince adın yanındaki "(yavru lüfer)" açıklaması kalkacak, yalnız "Pomatomus saltatrix" yazacak (TR ve EN).
- Barakuda kartı, Derinlik satırı: "2–40 m" yerine "1–80 m" yazılacak (TR ve EN).
- KARAR (28 Ara, Özcan): Balık kartlarının hiçbirinde fotoğraf kaynağı yazmayacak (TR ve EN).
- Balık kartı resimleri (Gemini çizimleri): hepsi sola bakar, hepsinde aynı kurumsal lacivert fon. Onaylanan yeni çizimler: Akya, Alabalık (doğal), Albakor, Aynalı sazan, Bakalyaro, Barakuda, Barbun, Çin sazanı, Çinekop, Çipura, Çizgili lahoz, Dil balığı, Eşkina, Fangri, Fırat turnası, Gökkuşağı alabalığı, Kuzu balığı. Dosyalar Claude sohbetinde toplanıyor, topluca eklenecek.
- Balıklar'da ülke filtresi: bulunduğu ülkenin yerel balıkları önce, global balıklar herkese, istenirse tümü.
- Topluluk sunucusu ile: "Bu hafta yakınında öne çıkan türler", yasak bölge avı onay beklemesi, kanca kazanımı (Herkes +10, Arkadaşlar +5, günde ilk 2); kullanıcı adı ikinci değişim 50 kanca, profil fotoğrafı bir kez ücretsiz sonra kanca bedeli.
- Uygulama içine kısa animasyon videoları (iğne bağlama, ip birleştirme, takım yapma); gerekirse Balıklar sekmesi "Rehber" olur. Önce birbirine benzemeyen global düğüm listesi istendi.
- Rusça dil İngilizce tamamlandıktan sonra; zıpkıncılar oltacılar oturduktan sonra.
- Yeni aktivite puanı modeli kararlar tamamlanınca uygulamaya girer (aktivite-puani.md); gelgit saatleri (+37 dk düzeltme) henüz uygulamada değil.
