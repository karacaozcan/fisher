# Bekleyen işler ve verilen kararlar

Güncel durum: deneme sürüm 96 yayında (30 Ara 2026); kural, sunucu işlevi ve APK gerekmedi. APK 1.8 Özcan'ın telefonunda kurulu. v92 telefon testi büyük ölçüde geçti (test-notlari.md). v93 testinin çoğu geçti; v94 ve v95 telefon testleri geçti (30 Ara); sırada v96 telefon testi (test-notlari.md). Yayındaki sürümü söylemeden önce siteden kontrol et. Biten sürümler için surum-arsivi.md.

## Sürüm 97 (30 Ara)
**Durum:** kodlandı; kural ve sunucu dosyaları `main`'de, yayınlanmayı bekliyor; uygulama yayın onayı bekliyor. Kapsam, kararlar ve yayın sırası: surum-97.md.

## Toplu güncelleme notları (Özcan "güncelle" deyince hepsi tek seferde)
- **v88** (28 Ara, Claude sohbetinden yüklendi): hikaye ve gönderi düzenleme, Hikayene ekle, tek sayfa Keşfet, mesaj istekleri, otomatik takip, yeni kişi profili. Ayrıntı: surum-arsivi.md. Kurallar: `kurallar/firestore.txt` (tam dosya; konsoldakiyle aynı tutulur). Testler: `testler/test_v88.py`, `node testler/test_bildirim.js`, kurallar için `testler/kural_testi.js` (Firestore benzeticisi ister).
- Kalan: bildirimden açılış gecikmesi (APK), hikaye ve gönderide #etiket (ertelendi), video ile birlikte müzik.

## Sürüm 96 (30 Ara, v95 telefon testinden sonra)
**Durum (30 Ara):** YAYINDA. Yalnız uygulama değişti: kural, sunucu işlevi ve APK gerekmez.
Kodlarken alınan kararlar (Özcan görsün):
- "Yalnız o balık eşleşiyorsa" kuralı yüzünden Kefal (İnci kefali), Barbun (Tekir'in "kaya barbunu" adı) ve Karagöz (İstavrit'in "karagöz istavrit" adı) yazınca kendiliğinden seçilmez, öneriler açık kalır.
- "kılıç", "kalkan", "dil" gibi yarım adlarda "balığı" yazılana kadar beklenir.
- Av ekle'de ad seçildikten sonra yazılan harfler ("mezgit balığı"nın "balığı"sı) boy kutusuna düşmez.
- Avdan oluşan yerin sorusunda başlık simgesi ⭐ yerine 📍. Haritadan mera kaydederken de adsız yere bakılır; metin ve iki düğme aynı.
- 350 px'ten dar telefonda düğmeler iki sıra olur.
- Avda seçilen meranın kimliği: `mr`.
Görülen, dokunulmayan (Özcan "düzelt" deyince): [ ] İngilizcede mera adı çevriliyor ("Barakuda" adlı mera listede "Yellowmouth barracuda", "Mera 3" "Spots 3" oluyor; eski sürümlerde de var).
Kural, sunucu işlevi ve APK beklenmiyor. Taslaklar onaylı; ekranların geri kalanı değişmez.

