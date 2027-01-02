# Çalışma kuralları (Özcan'ın istekleri)

Bu dosya, Özcan'ın Claude ile nasıl çalışmak istediğini ve uygulamanın kalıcı kurallarını toplar. Her oturumda geçerlidir.

## Özcan ile çalışma
- Özcan diye hitap et. Türkçe konuşur, çoğunlukla sesli çalışır.
- Gereksiz konuşma yok: dolgu cümle, yaptığını uzun uzun anlatma yok. Basit notlarda kısa onay yeter ("kaydedildi"); detayı geri okuma.
- "Düzelt" ya da "versiyonu güncelle" demeden düzeltme/yayın yapılmaz; notlar biriktirilir, söyleyince hepsi tek seferde yapılır.
- Arayüz değişikliği uygulanmadan önce chat'te resim olarak gösterilir. Taslaklar uygulamanın mevcut ekranlarından başlar; var olan kısımlar izinsiz değiştirilmez.
- Bariz içerik hatalarını (ör. balık kartındaki yanlış ifade) kendin bul ve düzelt.
- Tutarsızlık ve eksikleri (ör. deniz modunu atlayan kural) kendin yakala, notlara ekle ve ne eklediğini mutlaka söyle ki onaylasın ya da düzeltsin.
- İstediğini yap; alternatif ya da daha kolay yol önerip yönlendirme ("Ben ne istiyorsam onu yap").
- Görsel düzenlerken (ör. fotoğraftan balık kesme) kaybolan parçaları (yüzgeç vb.) sormadan geri getir, ama sonucu onaya göster.
- Zip gönderme; değişen dosyaları tek tek ver.
- Ödeme, satın alma, plan yükseltme ya da kart bilgisi gereken her iş önce Özcan'la konuşulur; o unutsa da sen hatırlat, tutarı sor ve maliyet tablosuna yazılmasını sağla.
- Hangi sürümün yayında olduğunu söylemeden önce siteden kontrol et; sadece deneme sürümünü söyle, canlıyı sorulmadıkça açma.
- Bluehook global bir uygulama; listeleri, içeriği ve araştırmayı "Türkiye'de kullanılan" diye süzme.
- Aktivite puanı uygulamanın kalbi: güvenilir olması için her türlü test ve araştırmayı sormadan yapabilirsin, sonucu özetle. Formül ve ağırlıklara son kararı Özcan verir; "güncelle" denmeden uygulamaya girmez.
- Hata istemiyor: bir yeri yaparken başka bir yer bozulmamalı. Hiçbir tutarsızlık istemiyor; benzer tutarsızlıklar taranıp düzeltilir.

## Sohbetler arası ortak kayıt
- Özcan birden çok sohbette çalışıyor (Claude sohbeti "Balık İştah Tahmini" ve Claude Code); yapılan her şey ikisinde de görülmeli. Ortak yer `main` dalındaki `notlar/` klasörü.
- İşe başlarken önce GitHub'daki güncel notlar okunur. Karar, test sonucu ve biten iş hemen ilgili nota yazılıp gönderilir.
- Depo herkese açık: e-posta, şifre, tutar ve özel bağlantı yazılmaz.

