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
- Kart resimleri tek düzen: Gemini çizimi (gerçekçi rehber tarzı, sola bakan yan görünüş, kirli beyaz fonla üretilip kartta ortak fon). Kartta fotoğrafçı/kaynak yazısı istemiyor.
- Görsel seçerken yalnızca gerçekçi, net, düzgün görseller; çizim/doldurulmuş/parçalanmış balık, uzak/bulanık, kişinin öne çıktığı kare sunulmaz. Seçenekleri 6'şar göster; uygun olan azsa kötü seçenekle tamamlama. Yeni kartların görsellerini sormadan seçme.
- Yemlerde belirli canlı tür yerine genel "canlı balık"; belirli balık filetosu yerine "balık fleto" (lüfer türlerinde zargana ayrıca belirtilir). "Kalamar" geçen yerde "sübye" de yazılır. Balık için "alınır" değil "yakalanır". Çok teknik sahte yem adları yerine genel adlar.
- Yasal sınırlar 6/2 amatör balıkçılık tebliğine göre (2024/21 ana tebliğ + 2026/26 değişikliği). Boy sınırı olmayan "Diğer türler"de kartta "Boy sınırı yok · en fazla 5 kg/kişi". Kartların altındaki "Yasal sınırlar: 6/2 Numaralı…" cümlesinin sonuna "(En önemli limit vicdani limittir 🙂)". Mırmır: "Yasal boy sınırı yok, önerimiz en az 20 cm" (av günlüğü uyarır, engellemez). Tebliğdeki %5 tolerans uyarıya eklenmez.
- Av günlüğünde yasal boy altı av: "Yasal boy limitinin altındadır. Sürdürülebilir avcılık için balığı serbest bırakmanızı rica ederiz." Yasak tür/dönem/boy altı avların paylaşımı engellenir.
- Tebliğ ayrıntılarına (çizelge görselleri dahil) dikkat edilir; Özcan bunu özellikle istiyor.