1. - [x] (v96) **Meralarım › "Haritada göster"** (taslak: `notlar/mera-haritada-goster-taslak.png`). Mera kartında "Bu meranın tahmini" ile "Paylaş" arasına üçüncü düğme. Basınca Bluehook haritası o merada açılır; nokta, kullanıcı haritada oraya dokunmuş gibi seçilir: alttaki kutuda puan, 7 günlük tahmin, varsa yasak bölge ve sert hava uyarısı aynen çıkar. Hem adlı (⭐) hem avdan oluşan (📍) kartlarda. Geri tuşu Meralarım sekmesine, aynı kaydırma yerine döner. 360 px genişlikte üç düğme taşmaz.
2. - [x] (v96) **Avın meraya bağlanması 100 metre.** `mpMeras()` şu an yaklaşık 400 m (0.004/0.005 derece) içindeki İLK meraya yazıyor; bu yüzden yakındaki av başka meranın içinde görünüyor (Minekop, Barakuda merasında çıktı). Gerçek mesafe (`kmD`) 100 m ve altındaysa EN YAKIN meraya bağlanır, değilse ayrı yer olur. Aynı ölçüt harita işaretleri, mera kartı, tahmin ve paylaşımda geçerli (hepsi `mpMeras`). Kişisel av bildirimindeki "yakın meralar" ölçütü değişmez. Var olan avların konumu değişmez, yalnız gruplama düzelir.
3. - [x] (v96) **"Yakında bir meran var" kartı, av eklerken** (taslak: `notlar/yakin-mera-taslak.png`). Metin: "Buraya **1 m** uzakta **Barakuda** adlı meran var. Bu avı nereye kaydedelim?" Düğmeler alt alta: "Barakuda merasına ekle" (dolu mavi), "Ayrı mera olarak kaydet", "Vazgeç" (düz yazı).
   - "... merasına ekle": av kaydedilir, yeni mera açılmaz, av o meraya bağlanır. Avda meranın kimliği saklanmalı; böylece 100 m içinde iki mera olsa da av seçilen merada görünür. Mera silinirse av silinmez, yine mesafeye göre gruplanır. Alan avla birlikte hesaba eşitlenir, eski sürüm bozulmaz.
   - "Ayrı mera olarak kaydet": yazılan adla yeni mera açılır, av ona bağlanır.
   - "Vazgeç": hiçbir şey kaydedilmez, form olduğu gibi kalır.
   - Haritadan yalnız mera kaydederken eklenecek av yok: bugünkü metin ve iki düğme kalır.
4. - [x] (v96) **Uyarı avdan oluşan yerlere de baksın.** `meraNear()` yalnız adlı meralara bakıyor. 100 m içinde adsız ama av kayıtlı yer (📍) varsa da sorulsun; yerin adı (av kaydındaki yer adı, yoksa koordinat) yazılır. Bu durumda "ekle" seçilirse av o yerde kalır, yeni mera açılmaz.
5. - [x] (v96) **Meralarım sırası:** en yeni en üstte (`at`; adsız yerlerde son avın tarihi). "Meralarımdan paylaş" listesinde de aynı. Düğmelerdeki sıra numarası (`data-mrf`, `data-mrs`) yeni sıraya uymalı, başka meranın açılmaması test edilmeli.
6. - [x] (v96) **"Meralarıma da kaydet"** yazısı kalın ve tam metin renginde (`--ink`), rahat görünsün.
7. - [x] (v96) **Balık adı tamamlanınca kendiliğinden seçilsin** (taslak: `notlar/balik-oto-secme-taslak.png`). Balıklar (`#fq`) ve Av ekle (`#lq`) kutularında: yazarken öneri satırı bugünkü gibi açılır; kullanıcı adı sonuna kadar kendisi yazınca ve yalnız o balık eşleşiyorsa dokunmadan seçilir, satır kapanır, Balıklar'da kart açılır. Kutunun kendi tamamladığı (seçili mavi) harfler yazılmış sayılmaz. Büyük/küçük harf ve Türkçe harf farkı önemsiz; İngilizce adlarla da çalışır. Birden fazla balık eşleşiyorsa (Kefal ve İnci kefali; grida, orkinos, sazan gibi ortak adlar) seçilmez, öneriler açık kalır. Harf silerken yeniden seçmez.
8. - [x] (v96) **Kılıç balığı yeni çizimi:** `cizim/onayli/kilic.jpg` yenilendi (daha iri, canlı). `deneme/img/kilic.jpg` yerine geçer, kartta `?3`.
9. - [x] (v96) İngilizce karşılıklar, `testler/test_v96.py` ve eski testlerin hepsi.

## Sürüm 95 (30 Ara): son 11 balık kartı resmi
**Durum:** YAYINDA. Yalnız uygulama değişti: kural, sunucu işlevi ve APK gerekmez.
- [x] (v95) 11 resim kartlarına bağlandı; Kılıç balığı, Trança ve Karadeniz alabalığında `?2`.
- [x] (v95) 68 kartın hepsi kendi resmimizi gösteriyor, internetten (Commons) resim çekilmiyor. Trança ve Kılıç balığının eski fotoğraf kaynağı kaydı da silindi.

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