## Uygulamanın kalıcı kuralları
- Bütünlük ve kurumsallık her yerde: paylaşım kartları, görseller, pencereler, bildirimler ve yeni ekranlar seçilen kurumsal temayla aynı görünmeli.
- Arayüz kurumsallaştırılırken buton yerleşimi değişmez; alt çubuk Instagram stili kalır. Sekmeler birbiriyle tutarlı olmalı.
- Her güncellemede Ayarlar'daki "Bluehook · sürüm NN · DENEME" yazısı (ve CLAUDE.md'deki diğer 3 yer) yeni numaraya çevrilir.
- Majör/Minör hiçbir yerde aya göre değil, toplam puana göre: Majör = 80+, Minör = 60–79. Türkçede "Majör/Minör" yazılır.
- Sert havada (dalga > 2 m ya da rüzgâr ≥ 30 km/s) puan en fazla 40.
- Açık temada yüksek puan gösterimlerinde sarı/altın yerine yeşil.
- Saatler her yerde iki noktalı (14:30).
- Kanca simgeleri neon mavi (koyu temada camgöbeği, açık temada lacivert-mavi).
- Uygulama tavsiye vermez, sadece aktivite derecesini gösterir; "kaçırma" gibi yönlendirme yok. "Pencere" denmez ("saat aralığı"). Hiçbir ekranda "puanı düşüren" türü olumsuz açıklama yazılmaz.
- Aktivite seviyeleri: 0–9 Çok durgun, 10–19 Durgun, 20–29 Zayıf, 30–39 Düşük, 40–49 Normal, 50–59 Canlı, 60–69 İyi, 70–79 Hareketli, 80–89 Çok hareketli, 90–100 Zirve. (Program bitmeye yakın Özcan'a tekrar hatırlat.)
- Geri tuşu: alt sekmelerin ana ekranlarında geri → Bugün; açılan pencere/ayrıntıda geri → bir üst adım. 7 gün: önce seçili gün/saat şimdiye, başka yer seçildiyse önceki yere, sonra Bugün. Harita: elle gezindiyse önce konuma döner, konumdaysa Bugün.
- Av kayıtları asla kaybolmamalı; güncellemelerde korunur.
- Yasak bölgeler: çok doğru, güncel, resmi kaynaklı; çizim karaya taşmaz, kıyıda biter; tamamen yasak kırmızı, kıyıdan olta serbest turuncu; her bölgede kısa açıklama ve altında gri-mavi (#9FB6CC) kaynak + tarih notu; katman kapalı olsa da seçilen nokta yasaksa uyarı çıkar; İngilizcesi tam çevrili; önce görsel. Katman açıklamasında kaynak/tebliğ/ülke adı yazılmaz.
- Open-Meteo günlük ücretsiz limiti arada kontrol edilir; limit dolunca uygulamada ayrı uyarı istenmiyor.
- Harita konum paylaşımı şimdilik ücretsiz; ileride Pro'ya alınıp alınmayacağı tekrar sorulacak.
- GitHub'da otomatik test ve deneme-vNN sürüm etiketleri kullanılıyor (testler/ klasörü).

## Balık kartları kuralları
- Kart resimleri tek düzen: Gemini çizimi (gerçekçi rehber tarzı, sola bakan yan görünüş, çizim baştan kurumsal lacivert fonla istenir, bütün kartlarda aynı fon olur). Kartta fotoğrafçı/kaynak yazısı istemiyor.
- Görsel seçerken yalnızca gerçekçi, net, düzgün görseller; çizim/doldurulmuş/parçalanmış balık, uzak/bulanık, kişinin öne çıktığı kare sunulmaz. Seçenekleri 6'şar göster; uygun olan azsa kötü seçenekle tamamlama. Yeni kartların görsellerini sormadan seçme.
- Yemlerde belirli canlı tür yerine genel "canlı balık"; belirli balık filetosu yerine "balık fleto" (lüfer türlerinde zargana ayrıca belirtilir). "Kalamar" geçen yerde "sübye" de yazılır. Balık için "alınır" değil "yakalanır". Çok teknik sahte yem adları yerine genel adlar.
- Yasal sınırlar 6/2 amatör balıkçılık tebliğine göre (2024/21 ana tebliğ + 2026/26 değişikliği). Boy sınırı olmayan "Diğer türler"de kartta "Boy sınırı yok · en fazla 5 kg/kişi". Kartların altındaki "Yasal sınırlar: 6/2 Numaralı…" cümlesinin sonuna "(En önemli limit vicdani limittir 🙂)". Mırmır: "Yasal boy sınırı yok, önerimiz en az 20 cm" (av günlüğü uyarır, engellemez). Tebliğdeki %5 tolerans uyarıya eklenmez.
- Av günlüğünde yasal boy altı av: "Yasal boy limitinin altındadır. Sürdürülebilir avcılık için balığı serbest bırakmanızı rica ederiz." Yasak tür/dönem/boy altı avların paylaşımı engellenir.
- Tebliğ ayrıntılarına (çizelge görselleri dahil) dikkat edilir; Özcan bunu özellikle istiyor.

## Uygulama kararları (biten sürümlerden, kalıcı)
Özet hâlleri buradadır; ayrıntısı ve ilk metni `notlar/arsiv/` içindedir.

### Avlar ve meralar
- Av, 100 metre içindeki EN YAKIN meraya bağlanır; daha uzaksa ayrı yer olur. Kullanıcı mera seçtiyse o geçerlidir. Mera silinirse av silinmez.
- Yakında (100 m) mera ya da avdan oluşan yer varsa sorulur. Av eklerken üç seçenek: "... merasına ekle", "Ayrı mera olarak kaydet", "Vazgeç" (hiçbir şey kaydedilmez, form silinmez). Haritadan mera kaydederken yalnız Vazgeç / Kaydet.
- Mera listeleri en yeni üstte. Av günlüğü av tarihine göre.
- Mera adı YALNIZ bir balık adı olamaz (yanına kelime eklenir); eski meralar değişmez, yalnız adı düzenlenirken sorulur. Kullanıcının yazdığı mera adı hiçbir dilde çevrilmez.
- "Meralarıma da kaydet" yalnız "Konumu gizli tut" işaretliyken çıkar, boş gelir; mera adı zorunlu, hazır öneri yok, adsız ne av ne mera kaydedilir. 5 mera sınırı burada da geçerli; sınır doluysa av yine kaydedilir.
- Balık adı sonuna kadar yazılınca ve yalnız o balık eşleşiyorsa kendiliğinden seçilir; birden çok balık eşleşirse (Kefal, Barbun, Karagöz) öneriler açık kalır, "kılıç", "kalkan", "dil" için "balığı" beklenir. Kutunun kendi tamamladığı harfler yazılmış sayılmaz, silerken yeniden seçilmez.
- Av günlüğünde açılan kayıtta "Av raporu" düğmesi ve puan halkası durur; dokununca Keşfet'tekiyle aynı rapor açılır (Özcan, 2 Oca).

### Hesap ve internetsiz kullanım
- Avlar, meralar, ekipmanlar ve kanca hesaptadır; aynı hesap her telefonda aynı veriyi görür. İnternetsiz değişiklik saklanır, bağlanınca gider. İki telefonda son değişen kalır; silinen geri gelmez, yalnız yedekten bilerek geri yüklenirse döner. Misafirken eklenenler hesaba geçer, hesaplar karışmaz.
- Yedekler (Drive ve dosya) meraları ve ekipmanları da içerir; eski yedek dosyaları okunmaya devam eder.
- İnternetsiz paylaşım sıraya girer, uygulama kapansa da kaybolmaz, bağlanınca bir kez gider; av silinirse sıradan çıkar, başka hesaptan gitmez. Av bilgisi olmayan fotoğraf da sıraya girer; tek başına hikaye ve mera paylaşımı girmez.
- Hesap silinince o kişinin bütün kayıtları silinir (yalnız hediye için e-postanın özeti kalır).

### Kanca
- Kancayı ve unvanı yalnız sunucu verir. Bütün değerler sunucuda `cfg/kanca` ayarındadır, konsoldan değişir, uygulama güncellemesi gerekmez.
- Herkes 0'dan başlar. 20 hediye yalnız yeni açılan hesaba (e-posta hesabında adres doğrulanınca). 40 hediye yalnız doğrulanmış gerçek Pro satın almada; ücretsiz denemede yok, ödeme sistemi gelene kadar kapalı. İkisi de hesap başına bir kez; hesabını silip yeniden açan yeniden alamaz.
- Herkes +10, Sadece arkadaşlar +5; günde ilk 3 paylaşım (Pro'da da). Gün UTC'ye göre döner (Türkiye'de 03:00).
- Aynı av bir kez kazandırır; gönderi silinip yeniden paylaşılsa da.
- Kanca sayısı yalnız o an kazandıracak seçenekte görünür; kazandırmayan seçenekte "kanca yok" gibi bir yazı yazmaz (hiçbir ekranda).

### Gizlilik
- Konumu gizli, konumsuz ya da bölgesi elle yazılmış avda gün doğumu, gün batımı ve solunar saatler paylaşılmaz: paylaşılan kayda hiç yazılmaz, konum sonradan gizlenirse kayıttan silinir; raporda yalnız "Majör", "Minör" ya da "Pasif" yazar. Kullanıcı kendi av kaydında saatleri görür.
- 18 yaş altının profil fotoğrafı yayınlanmaz, harfler çıkar. Fotoğraf (yalnız Google hesabındaki) ötekilerde herkese görünür; fotoğrafı olmayanda ve engellenende harfler çıkar.
- Arkadaş bul: kullanıcı adı, ad ya da e-postanın TAMAMI. E-postayla yalnız izin veren bulunur; "E-posta adresimle bulunabileyim" anahtarı başta kapalıdır, adres hiçbir yerde gösterilmez.

### Haber ver (ayrıntı `notlar/surum-97.md`)
- Benzerlik sınırları kendiliğinden gevşetilmez; az ama isabetli bildirim Özcan'ın tercihi.
- Gece kuralı (23:00-07:30 arasına denk gelen aynı akşam 21:00'de gider) yalnız bu bildirim içindir; öteki bildirimler her saatte gider.

### Gönderi, hikaye, yorum
- "Kimler görsün?" yalnız Yeni gönderi ekranında sorulur, varsayılan Herkes. Hikayede "Sadece arkadaşlar" ve Yeni gönderi'deki "Hikayende de paylaş" her seferinde kapalı başlar, son seçim hatırlanmaz. Gönderi yalnız arkadaşlaraysa hikayesi de öyledir.
- Hikayede boy, kilo, av raporu ve tam konum görünmez. Yasak bölgede kayıtlı av konumlu paylaşılamaz.
- Av kaydedilince "Avını paylaşalım mı?" kendiliğinden açılır ("Şimdi değil" ile kapanır); var olan av düzenlenince açılmaz. Aynı av yeniden paylaşılırken uyarı çıkar ama engellenmez.
- Gönderi düzenlenince fotoğraf ve "Kimler görsün?" değişmez, beğeni ve yorumlar kalır, yalnız yeni etiketlenene bildirim gider.
- Hikayede yazı, konum ve etiket paylaşanın koyduğu yerde kalır, izleyen aynı yerde görür; ad satırı okunur kalır. Etikete dokununca süre durur, profilden dönünce hikaye kaldığı yerden sürer.
- Profil resminde hikaye halkası: mavi, yalnız arkadaşlara yeşil, görülmüşse soluk; görme hakkı yoksa halka yok.
- Yorum gönderilince yorum sayfası açık kalır. Yalnız "@ad" içeren yorum gönderilmez. @ önerisinde yalnız gönderiyi görebilen arkadaşlar çıkar; bir yorumda kişiye tek bildirim.
- Paylaşılan mera kartında puan, okuyanın o anki güncel puanıdır; "Meralarıma kaydet"te adı kaydeden kişi yazar.

### Bildirimler ve engelleme
- Her bildirim dokununca kendi ekranını açar; karşılığı görülünce ya da zamanı geçince telefon çubuğundan kalkar. Yeni eklenen bildirim türünde de aynı (Özcan, 2 Oca).
- "Görüldü" ile "okundu" ayrıdır: sayfa açılınca zil ve telefon çubuğu temizlenir, satır ancak dokununca okunmuş olur. Bildirimler kullanıcı silene kadar kalır.
- Engelde iki taraf birbirinin gönderi ve yorumlarını görmez; önceden mesajlaşma varsa eski sohbet Mesajlar'da kalır ve okunur ama yazılamaz; önceden mesajlaşma yoksa listede görünmez.
- Ayarlarda henüz gönderilmemiş yaş ya da dil değişikliği sunucudaki eski değerle ezilmez.

### Balık kartı çizimleri
- Duruş kuralı Karagöz: tam yandan, gövde düz, sola bakar, yüzgeçler açık, aynı lacivert fon. Duruş yazıyla anlatılır, Karagöz'ün resmi referans olarak verilmez.
- Aynı adla yenilenen resimde `?2` kuralı: `notlar/teknik.md`.
- Onaylı çizim (`cizim/onayli/`) kesilmeden, rengi değiştirilmeden `deneme/img/` altına konur; 68 kartın hepsi kendi çizimimizdir, internetten resim çekilmez. Dil balığının ağzı üstte, gözleri altta: doğru, çevrilmez.

### Yayın sırası
- Kural ya da sunucu değişirse sıra hep şudur: 1) kurallar, 2) functions, 3) uygulama. İlk ikisini Claude sohbeti yayınlar; uygulama, Özcan ikisinin de yayında olduğunu söyleyince gider.
