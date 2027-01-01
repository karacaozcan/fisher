# Mağaza öncesi notlar

Google Play'e (sonra App Store) çıkmadan önce yapılacaklar. Özcan sorunca buradan sırayla, adım adım birlikte ilerlenir. Ödeme gerektiren her madde önce Özcan'la konuşulur. (Bazı gizli ayrıntılar bu dosyada yok; Özcan'ın Claude sohbetinde tutuluyor.)

## Google Play kabul şartları (Aralık 2026 araştırması)
- Kişisel geliştirici hesabında kapalı test: en az 12 kullanıcı, kesintisiz 14 gün; sonra üretime erişim başvurusu. İnceleme 7 güne kadar sürebilir.
- Yeni uygulama ve güncellemeler API 36 hedeflemeli (deneme APK 34, yükseltilecek).
- Hesap ve veri silme hem uygulama içinden hem herkese açık bir web sayfasından (uygulama içi var, web sayfası yok).
- Gizlilik politikası herkese açık web adresinde (şu an sadece uygulama içinde).
- Veri güvenliği (Data safety) formu.
- Sadece siteyi saran WebView uygulaması "webview spam" sayılabilir.
- Her gece 23:00'te Play hazırlık kontrolü yapılıp Özcan'a bildiriliyor (Claude sohbetindeki zamanlanmış görev).

## Yapılacaklar
1. Ad: marka "Bluehook" (uygulama içi ad da). Mağaza görsellerinde yazı logoyla uyumlu ve tamamen mavi; yazı stili için "yükselen ay" (ay "o" harfinin yerinde, büyük ve yazının üstüne taşar, eğik mavi gravür harfler, suda yansıma) referans. Mağaza sayfasında balıkçılık ve topluluk/sosyal anahtar kelimeleri unutulmasın. Mağaza sayfası ana dili İngilizce, Türkçe ayrıca; diğer diller sonra.
2. Google Cloud OAuth izin ekranındaki uygulama adı şimdilik "Balık İştah Tahmini"; mağazaya çıkmadan önce "Bluehook" yapılacak (mutlaka hatırlat).
3. Sunucu kurulmadan mağazaya çıkılmaz. Firebase projesi "Kanca" (kanca-62393, Blaze plan, Firestore ve Storage europe-west3 Frankfurt, GitHub Pages hosting kalıyor). Mağazada Firestore günlük yedeği açılacak. Sunucu adımları deneme klasöründe yapılır, canlıya alma en sonda, hepsi bitince topluca. Sunucu adım sırası: 1 hesap, 2 av günlüğü, 3 fotoğraf deposu, 4 topluluk, 5 yönetici paneli, 6 kanca puanları ve sıralama, 7 arkadaşlar ve mesajlar, 8 bildirimler. Her adımla güvenlik kuralları; eski düzen çalışmaya devam eder; her adım sonunda eski testler yeniden; her madde bitince yapılanlar ve sıralama yeniden kontrol edilir, değişiklik gerekirse önce Özcan'a söylenir.
4. Hava/basınç verisinin her telefonda doğrudan Open-Meteo'dan mı çekileceği, yoksa sunucunun saat başı çekip dağıtacağı karara bağlanacak.
5. Open-Meteo ücretsiz sürümü ticari değil; mağazaya çıkmadan hemen önce en küçük ticari plan alınacak (önce Özcan'la). Türkiye'deki doğruluğu Özcan kendi gözlemleriyle test edecek.
6. BigDataCloud (yer adı servisi) ticari kullanım şartları kontrol edilecek. Esri haritası kaldırıldı (lisans gerekmez).
7. Harita mağaza sürümünde telefonun kendi Google harita altyapısına (Android, sonra iPhone) taşınacak; yasak bölgeler, katmanlar ve seçilen nokta kutusu orada da aynı çıkmalı. Bugün'deki küçük harita resmi telefonda saklanacak + konum yuvarlanacak.
8. Çevrimdışı çalışma: internetsiz sıfırdan açılabilsin, uygulama gibi kurulsun (sw.js var).
9. Gizlilik politikası ve KVKK metni (konum, fotoğraf, Drive). Fotoğraf konumu: paylaşılan fotoğraftan gizli GPS siliniyor; ileride tutulacak veride konum yönetim için lazım; çekim yeri/saatinin sadece yönetimin göreceği şekilde saklanması ve metinde ne yazılacağı tekrar konuşulacak.
    - v99: herkese açık gönderiye yalnız ülke kodu yazılır, konum gizli olsa da; gizlilik politikasına yazılacak.
    - v93: hediye kancanın tekrar alınmaması için hesap silinse de e-postanın özeti (adresin kendisi değil) sunucuda kalır (`gift`); gizlilik politikasına yazılacak.
    - v91: Google hesabındaki profil fotoğrafının küçük kopyası sunucuda tutulur ve bütün kullanıcılara görünür; 18 yaş altında yayınlanmaz. Gizlilik politikasına ve Veri güvenliği formuna yazılacak.
10. Kendi alan adı alınacak; Firebase doğrulama/şifre e-postalarında gönderen adı program adı, metinler Türkçe; alan adı gelince gönderen adresi de ona geçecek (noreply@…).
11. Sürüm numarasının uygulamada nasıl gösterileceği (ör. "Sürüm 1.0" ya da hiç) mağazaya çıkarken belirlenecek.
12. Ayarlara yeni diller eklemeyi mağazadan önce hatırlat. Rusça ve zıpkın seçeneği beklemede.
    - İSTEK (1 Oca, Özcan: "bunu atlama"): kuralları eklenen ülkelerin dilleri uygulamada olacak. Kuralı ya da yasak bölgesi hazır ülkeler: İspanyolca, Fransızca, Almanca (ABD için İngilizce var). Sıradaki ülkelerle birlikte: Hırvatça, Portekizce, Norveççe. Yeni ülke eklenince dili de bu listeye yazılır.
    - Her dilde tam olacak: ekranlar, balık adları ve kart bilgileri, yasal sınır ve yasak bölge notları, uyarılar, telefon bildirimleri (sunucu), gizlilik ve kullanım şartları. Yarım çevrilmiş ekran yayınlanmaz. Kullanıcının yazdığı mera adı çevrilmez. Dil ilk açılışta telefondan gelir, Ayarlar'dan değişir.
13. Pro fiyatları (yıllık/aylık/haftalık; şu an örnek fiyatlar) mağazadan önce birlikte kontrol edilecek.
14. Sohbet asistanı için küçük, ucuz bir yapay zekâ modeli seçilecek; Türkçe kalitesi ve fiyatı denenerek.
15. Uygulama simgesi: profesyonel simge çalışması; Instagram profilindeki altın şafak aylı logo simgelere de uygulanacak. Bildirim simgesi: üst çubukta tek beyaz kanca; bildirim aşağı çekilince solda deniz mavisi yuvarlak içinde kanca, sağda renkli logo (aysız hali Gemini'den alınacak).
16. "i" kutusundaki "Puan formülü deneme sürümüdür." cümlesi kaldırılacak.
17. Tanıtım: mağazaya çıktıktan sonra Instagram (@bluehookapp) üzerinden; "Yakında Google Play'de" yazılmasın.
18. Telefon değişince hiçbir şey kaybolmasın: meralar, ekipmanlar (olta setleri dahil) ve kanca hesaba kaydedilir, yedeklere de girer (v93). Google Drive yedeği telefon uygulamasında (APK) hiç denenmedi; WebView'de izin penceresi açılmayabilir, denenip gerekirse düzeltilecek. Hepsi birlikte kontrol edilecek.
19. KARAR (28 Ara): Canlıya çıkmadan önce Keşfet'teki bütün test gönderilerini Claude silecek (Özcan'ın elle silmesine gerek yok). Silmeden hemen önce liste gösterilip Özcan'dan son onay alınır. Test hikayeleri, yorumlar, mesajlar ve test hesaplarının da silinip silinmeyeceği o gün sorulur.
20. Pro üyeliği sunucuda doğrulanacak (v97): "Haber ver" şu an Pro bilgisini telefondan alıyor (`hab.pr`, `hab.pu`); Google Play aboneliği gelince yalnız sunucunun yazdığı kayıttan okunacak, kuralda bu alanlar kapatılacak.
21. **İlk açılış: tanışma ve program anlatımı** (KARAR, 1 Oca, Özcan: mağazaya çıkmadan önce, program son hâlini alınca yapılır; "iki kere iş yapmış olmayalım"). Taslağı da o zaman çizilir.
    - **Programın ilk açılış tanıtımı** (İSTEK, 1 Oca, Özcan): programı ilk indiren kişiye kısa, genel bir anlatım: aktivite puanı, meralar, av kaydı, Keşfet ve Keşfet'teki dünya simgesinden ülke seçebileceği. "Geç" ile atlanır, yalnız ilk açılışta çıkar, sonra Ayarlar'dan yeniden açılabilir. Şimdiki tanışma ekranı ve madde 2 (ülke sorusu) ile TEK akış olarak tasarlanır, aynı şey iki kez sorulmaz. Uygulamanın dilinde çıkar. Önce taslak gösterilir, onaysız kodlanmaz.
    - **Tanışma ekranında ülke/bölge**: şu an sadece Türkiye bölgeleri (Akdeniz, Ege, Marmara, Karadeniz, Göl ve nehirler); global uygulamayla tutarsız. Bölge seçimi dünya geneline göre olacak; ülke kendiliğinden bulunup kaydedilir (konum izni varsa konumdan, yoksa telefonun dil/bölge ayarından), "Ülken X olarak kaydedildi, değiştirmek ister misin?" diye sorulur; değiştirmek isterse listede önce kendi ülkesi çıkar. Önce resim göster.

## Kanca puanları ve unvanlar: son derleme (28 Ara kararı)
Mağazaya çıkmadan önce EN SON yapılacak: aşağıdakilerin hepsi Özcan'la birlikte baştan sona yeniden gözden geçirilir. Son sayılar onun onayıyla konur; o zamana kadar değiştirilmez.

**Kazanım (şimdiki):** uygulama kamerasıyla av +25 (günde 2), doğrulanmış av +40, galeriden av +1 (haftalık sınırlı), Keşfet'te Herkes +10, Sadece arkadaşlar +5, beğeni +1 (günde aynı kişiden 1, günlük üst sınır). Hikaye ve başka uygulamada paylaşma kanca kazandırmaz.

**28 Ara kararları:**
- Kanca kazandıran günlük paylaşım 2'den 3'e çıkar.
- Aynı av ikinci kez paylaşılınca kanca kazandırmaz.
- Kanca işareti yalnız kanca kazandıran seçenekte görünür; "kanca yok" yazılmaz.

**Unvanlar (şimdiki eşikler, toplam kazanılan kanca):** Çaylak 0, Acemi Oltacı 100, Oltacı 250, Kıyı Avcısı 500, Usta Oltacı 1.000, Trofeci 2.000, Kaptan 4.000, Reis 8.000, Deniz Kurdu 15.000, Efsane 30.000. Kanca harcanınca unvan düşmez.

**Harcama:** kullanıcı adını ikinci kez değiştirme 50 kanca; profil fotoğrafı bir kez ücretsiz, sonrası kancayla (bedel belirlenmedi); asistana soru (bedel belirlenmedi).

**Hediye kanca (29 Ara kararı, puan tablosu yapılırken Özcan'a MUTLAKA hatırlat):** herkes 0'dan başlar; yeni üyeye 20 kanca, Pro'yu satın alana bunun üstüne 40 kanca (toplam 60), hesap başına bir kez. Bu değerler o gün değişebilir.

**Derlemede karara bağlanacaklar:** aynı gün çok av paylaşılınca kancanın nasıl verileceği; rozet listesi ve ödülleri (Hesabım'daki rozetler şimdilik örnek); günlük ve haftalık üst sınırlar; bedeller; kancanın diğer kullanım yerleri; unvan adlarının diğer dillerdeki karşılıkları; hile önlemleri (sahte av maddesiyle birlikte).

## Uyarı ve kural gerektiren yerler (uygulamadan önce birlikte bakılacak)
1. Gizlilik ve KVKK: ilk açılışta aydınlatma metni; anonim av verisiyle öğrenme için ayrı izin (kapatılabilir); sunucu yurtdışındaysa aktarım onayı; gizlilik politikası ve kullanım şartları.
2. Hesap silme: uygulama içinden ve web bağlantısıyla.
3. Topluluk: ilk paylaşım/yorum/mesajda kural onayı; "Şikâyet et" ve "Engelle"; mesaj sıklık sınırı.
4. Fotoğraf: EXIF GPS silinir; paylaşan fotoğrafın kendisine ait olduğunu kabul eder.
5. Yaş beyanı (topluluk ve mesajlaşma için).
   - Karar (28 Ara): şimdilik kişi yaş seçimini kendisi değiştirebilir; bu kural değiştirilmez.
   - İSTEK (1 Oca, Özcan): e-Devlet ile yaş doğrulama istemiyor. AÇIK, avukata sorulacak: 10 Ekim 2026 yönetmeliği (1 Kasım'da yürürlükte) Türkiye'den erişilen sosyal ağlardan e-Devlet yaş belirteci istiyor; yaş kuralında kullanıcı sayısı eşiği yok, ceza yıllık cironun %3'üne kadar, eski hesaplar 31 Mart 2027'ye kadar doğrulanacak. Sorulacak: Bluehook sosyal ağ sağlayıcı sayılır mı, yoksa sosyal bölüm "ikincil ve yan hizmet" mi? Cevap gelmeden ne kodlanır ne de "gerekmez" varsayılır.
6. Güvenlik: yüksek dalga/fırtınada "kayalık ve mendirekte dikkat" uyarısı.
7. Yasal: yasak tür, boy altı ve yasak dönem avlarının paylaşımı engellenir; yasak alanlar haritada.
8. Yapay zekâ: tanıma ve asistan cevaplarında "Yapay zekâ tahminidir, hata yapabilir" notu ve hatalı cevabı bildirme.
9. Kanca: sanal puandır, paraya çevrilemez, iade edilmez, hileli kazanılan silinir; kanca paketi satışında Google Play açıklaması.
10. Abonelik: deneme/yenileme açıklaması ve 2 hatırlatma bildirimi.
11. İzinler: konum, kamera, galeri, bildirim izinleri nedenini anlatan kısa notla.
12. Liderlik tablosu: isteyen adını gizleyebilsin.

## Mağaza sonrası planlar
- Topluluk ülke filtresi: ülke konumdan otomatik (Türkiye'de 7 bölge); konum izni yoksa kullanıcı seçer; herkes başka ülkeye/"Tüm dünya"ya geçebilir.
- Fotoğraftan balık tanıma (Pro, haftada 5): fotoğraf çekince ya da galeriden yükleyince birkaç tür tahmini, "Atla" seçeneği.
- Kişisel av bildirimi "Senin günün geliyor" (Pro): o türden benzer koşullarda, farklı günlerde, aynı ya da yakın merada en az 3 av; kaç gün önce bildirileceğini kullanıcı seçer. Ücretsiz kullanıcı koşullar ilk oluştuğunda bir kez kart görür + "Bu bildirimleri her zaman almak için Pro'ya geç".
- İngilizce: Ayarlar'da "Dil / Language"; ilk açılışta telefonun diliyle.
- Ana ekran widget'ı (4×2): puan halkası, mera adı, majör/minör saatler, ay evresi, rüzgâr ve dalga.
- Tanışma ekranı: hedef balıklar (Balıklar'da yıldızlı gelir), av yöntemi, bölge; konum izni son adımda nedeniyle.
- Pro deneme: ilk 3 gün kartsız (hesaba bağlı, silip kurunca baştan başlamaz), sonra Google Play'in kartlı 4 günü. Ücretten önce 2 bildirim: bir gün önce ("Rastgele! Pro denemen yarın bitiyor. Devam etmek istersen hiçbir şey yapmana gerek yok. İstemezsen aboneliğini buradan kolayca iptal edebilirsin. İptal etsen de ücretsiz sürümü kullanmaya devam edersin.") ve 12 saat kala ("Pro denemenin bitmesine 12 saat kaldı. Devam etmek istemezsen aboneliğini buradan iptal edebilirsin, ücretsiz sürümü kullanmaya devam edersin."), altında aboneliği yönetme bağlantısı.
- Kaydedilen ve paylaşılan avlardan (anonim, izinle) türlerin hangi şartlarda tutulduğu öğrenilip formül iyileştirilecek.
- Sohbet asistanı (Pro): yer/balık sorunca puan, saatler, hava ve kendi av kayıtlarıyla karşılaştırma sohbet diliyle; sayıları program hesaplar, yapay zekâ anlatır, tavsiye yok; tüm veriler ve tür dikkate alınır. Haftada 1 soru, fazlası kredi paketiyle.
- Arkadaşını davet et: sadece davet edene bir soruluk kredi; davet edilen kodu girip hesabını bağlayınca; her Google hesabı için tek ödül.
- Kanca sistemi: birim "kanca" (olta kancası simgesi). Başarım rozetleri; unvan toplam kazanılan kancaya göre yükselir, hiç düşmez; bakiye kişiye özel, toplulukta sadece unvan ve rozetler görünür. Dengeli kazanım (rozetler tek seferlik, unvan eşikleri katlanarak büyür, beğeni başına 1 kanca günlük sınırla, günlük üst sınır). Taslak: uygulama kamerasıyla av 25 (günde 2), doğrulanmış av 40, galeriden 1 (haftalık limit); topluluk paylaşımı Herkes +10, Sadece arkadaşlar +5 (günde ilk 3); dış uygulamaya paylaşım 0. Av günlüğünde "Fotoğraf çek" altında "+25", "Galeriden yükle" altında "+1", Kaydet sonrası "Paylaş" (Herkes / Sadece arkadaşlar / Başka uygulamada; konum: konumsuz, sadece bölge, tam konum). Aynı gün çok av paylaşımında kancanın nasıl verileceği karar bekliyor. Kancanın nerelerden kazanıldığını gösteren tablo. Diğer ödül fikirleri sonra.
- Sahte av önlemi: fotoğraf tarih/saat/konum kontrolü, büyük ödüller uygulama kamerasıyla çekilene, tekrar/internet fotoğrafı tespiti, "Bildir" düğmesi; yapay zekâ sadece büyük ödüllü ya da şikâyet edilen avları inceler. Aylık liderlik tablosunda sadece doğrulanmış avlar; hileli çıkan avın kancası silinir, kullanıcı sıralamadan düşmez.
- Topluluk yorumlarında ilk yorumda kısa kural uyarısı ve "Tamam" ile kabul.
- Yönetici paneli (Özcan'a ait): yasak bölge avlarını onaylama, şikâyetler, kullanıcılar, Pro üyelikler, istenen kullanıcıya hediye kanca (bildirimle).

## Avukata sorulacak (28 Ara)
- Instagram'a benzeyen özellikler (hikaye, istek, kaydırmalı akış) telif ya da marka sorunu çıkarır mı? Bizim kural: Instagram'ın logosu, simgeleri ve "Reels" gibi adları kullanılmaz.

## Gizlilik metninin temel kuralı (KARAR, 1 Oca, Özcan)
- Kullanıcı kabul ettiği metni okursa onu rahatsız edecek hiçbir şey görmemeli. Gereksiz izin istenmez; "sorumluluk almıyoruz" gibi ürküten cümle yazılmaz.
- Metin sade ve kısa: ne yapıyoruz, ne yapmıyoruz. Her izin gerektiği anda, nedeniyle istenir.
- Konum yalnız uygulama kullanılırken istenir; arka planda konum kullanılmaz, metinde de böyle yazar.
- Kontrol (1 Oca): APK yalnız konum, kamera ve bildirim izni istiyor; arka plan konumu, rehber, mikrofon izni yok. Uygulamada reklam ya da izleme kodu bulunmadı. Bu böyle kalır; yeni izin eklenecekse önce Özcan'a sorulur.
- Yazılan her cümle uygulamanın gerçekten yaptığıyla aynı olmalı ("veri satılmaz", "reklamcıya verilmez" yazılacaksa kullanılan bütün hizmetler önce kontrol edilir).
- Temel metin AB ve ABD kurallarına göre; Türkiye için ayrı aydınlatma metni ve yurt dışına aktarım bölümü eklenir (avukata gösterilir).

## Japonya araştırması (1 Oca, Özcan istedi)
**İndirmeler (kendi açıklamaları, bağımsız doğrulama yok)**
- Tide Graph BI (gelgit + saatlik "balığın tutulma kolaylığı" puanı): 3,5 milyon; Google Play'de 500 bin+. 2019'da çıktı, 2020'de 200 bindi. Puanı Bluehook'un aktivite puanına en yakın rakip.
- Fish Pass (nehir için dijital av izni): 1,66 milyon kayıtlı kullanıcı.
- ANGLERS (av kaydı + topluluk): 1,5 milyon; Google Play'de 100 bin+; web ile ayda 1,3 milyon kullanıcı. Abonelik ayda 500 yen: reklamsız, 30 günlük ısı haritası, profilde abone simgesi.
- FishRanker (fotoğraftan tür tanıma): 2025'te 60 bin kullanıcı, yılda ikiye katlandı; Shimano ile ortak. Google Play'de 30 bin.
- Tsuribaka Camera (av paylaşımı) 30 Nisan 2023'te kapandı.

**Pazar**
- Yılda en az bir kez balığa çıkan 5,4 milyon kişi (2024), nüfusun %5,6'sı; 2002'de %15,3'tü. Olta malzemesi pazarı 183 milyar yen (2024).
- Telefon payı kaynağa göre değişiyor: iPhone %46 (MMD), %60 (Statcounter), %67-68 (Adjust). İki büyük uygulamada Google Play payı küçük.
- Fishbrain'e Japon Recruit 2015'te yatırım yaptı; Japonya'daki kullanıcı sayısı bulunamadı. Nautide (İspanyol, puanlı) Japon listelerinde üstte: yabancı uygulama Japonca olunca tutunabiliyor.

**Sonuç:** saatlik puan Japonya'da kendini kanıtlamış; Bluehook'un farkı balığa göre puan + topluluk + av günlüğünün birlikte olması. Girmeden önce şart: iPhone sürümü, tam Japonca, gelgit grafiği, yerel balıklar ve nehir av izni bilgisi. Japonya ilk ülke değil, App Store sürümünden sonra.