## Sürüm 92 (29 Ara): yayında
- İskarmoz'dan Lambuka'ya 13 yeni balık çizimi de bu sürümde bağlandı (`cizim/onayli/` ile `deneme/img/` aynı). Sonraki onaylanan çizimler yeni sürümde eklenir.
- Sırada: v92 telefon testi (test-notlari.md › "v92 telefon testi").

## Sürüm 93: meralar, ekipmanlar ve kanca hesaba kaydedilir (29 Ara kararı)
**Durum (29 Ara):** YAYINDA (kurallar, functions, uygulama).
**Yayın sırası:** 1) `kurallar/firestore.txt` (users/meras, users/gear, wallet, cfg), 2) `functions/` (yeni `onGainP`, `onGainF`; değişen `onUserNew`, `onUserDel`, `onPub`, `onPubUpd`, `stClean`), 3) uygulama. Yeni dizin ve APK gerekmez. `stClean` ilk çalıştığında (saat başı :17) `cfg/kanca` kaydını oluşturur.
**Kanca ayarı:** Firestore `cfg/kanca`: `all` 10, `fr` 5, `day` 3, `neu` 20, `pro` 40, `proOn` kapalı. Konsoldan değişir, uygulama güncellemesi gerekmez.
Kodlarken alınan kararlar (Özcan görsün):
- Var olan hesaplar 0'dan başlar; 20 kanca yalnız bundan sonra açılan hesaba verilir.
- Kanca günü sunucunun saatine (UTC) göre döner: Türkiye'de gece 03:00.
- E-postayla açılan hesapta 20 kanca, adres doğrulandıktan sonraki ilk açılışta gelir (Google hesabında hemen).
- Silinen mera ya da ekipman öteki telefonda değiştirilmiş olsa da geri gelmez; yalnız yedekten bilerek geri yüklenirse döner. Yem işaretinde son yapılan geçerlidir.
- Hesabım'daki örnek "Bu hafta +46" yazısı kalktı, not "Rozetler şimdilik örnektir" oldu.
- Başkalarının gördüğü unvanı artık sunucu yazar (`pub.k`), uygulamadan uydurulamaz.
- Hediyenin tekrar alınmaması için silinen hesabın e-postasının yalnız özeti tutulur (gizlilik metnine yazılacak).
- [x] HATA (eski sürümlerde de vardı): bağlantı yokken av kaydedilince eski avlar telefondan kayboluyordu. Yanıt sunucudan gelmediyse av eşitlemesi artık duruyor, avlara dokunulmuyor, 30 saniyede bir ve bağlanınca yeniden deniyor (Özcan 29 Ara'da istedi).

Amaç: telefon değişince ya da uygulama silinince hiçbir şey kaybolmasın; aynı hesap her telefonda aynı veriyi görsün. Avlar ve fotoğrafları zaten hesapta (`users/{uid}/catches`), oraya dokunulmaz.

**KARAR (Özcan):** kanca telefonda değil sunucuda tutulur. Meralar ve ekipmanlar hesaba kaydedilir. İnternetsiz yapılan değişiklik telefonda saklanır, bağlanınca kendiliğinden gönderilir. İnternetsizken kazanılacak kanca "bekliyor" diye görünür.

1. **Meralar** (`bit_meras`): `users/{uid}/meras/{id}`, her mera ayrı kayıt.
2. **Ekipmanlar ve olta setleri** (`bit_gear`: rod, reel, line, bait, own, set): `users/{uid}/gear/{id}`, her parça ayrı kayıt.
3. **Birleştirme:** av eşitlemesindeki yöntem örnek alınır. İki telefonda aynı kayıt değiştiyse son değişen kalır; silinen kayıt diğer telefondan geri gelmez. İlk girişte telefondaki mevcut kayıtlar hesaba yüklenir, hiçbiri silinmez. Misafirken eklenenler hesaba geçer. Hesap değişince karışmaz (`AC_K`, `bit_owner`).
4. **Kanca:** `wallet/{uid}`: bakiye, toplam kazanılan (unvan buna göre), günlük sayaç. Yalnız sunucu yazar, yalnız sahibi okur. Paylaşımda ödülü sunucu verir: Herkes +10, Sadece arkadaşlar +5, günde ilk 3, aynı av bir kez; aynı olay iki kez işlense de tek ödül. Gün sınırı sunucu saatine göre.
5. **Ekran:** paylaşınca kanca hemen görünür; sunucu onaylayana kadar "bekliyor". Taslak onaylandı (29 Ara): Profil'de unvan satırının altında, 13px saat simgesiyle tek satır: "**+10 kanca bekliyor** · internete bağlanınca eklenecek" (12,5px, soluk renk; sayı kısmı koyu ve kalın). Bağlanınca satır kalkar, sayı ve çubuk güncellenir.
6. **Hesap silme:** meras, gear ve wallet kayıtları da silinir.
7. **Google Drive yedeği ve dosyaya yedekle:** meralar ve ekipmanlar da eklenir; eski yedek dosyaları okunmaya devam eder.
8. **Kurallar:** kendi kaydından başkasını okuyamaz/yazamaz; kayıt boyutu ve alan sayısı sınırlı. `kurallar/firestore.txt` ve `testler/kural_testi.js` güncellenir.
9. **Testler:** iki telefon, internetsiz ekle/sil/değiştir, hesap değiştirme, misafirden hesaba geçiş, çift paylaşım, gün değişimi, hesap silme.
10. **Yayın sırası:** 1) kurallar, 2) functions, 3) uygulama. Kurallar ve functions'ı Claude sohbeti yayınlar.
**KARAR (Özcan, 29 Ara): herkes kancaya 0'dan başlar (yeni üye hediyesi 20 hariç).** Telefondaki örnek 340 ve üstüne eklenenler hesaba taşınmaz; koddaki `k:340` varsayılanı kalkar, unvan Çaylak'tan başlar.
Tüm kanca değerleri (paylaşım, hediye, günlük sınır) sunucuda tek yerde ayar olarak durur; puan tablosu yapılınca değişebilir, uygulama güncellemesi gerekmesin.
**KARAR (Özcan, 29 Ara): hediye kanca.** Yeni üyeye 20 kanca; Pro'yu satın alana bunun üstüne 40 kanca (toplam 60). Hesap başına bir kez, yalnız sunucu verir. Hesabı silip yeniden açanın hediyeyi tekrar alması engellenir. Pro hediyesi yalnız gerçek (Google Play'de doğrulanmış) satın almada verilir; ücretsiz denemede verilmez. Ödeme sistemi henüz olmadığından Pro kısmı hazırlanır ama ödeme sistemi gelene kadar kapalı durur.
Ayrıca: 🪝 işareti eski Windows ve Android'de boş kutu çıkıyor; Profil ve Hesabım'da uygulamanın kendi çizdiği kanca simgesi (STHOOK) kullanılacak.

