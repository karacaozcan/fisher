# Sürüm arşivi (deneme sürümleri)

Neyin hangi sürümde yapıldığını bulmak için. Kod geçmişi için git log ve deneme-vNN etiketleri.

- v24–v39: balık kartları (tür bilgileri, tebliğ sınırları, görseller), Ayarlar (temalar, birimler), av günlüğü yedekleme. v39 eski canlı sürüm.
- v40–v49: yedekleme, konum isteğe bağlı av kaydı, Topluluk önizleme, Pro ekranı (3 gün kartsız + 4 gün Google Play denemesi), tanışma listesi, yasak tür/boy altı paylaşım engeli, av raporu, Google haritası ve katmanlar (rüzgâr çizgileri, 6/2 tebliği yasak alanları), saat kaydırma, unvanlar, yaş sorusu, şikâyet/engelle, Öneri gönder, logo seti. v49 canlıda.
- v50–v55: hesap (Google/e-posta, kullanıcı adı, hesap silme), Bluehook adı, av ve fotoğraf eşitleme (Firestore/Storage), mavi kanca, yer adı.
- v56–v61: yeni Bugün tasarımı, açık tema, 7 gün saatlik eğri, yağış sınıfları, geri tuşu sistemi, paylaşım kartı (filigran, bluehook.app), ağırlık g/kg.
- v62–v63: çıkış sorusu, 7 gün/Harita geri tuşu, "↺ Şimdi", Seçilen nokta kutuları, tahmini akıntı puana girdi, APK paylaşımı telefonun paylaşım penceresine.
- v64: Google sabit harita ile paylaşım kartı, "+ Av kaydet", yeni av formu (tek fotoğraf, yasal boy uyarısı ve onay penceresi).
- v65–v69: harita veri tekrar deneme, KKTC/Güney Kıbrıs/Yunanistan/İtalya yasak bölgeleri (kaynak notu, İngilizce), son konumla açılış, yasak uyarısı kapatılabilir.
- v70–v73: levrek/kefal çizimleri, yeni alt çubuk (Bugün · Keşfet · Av ekle · Balıklar · Profil), Meralarım, pull-to-refresh, İspanya/Mısır/Fas yasak bölgeleri, Topluluk → Keşfet, hikaye satırı (örnek), Güneş kartı hava efektleri.
- v74: kurumsal açık tema, Güneş/Ay pencereleri, Keşfet tek akış.
- v75: Majör/Minör her yerde puana göre (80+/60–79), Meralarıma kaydet, Konum paylaş akışı, Zamanı kaydır, mera tahmin penceresi, yeni sürüm uyarısı. APK Bluehook ve Bluehook Pro ayrı.
- v76 + APK 1.5: yasak bölgeler kıyıdan kesildi, bulutlu hava kuralı, en iyi saat sonraki 24 saat, logo 3, arkadaş bul/istek/mesaj, telefon bildirimi.
- v77 + APK 1.6: takip, engelleme, yorumlar + 21 emoji, küfür filtresi, ?plan=free/pro, ücretsizde 5 mera, Pro mera puanı bildirimi.
- v78: Keşfet gerçek akış (Firestore), genişletilmiş küfür filtresi.
- v79: hikaye resmi ekrana sığar, arkası bulanık.
- v80 + APK 1.7: uygulama kapalıyken telefon bildirimi (FCM + Cloud Functions), sert hava uyarısı (bulunduğu yer + 30 km meralar).
- v81: sert havada puan en fazla 40; nehir debisi kuralı ve 9 hücreden en büyük debi; deniz verisi yoksa "—"; açık temada yeşil.
- v82: Profil › Ekipmanlar (Kamış/Makine/İp/Yem, olta setleri, marka önerileri); Av ekle'de av disiplini ve ekipman/set; tanışma 11 disiplin; harita seçilen nokta; sert hava kutusu gün gün; yasak alanlar açıklaması kaynaksız.
- v83: ekipman model önerileri (Shimano/Daiwa/Veret surf-spin-LRF), boy cm, atış ağırlığı aralık, Tip alanı, Aksiyon/Parça kaldırıldı.
- v84: makinede tür/dişli oranı, ipte kullanım/dayanım/uzunluk kalktı; Av ekle'de set tek satır + ok ile ayrıntı penceresi; arkadaş ekleme ücretsiz, ücretsizde günde 20 mesaj ve 3 paylaşım; Keşfet bulanıklığı kalktı; yeni gönderi kartı (puan rozeti, büyük kalp/yorum, beğenenler, çift dokunuşla beğeni); yorum silme; "Takip ediliyor" çerçeveli; başka kullanıcının profil sayfası; Bildirimler'de istek/kabul/takipçi/mesaj; çıkıştan sonra Hesabım düzeltildi; masaüstünde sohbet ortada; kendi hikayende "Daha fazla" menüsü.
- v85 (27 Ara): aynı telefonda hesap değişince veriler ayrılıyor (çıkışta o hesap adına saklanır, giriş ekranı açılır); yorumlarda "Yanıtla" (girintili); bildirimden gönderiyi açma; gerçek gönderilerde yorum "Sil" düzeltmesi. Sunucu: yanıt bildirimi yalnız cevap verilen kişiye (onCmtP/onCmtF deploy edildi).
- v86 (27 Ara, Claude Code): gerçek fotoğraflı hikayeler (takipçilere ya da sadece arkadaşlara, 24 saatte silinir; görenler/beğenenler, Mesajlar'a düşen yanıt, bildirimler, "Daha fazla" menüsü, hikaye ayarları; paylaşım için giriş + doğrulanmış e-posta). Kurallar kurallar/ klasöründe.
- v87 (27 Ara): karşılıklı test düzeltmeleri (kapatılan ekran kendiliğinden açılmıyor, engelde gönderi/yorum gizli, mera kartı ayrıntısı, arkadaşlıktan çıkar).
- v88 (28 Ara): hikaye düzenleme (yazı, konum, @etiket, arka fon; sürükle, büyüt, döndür, çöpe at); gönderi Düzenle → Yeni gönderi (kırp, yazı, arka fon, açıklama, etiket, konum, av bilgisi isteğe bağlı, önizleme); etiketlenen kişi "Hikayene ekle"; Keşfet'te her kaydırmada tek gönderi, yorumlar alttan açılır; "Mesaj yaz" düğmesi; herkese mesaj, tanımadığından gelen "Mesaj istekleri"ne düşer; arkadaş olunca karşılıklı takip; kişi profili Gönderiler/Avları/Setleri; kendi hikayenden arkadaşların hikayesine geçiş; sohbette hikaye bağlantısı uygulamada açılır; mesajlaşma 18+ (sunucuda da).
- v89 (28 Ara, hazır; yayın onayı bekliyor): v88 karşılıklı test düzeltmeleri. Hikayede yazı/konum/etiket bütün ekranda gezer, bırakınca üstteki adın ve alttaki mesaj kutusunun dışına oturur; düzenleme düğmelerinde yalnız işaret; kişi etiketinde oklu balon ve profilden hikayeye dönüş; halkada "+" ile ikinci hikaye. Gönderide gerçek kırpma ekranı, "Gönderiyi düzenle"; "Avını nerede paylaşalım?" (Keşfet / Hikaye / Başka uygulama), "Bu avı daha önce paylaştın" uyarısı, her av bir kez kanca (av kaydında `kn`), günde 3 kanca kazandıran paylaşım; yorum gönderilince kutu boşalır. Bildirimler: Yeni / Daha önce, sola kaydırınca Sil, Tümünü sil, kayıtlar silinene kadar kalır. Gönderilen arkadaşlık isteğini geri alma. Sunucu ve kurallar da değişti (deploy sırası bekleyen-isler.md). Testler: `testler/test_v89.py`.