### Sürüm 93: küçük düzeltmeler (29 Ara)
- [x] (v93) Kişi menüsü, "Arkadaşlıktan çıkar" (#umUnf): 👋 yerine kırmızı (#E5533D) çizgili "kişi eksi" simgesi, 18px, stroke-width 2.9, yazı koyu kalır. "Çıkarmak için tekrar dokun" halinde de aynı simge. Menünün geri kalanı aynı.
  SVG (viewBox 24): <circle cx="9" cy="8" r="4"/><path d="M2 20c0-3.6 3.1-6 7-6s7 2.4 7 6M16 10h6"/>
- Çizimi kalan tür yok (30 Ara): son 11 resim v95'te.
- [x] (v93) İskatarya yeniden çizildi: gövde kambur, kuyruk tarafı bükük duruyor; Karagöz'ün pozuna göre (tam yandan, gövde düz).
- KURAL (tüm balık kartları): duruş örneği karagoz.jpg — tam yandan, gövde düz, sola bakar, yüzgeçler açık, aynı lacivert fon. Karagöz yalnız duruş kuralıdır: duruş yazıyla anlatılır, resmi referans olarak verilmez.
- [x] (v93) Harita bölge kutusunun başlığı (ör. "⛔ Illes Medes – kısmi deniz rezervi") açık temada soluk somon renkte, beyaz üstünde zor okunuyor: koyu kırmızıya (#C8452F gibi, kontrast ≥4,5) çekilsin.

## Sürüm 94 (29 Ara, v93 telefon testinden sonra)
**Durum (30 Ara):** YAYINDA. Yalnız uygulama değişti: kural, sunucu işlevi, dizin ve APK gerekmez.
**Hatanın nedeni:** tarayıcı telefondaki kaydı (localStorage) diske geç yazıyor; fotoğraflı av kaydından sonra 40 saniye geçse bile yazmamış olabiliyor. Bağlantı da asılı kaldığı için silme sunucuya gidemedi; uygulama kapatılınca hem silme hem "sunucudan sil" notu kayboldu. Aynı hata avlarda da vardı ve silinen av hesaba yeniden yükleniyordu. Artık bu kayıtlar anında kalıcı yazılıyor, yanıt gelmeyen bağlantı 15 saniyede yenileniyor.
Kodlarken alınan kararlar (Özcan görsün):
- Sıradaki aynı av yeniden paylaşılmak istenirse "Bu av sırada bekliyor; internete bağlanınca paylaşılacak." denir.
- "Hikayende de paylaş" açıksa hikaye de sırayla gider. Tek başına hikaye ve mera paylaşımı sıraya girmez, eskisi gibi internet ister.
- Av bilgisi olmayan fotoğraf gönderisi de sıraya girer.
- 5 mera doluyken kutuya dokununca sınır uyarısı çıkar, kutu boş kalır; av kaydedilebilir.
- Sıradaki paylaşım gidince "Bekleyen paylaşımın gönderildi." yazısı çıkar; sunucu reddederse sıradan düşer.
- Hesap silinirken yoldaki paylaşım beklenir ve o da silinir; sırada yarım kalan fotoğraf silinirken bağlantı koparsa hesap silme durur, yeniden denenir.
**Önce hata (hemen kodlanabilir; yayın için ayrıca "yayınla" beklenir):**
- [x] (v94) HATA: silinen mera geri geliyor. Adımlar: telefonda uçak modundayken uygulama kapatılıp açıldı; internetsiz bir mera ve bir av kaydedildi; uçak modu kapandı, ikisi de sunucuya gitti; AYNI oturumda, internet açıkken mera iki dokunuşla silindi. Telefonda kayboldu ama dakikalarca sunucuda `del` olmadı; uygulama kapatılıp açılınca mera geri geldi. Yeni oturumda aynı mera yeniden silinince hemen `{del, up}` yazıldı. Web'de (hep internetli) silme de çalışıyor.
  - Özcan ilk silmenin tam olmamış olabileceğini de söyledi; önce senaryo testle yeniden üretilsin. Neden kesin değil. Bakılacak yerler: internetsiz açılan oturumda `hsSync` takılı kalıyor mu (`HS.busy`), `bit_hsu` içindeki silme kaydı siliniyor ya da eziliyor mu (`acStash`/`acLoad` birleştirmesi dahil).
  - Test: internetsiz aç → bağlan → sil → sunucuya gitti mi → yeniden aç, geri gelmiyor. Aynısı ekipman ve avlar için de.
- [x] (v94) İnternetsiz paylaşım: Profil'deki "+10 kanca bekliyor · internete bağlanınca eklenecek" satırı internetsizken hiç çıkmıyor, çünkü `csKanca` ancak gönderi sunucuya yazılınca çağrılıyor; internetsizken paylaşım gitmiyor. KARAR (Özcan, 29 Ara): paylaşım sıraya alınsın, internet gelince kendiliğinden gitsin.
  - Sıra telefonda kalıcı durur: uygulama kapanıp açılsa da kaybolmaz, bağlanınca bir kez gider (iki kez paylaşılmaz).
  - Sırada beklerken Profil'de "+10 kanca bekliyor · internete bağlanınca eklenecek" görünür; kancayı yine sunucu verir. Günlük sınır ve "aynı av bir kez" kuralı değişmez.
  - Paylaşınca "Paylaşıldı" yerine internet gelince paylaşılacağı söylenir. Av gönderilmeden silinirse sıradan da çıkar; hesap değişirse başka hesaptan gitmez.
  - Yeni bir ekran ya da düğme eklenmez; gerekirse önce taslak gösterilir.

**Onaylandı, kodlanabilir (Özcan, 29 Ara):**
- [x] (v94) Av kaydederken "Meralarıma da kaydet". Onaylı ekranlar: `notlar/av-mera-kaydet-taslak.png`; görünüş birebir uygulanacak.
  - "Konumu gizli tut, sadece bende kalsın" işaretlenince altında, bir adım içeride "Meralarıma da kaydet" kutusu çıkar; boş gelir. Gizli tut kaldırılırsa kutu ve ad alanı kaybolur, mera kaydedilmez. "Konumsuz kaydet" seçiliyken çıkmaz.
  - Kutu işaretlenince "Meranın adı (zorunlu)" alanı açılır; hazır öneri yok, alan boş.
  - Ad boşken (yalnız boşluk da boş sayılır) Kaydet'e basılırsa ne av ne mera kaydedilir; alan kırmızı olur, altında "Meranın adını yazmadan kaydedemezsin." yazar.
  - 100 metre içinde kayıtlı mera varsa kart çıkar: başlık "Yakında bir meran var", metin "Zaten bu koordinatta bir meran var: <ad> (<uzaklık> m). Yine de kaydetmek ister misin?", düğmeler Vazgeç / Kaydet. Vazgeç forma döner, yazılanlar silinmez. Birden çoksa en yakını yazılır. Aynı kart haritadan mera kaydederken de çıkar.
  - Ücretsizde 5 mera sınırı burada da geçerli. Sınır doluysa uygulamadaki var olan sınır uyarısı gösterilir; avın kendisi kaybolmaz.
  - İnternetsizken de çalışır; mera da av da bağlanınca hesaba bir kez gider. İngilizce karşılıkları eklenir.
- [x] (v94) Onaylı üç yeni balık resmi: `cizim/onayli/siraz.jpg`, `sinarit.jpg`, `sudak.jpg`. v93'teki 21 resimle aynı yolla uygulamaya eklenecek (uygulamadaki adlarla eşleştir; aynı adla yenilenen dosyada `?2` kuralı). Kalan 8 tür sonra gelecek.

**Bekliyor (başlanmasın):**
- [ ] Gizlilik politikası, hesap silme sayfası ve kullanım şartları: metin ve ekranlar taslakta. Hesap silinince sunucudaki bütün kayıtların silinmesi de bu işin parçası; ayrıntısı onaydan sonra yazılacak.

**Sonraki adımlara (şimdi değil):**
- Unvan atlayınca tebrik: telefona bildirim ve uygulamada küçük kart ("Tebrikler, usta oltacı oldunuz" gibi). Kanca ve unvan derlemesinde yapılacak, önce taslak.
- Av günlüğü sıralaması değişmeyecek: av tarihine göre kalır (Özcan, 29 Ara).

## Sıradaki işler
1. **Karşılıklı test (v89 ile)**: v89 maddeleri (surum-arsivi.md), mesaj istekleri ekranı, profil sekmeleri ve takipçi sayıları. İki farklı arkadaş arasında hikaye geçişi için üçüncü hesap gerekir.
2. **Tanışma ekranında ülke/bölge**: şu an sadece Türkiye bölgeleri (Akdeniz, Ege, Marmara, Karadeniz, Göl ve nehirler); global uygulamayla tutarsız. Bölge seçimi dünya geneline göre olacak; ülke kendiliğinden bulunup kaydedilir (konum izni varsa konumdan, yoksa telefonun dil/bölge ayarından), "Ülken X olarak kaydedildi, değiştirmek ister misin?" diye sorulur; değiştirmek isterse listede önce kendi ülkesi çıkar. Önce resim göster.
3. **Sert hava Pro bildirimi**: 7 gün içindeki sert hava için tarihli telefon bildirimi (olay başına bir kez); Bildirimler'de tarihiyle durur, gün geçince silinir; zil sayısı yalnız yeni uyarıda yanar. Bugün kutusu şu an bugün + 3 gün; Pro'da 7 gün. Sunucu bildirimi de uygulamadaki gibi gün gün yazmalı ("Bugün gök gürültülü sağanak, Yarın kuvvetli rüzgâr"); şu an eski cümleyi kullanıyor. Sunucu değişikliği gerekir.
4. **Elle girilen ekipmanın öğrenilmesi (sunucu işi)**: listede olmayan marka/model/varyant elle girilince sunucuya kaydedilir; küfür filtresinden geçer; aynı model (varyantlarıyla) 4'ten fazla farklı kullanıcı tarafından girilince herkesin öneri listesine eklenir; yazım farkları birleştirilir.
5. **Kural denetiminin kalanı** (28 Ara; yeni Firestore kuralları yayında). Özcan "güncelle" deyince:
   - Uygulama yorum yazarken ve silerken `lc` alanını yazıyor (v92). Herkes v92'ye geçince kurallardaki "GEÇİŞ" satırı silinir (konsol işi, Claude sohbeti).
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
- Yasak bölge sırası: İspanya'nın kalanı ve Fransa v92'de; sonra Hırvatistan, Portekiz, Birleşik Krallık, Norveç. Çizim düzeltmeleri gece 03:00'te yapılır.
- KARAR (29 Ara, Özcan): Yasak olup olmadığından ya da sınırından emin olunamayan yer bütün ülkelerde boş bırakılmaz; haritada "Yasak bölge olabilir. Resmî kaynaklardan kontrol edin." notu konur. Bundan sonra eklenen her ülkede de geçerli. Kesin olanlar onay beklenmeden hazırlanır.
- İspanya'nın kalanı ve Fransa bölgeleri v92'de kodlandı (veri: `notlar/ispanya-fransa-bolgeler.json`). Notlarda `x:1` = "Yasak bölge olabilir" (kesik turuncu daire); yeni ülkelerde de kullanılır.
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

## Sürüm 93'e eklenecek balık kartı resimleri (29 Ara, onaylı)
**Durum:** [x] 21'i de sürüm 93'e eklendi (yayında).
**KURAL:** aynı adla yenilenen resmin adresine `FIMG_F`'de `?2` eklenir (`?3`…); yoksa telefonlar sakladığı eski resmi gösterir.
`cizim/onayli/` içindeki 21 resim, öncekiler gibi `deneme/img/` altına konur ve kartlarına bağlanır; kesmeden, renk değiştirmeden. `iskatarya.jpg` yenilendi, eskisinin yerine geçer; diğer 20'si yeni.
Eşleşme: iskatarya=İskatarya (yeni hali), inci-kefali=İnci kefali, kadife=Kadife, karabalik=Karabalık, kasna=Kasna, lipsoz=Lipsöz, lokum=Lokum, lufer=Lüfer, mavi-yuzgecli-orkinos=Mavi yüzgeçli orkinos, maya=Maya, melanurya=Melanurya, mercan=Mercan, mezgit=Mezgit, mirmir=Mırmır, orfoz=Orfoz, palamut=Palamut, perch=Perch, pisi=Pisi, pullu-sazan=Pullu sazan, sargoz=Sargoz, sarpa=Sarpa.
Kalan çizimler (Sinarit, Siraz, Sudak ve sonrası) onaylanınca sonraki sürümde eklenir.

## v93 kodlanırken görülenler (Özcan "güncelle" deyince)
- [x] (v93) Açık temada tatlı su balıklarının kartındaki "Tatlı su" etiketi koyu yeşil zeminde koyu mavi yazıyla okunmuyor, bütün satırı kaplıyor (ör. Karabalık).
