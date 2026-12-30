# Test notları

Özcan ile Claude sohbetinde yapılan canlı testlerin bulguları. Yeni test bulguları bu dosyaya eklenir. Özcan "düzelt/güncelle" demeden kod değişmez; düzeltilen madde [x] yapılır ve sürümü yazılır.

## v86 karşılıklı test — 27 Ara 2026 (Claude = @claude web, Özcan = @bluefisher telefon)

### Özet liste (adım · beklenen · olan · hata)
| # | Adım | Beklenen | Olan | Hata mesajı / not |
|---|---|---|---|---|
| 1 | Takibi bırak / takip et | Çalışsın, bildirim gitsin | Çalıştı, bildirim geldi | — |
| 1 | Arkadaşlıktan çıkar | Profil ⋯ menüsünde olsun | Yok | Menüde sadece Şikâyet et, Engelle, Vazgeç |
| 1 | Arkadaşlık isteği + kabul (engel sonrası) | İstek gelsin, kabul edilsin, bildirim gitsin | Çalıştı | İstek ekranı canlı güncellenmiyor; Bildirimler'de "Şimdilik bildirim yok" da görünüyor |
| 2 | Mesaj (iki yön) | Anında gelsin, bildirim gitsin | Çalıştı | Bildirimden açılış 1–2 sn gecikmeli |
| 2 | Mera gönder (iki yön) | Kart gelsin, dokununca mera açılsın | Kart geldi; dokununca bir şey açılmıyor, sadece Yol tarifi çalışıyor | Taslak gösterildi (detay penceresi) |
| 3 | Özcan hikaye paylaşır | Paylaşılsın | Paylaşılamadı | "Paylaşılamadı. İnternetini kontrol edip tekrar dene." — konsol: storage/unauthorized, stories permission-denied |
| 4 | Claude hikaye paylaşır + menü | Paylaşılsın | Paylaşılamadı (aynı hata) | 3 ve 4 kurallar yüklenene kadar test edilemez |
| 5 | Yorum + Yanıtla (iki yön) | Girintili yanıt, sadece yanıtlanana bildirim | Çalıştı, bildirim doğru gönderiyi açtı | Claude'un Bildirimler listesinde "yanıt verdi" yok; tek başına "@ad" yanıtı engellenmiyor; isim/@etiket profile götürmüyor; 3. hesap olmadan "sadece yanıtlanana" ölçülemedi |
| 6 | Engelle | İki taraf birbirini görmesin | Takip/arkadaşlık kalktı, mesaj listesinden çıktı | Engelleyince Bildirimler'e atlıyor; eski bildirim satırı kalıyor; gönderi ve yorumlar iki tarafta da görünmeye devam ediyor |
| 6 | Engeli kaldır | Ayarlar › Engellenenler'den kalksın | Kalktı | Eski sohbet ancak arkadaş olunca geri geldi |

### Kararlar ve istekler (Özcan)
- [x] Sohbetteki mera kartına dokununca alttan detay penceresi açılsın: ad, konum, gönderen/saat, puan, 24 saat grafiği + en iyi saat, rüzgâr/dalga/su/ay, Haritada göster, Yol tarifi, Meralarıma kaydet. (Taslak gösterildi, son onay bekliyor.) — v87
- [x] "Meralarıma kaydet"e basınca kaydeden kişi başlık yazabilsin; gönderenin verdiği ad hazır gelsin. — v87
- [x] Paylaşılan mera kartındaki puan, mesajı okuyan kişinin o anki güncel puanı olsun (şu an gönderim anındaki puan sabit: aynı yer 51 ve 54). — v87
- [x] Engelde eski sohbet (önceden mesajlaşma varsa) Mesajlar'da kalsın, eski mesajlar okunsun; yazı kutusu yerine "Bu kişiye mesaj gönderemezsin" ya da "Mesaj alamazsın". Mesajlaşma yoksa listede görünmesin. — v87
- [x] Engelde iki taraf birbirinin gönderi ve yorumlarını görmesin. — v87
- [x] Yorumdaki kişi adı ve "@ad" etiketi tıklanınca profil açılsın. — v87
- [x] Profil ⋯ menüsüne "Arkadaşlıktan çıkar" eklensin. — v87
- [ ] Bildirimden açılışta ilk ekranı atlayıp doğrudan hedef sayfa açılsın (1–2 sn gecikme).

### Hatalar
(v87 notu: yoruma yanıtın Bildirimler listesine düşmesi sunucu işi; bildirimden açılış gecikmesi APK işi; Arkadaş bul canlı güncelleme v87'de birlikte denenecek.)
- [x] ENGELLEYİCİ: Hikaye paylaşma/okuma çalışmıyor. Firebase Storage kuralı `stories/{uid}/...` yazmaya izin vermiyor (`storage/unauthorized`); Firestore kuralı `stories` (+ v/l/r alt koleksiyonları) okumaya izin vermiyor (`permission-denied`). Kod v86'da var, kurallar deploy edilmemiş. — hikaye kuralları Firebase'e eklendi (27 Ara 23:31)
- [x] Yetki hatasında "İnternetini kontrol et" denmesin; doğru mesaj çıksın. — v87
- [x] Sadece "@ad " içeren yanıt gönderilebiliyor (koda göre); engellensin, "Bir şey yaz" uyarısı çıksın. — v87
- [x] Yoruma yanıt gelince yanıtlanan kişinin uygulama içi Bildirimler listesine satır düşmüyor (telefon bildirimi geliyor). — v88
- [x] Engelledikten sonra uygulama kendiliğinden Bildirimler sayfasına geçiyor; Keşfet'te kalmalı. — v87
- [x] Engellenen kişinin eski bildirim satırı ("takip etmeye başladı") Bildirimler'de kalıyor. — v87
- [x] Mesajlar listesi sadece arkadaşları gösteriyor: arkadaşlık kalkınca geçmiş sohbet kayboluyor, arkadaş olunca geri geliyor. — v87
- [ ] Arkadaş bul ekranı açıkken istek kabul edilince "İstek gönderildi" canlı olarak değişmiyor. Çıkıp tekrar girince "Mesaj"a dönüyor. Özcan: kabul edilir edilmez, ekrandayken otomatik görünmeli.
- [x] Bildirimler'de bildirim varken altta "Şimdilik bildirim yok…" metni de görünüyor. — v87
- [x] Bildirimler sayfası canlı güncellenmiyor: yeni takip bildirimi ancak sayfa yenilenince göründü. — v87

### Ham test günlüğü
## Adım 1 — Takip / arkadaşlık
- Başlangıç: zaten arkadaş + karşılıklı takip (26 Ara testinden).
- Takibi bırak: çalıştı ("Geri takip et" çıktı, Takip 0).
- HATA/EKSİK: Profil ⋯ menüsünde "Arkadaşlıktan çıkar" yok (sadece Şikâyet et, Engelle, Vazgeç). Arkadaşlıktan çıkmanın hiçbir yolu yok. Taslakta vardı.
- Takip et (profilden): çalıştı, "✓ Takip ediliyor" çerçeveli.
- Takip bildirimi: Özcan'ın telefonuna geldi (OK).
## Adım 2 — Mesaj ve mera
- Gözlem (Özcan): telefon bildirimine basınca ilgili sayfa 1-2 sn sonra açılıyor. Uygulama önce açılıp sonra sayfaya gidiyor; iyileştirilebilir (bildirimden gelince ilk ekranı atlayıp doğrudan hedef sayfayı açmak).
- Claude → Özcan mesaj gönderildi (23:03). Masaüstünde sohbet artık ortada (v84 düzeltmesi OK).
- Claude → Özcan mera gönderildi (Muratpaşa, puan 51, "Yol tarifi").
- Özcan → Claude mesaj geldi ('Mesajın geldi', 23:04), anında göründü (OK).
- EKSİK (Özcan sordu): sohbetteki mera kartına dokununca hiçbir şey açılmıyor; sadece "Yol tarifi" var. Karta dokununca mera ayrıntısı açılmalı (o yerin puanı, 24 saat, hava/deniz, haritada göster, Meralarıma kaydet), yol tarifi ayrıca kalmalı.
- Özcan → Claude mera geldi (Muratpaşa, puan 54, 23:06), anında göründü (OK). Bende de karta basınca hiçbir şey açılmıyor — iki tarafta da aynı eksik (doğrulandı).
- Gözlem: aynı yer (Muratpaşa) iki kartta farklı puan (51 ve 54). Gönderim saatindeki puan olabilir; kartta puanın ne zamana ait olduğu yazmıyor. KARAR (Özcan): paylaşılan mera kartındaki puan, mesajı okuyan kişinin baktığı andaki güncel puan olacak (gönderim anındaki sabit puan değil). Kart ve detay penceresi her açılışta puanı yeniden hesaplamalı.
- Taslak gösterildi: karta dokununca alttan açılan pencere (ad, konum, gönderen/saat, puan rozeti, 24 saat çubukları + en iyi saat, rüzgâr/dalga/su/ay, Haritada göster, Yol tarifi, Meralarıma kaydet). Onay bekleniyor.
- İSTEK (Özcan): "Meralarıma kaydet"e basınca kaydeden kişi meraya kendi başlığını yazabilsin (gönderenin adı öneri olarak dolu gelsin, değiştirilebilsin).
## Adım 3 — Özcan'ın hikayesi
- HATA (ENGELLEYİCİ): Hikaye paylaşılamıyor, iki tarafta da aynı. Özcan telefonda iki kez denedi: "Paylaşılamadı. İnternetini kontrol edip tekrar dene." Claude web'de "Sadece arkadaşlar" ile denedi, aynı hata.
  - Konsol: `foto storage/unauthorized` → `hikaye paylaş foto`. Firebase Storage kuralı `stories/{uid}/...` yoluna yazmaya izin vermiyor.
  - Açılışta: `hikaye permission-denied`, `hikayem permission-denied`. Firestore kuralı `stories` koleksiyonunu okumaya izin vermiyor.
  - Sonuç: v86 hikaye kodu yayında ama Firestore ve Storage kuralları (stories + alt koleksiyonlar v/l/r) Firebase'e yüklenmemiş. Sorun internet değil.
  - Ek: Hata mesajı yanıltıcı. Yetki hatasında "İnternetini kontrol et" denmemeli.
- Adım 3 ve 4 (hikaye beğeni/yanıt/görenler/ayarlar/sil) kurallar yüklenene kadar test edilemiyor.
## Adım 5 — Yorum ve Yanıtla
- Claude, Özcan'ın Minekop 57 cm gönderisine yorum yazdı (23:11). Yorum hemen göründü, sayaç 1 oldu (OK). Kendi yorumunda "Sil" var (OK). Kendi yorumunda "Yanıtla" yok (beklenen).
- Özcan sordu: "Yanıtla"ya basınca kutuya "@claude " geliyor. Hiçbir şey yazmadan gönderirse ne olur? Koda göre içi boş bir yanıt olarak gidiyor ve gönderinin altında herkese görünüyor ("@claude" tek başına). EKSİK: sadece @ad içeren yorum gönderilmemeli, "Bir şey yaz" uyarısı çıkmalı. (Canlı test edilmedi.)
- Özcan onayladı: yorumda sadece kişinin yazdığı görünür. "Adım 5:" metni test için Claude'un kendi yazdığı yazı.
- Claude'un yorumu için Özcan'ın telefonuna bildirim geldi (OK).
- Özcan, Claude'un yorumuna "Yanıtla" ile "@claude teşekkür ederim" yazdı. Yanıt Claude'da hemen, girintili olarak yorumun altında göründü (OK).
- EKSİK: Claude'un uygulama içi Bildirimler listesinde "bluefisher yorumuna yanıt verdi" satırı yok. Listede sadece 1 gün önceki "arkadaşlık isteğini kabul etti" ve "takip etmeye başladı" var. (Web hesabı olduğu için telefon bildirimi test edilemez; liste de boş.)
- Claude, Özcan'ın yanıtına "Yanıtla" ile "@bluefisher Rica ederim, rastgele!" yazdı (23:14). Aynı dizide göründü (OK).
- Claude'un yanıtları ("Rica ederim", "Bildirim testi 2") için Özcan'ın telefonuna bildirim geldi. Basınca doğru gönderinin yorumları açıldı (OK).
- Not: "Bildirim sadece yanıt verilen kişiye mi gidiyor?" sorusu iki hesapla tam test edilemez. Üçüncü bir hesap gerekiyor (gönderi sahibi ≠ yorumcu ≠ yanıtlayan).
- Özcan kendi gönderisine etiketsiz genel yorum yazdı ("Çok güzel avdı"). Claude'da hemen, ayrı satır olarak (girintisiz) göründü, sayaç 5 oldu (OK). Etiketsiz yorumu herkes görüyor.
## Adım 6 — Engelle / engeli kaldır
- Claude, gönderi ⋯ menüsünden "bluefisher adlı kullanıcıyı engelle" → onay penceresi ("Arkadaşlığınız ve takipleriniz kalkar...") → Engelle. "bluefisher engellendi." bildirimi çıktı (OK).
- HATA: Engelledikten sonra uygulama kendiliğinden Bildirimler sayfasına geçti (Keşfet'te kalmalıydı).
- HATA: Bildirimler'de engellenen kişinin eski satırı ("ozcan karaca seni takip etmeye başladı") hâlâ görünüyor; gizlenmeli. ("arkadaşlık isteğini kabul etti" satırı kalktı.)
- HATA: Engelledikten sonra bluefisher'ın gönderileri Claude'un Keşfet'inde hâlâ görünüyor (yorumları, "+ Takip et", "Yanıtla" dahil). Engellenenin gönderi ve yorumları gizlenmeli. (Sayfa yenilenmeden kontrol edildi.)
- Takip düğmesi "+ Takip et"e döndü, takip kalktı (OK).
- Özcan tarafı: Profil'deki arkadaş/takip listelerinde claude artık görünmüyor (OK, takip ve arkadaşlık kalktı).
- Özcan tarafı: Mesajlar listesinde claude sohbeti artık görünmüyor; mesaj atılamıyor (OK).
- Soru (Özcan): engellenenler listesi nerede? → Ayarlar › Engellenenler (onay penceresinde de yazıyor).
- İSTEK (Özcan): Engellense de eski sohbet Mesajlar listesinde kalmalı. Eski mesajlar okunabilmeli, yazma kutusu yerine not çıkmalı. Özcan'ın metni: "Bu kişiye mesaj gönderemezsin" ya da "Mesaj alamazsın" (hangi tarafta hangisi, kodlamada iki tarafa göre ayarlanacak) (Instagram/WhatsApp gibi). Şu an sohbet listeden tamamen kayboluyor (Özcan tarafında, engellenen kişi olarak).
- HATA: Engellendikten sonra Özcan, kendi gönderisinin altında Claude'un yorumlarını ("Adım 5", yanıtlar) hâlâ görüyor. Claude da Özcan'ın gönderi ve yorumlarını görüyor. Engelde iki tarafın birbirinin gönderi ve yorumlarını görmemesi gerekir.
  - Netleştirme (Özcan): Sohbet yalnızca daha önce mesajlaşılmışsa Mesajlar'da kalır. Hiç mesaj yoksa listede görünmez. Gönderi ve yorumlar ise engelde iki taraftan da gizlenir.
- Engeli kaldır: Ayarlar › Engellenenler › "Engeli kaldır" ile tek dokunuşta kalktı, liste "Engellediğin kimse yok." oldu (OK). Onay sorulmadı (kabul edilebilir).
- HATA: Engel kalktıktan sonra Özcan'ın Mesajlar listesinde claude sohbeti geri gelmedi. Oysa daha önce mesajlaşma vardı (26 Ara 16:19–16:21, 27 Ara 23:03–23:06; 2 mera kartı dahil). Sohbet listesi büyük ihtimalle sadece arkadaşları gösteriyor; arkadaşlık kalkınca geçmiş sohbet kayboluyor.
- EKSİK (Özcan): Yorumlarda yorum yapanın adı ("claude") ve yanıttaki "@claude" etiketi tıklanınca o kişinin profili açılmıyor. Her ikisi de profile götürmeli.
## Adım 1 (ertelenen kısım) — Arkadaşlık isteği / kabul
- Engel kalkınca Özcan "claude"u Arkadaş bul aramasında buldu (OK) ve istek gönderdi (23:22).
- Claude'un Bildirimler sayfasında istek hemen göründü: üstte satır + "Arkadaşlık istekleri" kartı (Kabul et / Reddet) (OK).
- GÖRSEL HATA: Aynı sayfada bildirim varken altta "Şimdilik bildirim yok..." yazısı da görünüyor.
- Kabul et → "Artık arkadaşsınız." (OK). Kabulden sonra istek satırı da listeden tamamen kalktı; "arkadaş oldunuz" kaydı kalmıyor (küçük gözlem).
- Kabul bildirimi Özcan'ın telefonuna geldi (OK).
- HATA: Özcan Arkadaş bul ekranındayken kabul geldiği halde ekranda "İstek gönderildi" yazmaya devam etti. Ekran açıkken kendiliğinden "Arkadaşsınız / Mesaj" durumuna geçmeli (canlı güncelleme yok).
- Arkadaş olunca Özcan'ın Mesajlar listesinde eski sohbet geri geldi (OK). Bu, sohbet listesinin sadece arkadaşları gösterdiğini doğruluyor.
- Arkadaş bul: çıkıp girince "Mesaj"a dönüyor. Özcan: kabul edilir edilmez ekranda otomatik değişmeli.
- HATA: Özcan tekrar takip edince "seni takip etmeye başladı" bildirimi Claude'un Bildirimler sayfasında ancak sayfa yenilenince göründü; açık sayfada canlı gelmiyor.

## 28 Ara 03:00 gece kontrolü (v87, kod değişmedi)
- Deneme sitesi: sürüm 87 (sw.js bit-deneme-v87, Ayarlar "sürüm 87 · DENEME") ✓
- Otomatik testler (main üzerinde): test.py, test_ekran.py, test_yanit.py, test_hesap.py, test_v87.py — hepsi geçti ✓
- Chrome, @claude: Keşfet açılıyor, bluefisher'ın hikayesi halkada görünüyor (izlenmedi; sabahki teste bırakıldı). Claude'un kendi hikayesi açılıyor: 1 izleyen, 0 beğeni, "Sadece arkadaşlar" etiketi ✓
- Mesajlar: ozcan karaca sohbeti listede. Mera kartına dokununca pencere açılıyor (canlı puan 59, 24 saat grafiği, rüzgâr/dalga/su/ay). "Haritada göster" Harita'da aynı noktayı 59 puanla seçiyor ✓
- Bildirimler ve Ayarlar açılıyor; "Şimdilik bildirim yok" yazısı bildirimle birlikte çıkmıyor ✓
- Konsol: hata yok (hikaye permission-denied uyarıları kalktı) ✓
- Firebase: Firestore ve Storage kurallarında hikaye blokları duruyor ✓
- Gözlem: Claude'un hikaye ilerleme çubuğu 2 parça gösteriyor; tek hikaye paylaşılmıştı. Sabah kontrol edilecek (eski/boş bir kayıt olabilir).

## 28 Ara sabah: v87 karşılıklı test (Özcan + Claude)
- Hikaye: paylaşma, görme, görenler listesi, beğeni, yanıt, bildirimler (uygulama kapalıyken de), ayarlar, bağlantı, "Gönderi olarak paylaş", silme ✓
- Arkadaş bul: çıkarma, istek, kabul, ekranın kendiliğinden değişmesi, kabul bildirimi ✓
- v88'e alınanlar: kendi hikaye bitince arkadaşa geçiş, "Gönderildi: ad" yazısı, sohbette hikaye bağlantısı, arkadaşta "Takip et" görünmesi, dikey fotoğrafın kırpılması, yoruma yanıtın Bildirimler listesi ✓

## v88 karşılıklı test — 28 Ara 2026 (Claude = @claude web, Özcan = @bluefisher telefon)

(v89 notu: [x] maddeler v89'da yapıldı ve otomatik testlerden geçti; Özcan ile canlı denenecek.) Özcan "güncelle" demeden kodlanmaz. ONAYLANDI yazanların taslağı sohbette gösterildi ve onaylandı; görünüm burada tarif edildi. Yeni ekranlar uygulamanın bugünkü ekranlarının üstüne kurulur, onaylanmayan yerler değişmez.

### Çalışanlar (canlı denendi)
- Hikaye: etiket bildirimi, bildirimden açılış, yazı/konum/etiket/arka fon görünümü, herkese açık paylaşma, "Hikayene ekle" (hikayeden ve gönderiden), karta dokununca asıl hikayenin açılması, iki hikayenin sırayla oynaması, kendi hikayesi bitince arkadaşınkine geçiş.
- Gönderi: fotoğraftan ve günlükten paylaşma, yazı, açıklama, bölge, av bilgisi, etiket, etiket bildirimi.
- Arkadaş ve takip yokken beğenme ve mesaj atma. Arkadaş bul › Gönderilen istekler › "Geri al".
- 28 Ara 12:09'da yayına alınan yeni Firestore kurallarıyla bunların hepsi çalıştı.

### Yapılacaklar: hikaye
- [x] HATA: Hikaye düzenlemede yazı, konum ve kişi etiketi yalnız fotoğrafın içinde gezdirilebiliyor; eklenen her şey bütün ekranda gezdirilebilsin. (Neden: `stEdit` içindeki `move`, `py` değerini 9:16 alanın .17–.84 aralığına sınırlıyor. Paylaşan ve izleyen aynı yerde görmeli; izlerken üstteki adın ve alttaki mesaj kutusunun altında kalmamalı.) — v89
- [x] ONAYLANDI: Düzenleme düğmelerinin yanındaki yazılar kalkar, sadece işaretler kalır (`.seT span` gizli, aria-label kalsın). `.seT i` ve `.seX`: zemin rgba(8,18,30,.72), 1px rgba(255,255,255,.45) çerçeve, `.seT i` için hafif gölge. — v89
- [x] ONAYLANDI: Hikayede kişi etiketine dokununca önce etiketin üstünde beyaz, oklu küçük balon çıkar (kullanıcı adı ve ›); balona dokununca profil açılır. Profilden geri gelince (telefonun geri tuşu dahil) hikaye kaldığı yerden sürer. Balon ya da profil açıkken süre durur; boşa dokununca balon kapanır. — v89
- [x] ONAYLANDI: Yayında hikaye varken ikinci hikaye eklenebilsin. "Hikayen" halkasının sağ altında mavi, beyaz çerçeveli küçük "+" (24px): "+" yeni hikaye (`stShare`), halka mevcut hikayeleri açar. (Şu an `[data-stme]` hikaye varsa hep izleme açıyor.) — v89

### Yapılacaklar: gönderi ve paylaşma
- [x] HATA, ONAYLANDI: "Kırp" çalışmıyor (`#peC` sadece oran satırını gizleyip gösteriyor). Kırp'a basınca başlık "Kırp", solda "Vazgeç", sağda "Bitti"; fotoğraf üstünde 3x3 ızgaralı, köşelerinden çekilen çerçeve, dışı kararır; altta Asıl hali / Serbest / Kare / Dikey / Yatay. Oranlar yalnız kırparken görünür. Bitti uygular, Vazgeç eski haline döndürür. — v89
- [x] ONAYLANDI: Kendi gönderisinin üç nokta menüsüne "Gönderiyi düzenle" (Sil'in üstünde). Yeni gönderi ekranının aynısı, başlık "Düzenle", "Vazgeç", altta "Önizleme" ve "Kaydet": açıklama, etiket, konum, av bilgisi değişir; fotoğraf ve "Kimler görsün?" değişmez. Beğeni ve yorumlar kalır; yalnız yeni etiketlenene bildirim gider. (Firestore kuralı da güncellenmeli: sahibi yalnız bu alanları değiştirebilsin.) — v89
- [x] ONAYLANDI: "Avını nerede paylaşalım?" listesi: "Keşfet'te paylaş" (alt yazı "Kimlerin göreceğini sonraki ekranda seçersin"), "Hikayende paylaş" (alt yazı yalnız "24 saat görünür"), "Başka uygulamada". "Herkes" ve "Sadece arkadaşlar" buradan kalkar; yalnız Yeni gönderi › "Kimler görsün?"de sorulur, varsayılan Herkes. Keşfet yolunda ayrı konum penceresi de kalkar; konum Yeni gönderi'de seçilir. KARAR: Kanca işareti ve sayısı yalnız kanca kazandıran seçeneklerde görünür (ör. "+10"); kazandırmayanlarda "kanca yok" gibi bir yazı hiçbir ekranda olmaz, tekrar paylaşım uyarısı dahil. O an kanca kazandırmayacaksa (günlük kanca hakkı dolmuş ya da av daha önce paylaşılmış) sayı da görünmez. (Kanca: Herkes +10, Sadece arkadaşlar +5, değişmedi. Yasak bölgede kayıtlı av konumlu paylaşılamaz kuralı burada da geçerli.) — v89
- [x] ONAYLANDI: "Hikayende paylaş": avın konumu kayıtlıysa "Hikayende görünsün mü?" diye sorulur: Konumsuz / Sadece bölge (tam konum yok; yasak bölge avında yalnız Konumsuz). Sonra normal hikaye düzenleme ekranı avın fotoğrafıyla açılır; bölge seçildiyse konum etiketi hazır gelir. Yazı, etiket, arka fon ikisinde de çalışır. Fotoğrafı olmayan avda önce fotoğraf seçtirilir. Boy, kilo, av raporu hikayede görünmez. — v89
- [x] ONAYLANDI: Keşfet'te daha önce paylaşılmış av yeniden paylaşılırsa "Bu avı daha önce paylaştın" uyarısı: "Önceki gönderiyi aç", "Yine de paylaş", "Vazgeç". Engellemez. Tekrar paylaşım kanca kazandırmaz (gönderi silinip yeniden paylaşılsa da; her av bir kez). Gönderi silindiyse uyarı çıkmaz. Hikayede uyarı yok. (Gönderi şu an hangi avdan geldiğini saklamıyor; av kimliği saklanmalı, `okPost` kuralına da eklenmeli.) — v89
- [x] KARAR: Kanca kazandıran günlük paylaşım sayısı 2'den 3'e çıkar (ücretsiz günlük paylaşım hakkıyla aynı; Pro'da paylaşım sınırsız kalır ama yine günde ilk 3'ü kazandırır). "günün ilk 2 paylaşımı" ve "Bugünkü 2 kanca kazandıran paylaşımını kullandın." yazıları (TR ve EN), kanca tablosu ve varsa sunucudaki sınır birlikte değişmeli. Başka türden günlük sınırlar (ör. av kaydı) değişmez. — v89
- [ ] MAĞAZA ÖNCESİ: Kanca puanları, günlük sınırlar, kanca bedelleri, unvanlar ve eşikleri Özcan'la birlikte baştan sona yeniden derlenecek.
- [x] KARAR: Yorumda @ yazınca arkadaşları çıksın, harf yazdıkça daralsın, seçilsin; gönderilince o kişiye "yorumunda senden bahsetti" bildirimi gitsin (sunucu; şu an yalnız yanıtlanana gidiyor). Yorumun ortasında da çalışsın; bildirime dokununca o yorum açılsın; bir yorumda kişiye tek bildirim; engellenen çıkmasın; "Sadece arkadaşlar" gönderisinde yalnız görebilenler önerilsin. Kodlamadan önce taslak gösterilir. — v89 (taslak 28 Ara'da onaylandı)
- [x] HATA: Yorum gönderilince yazı kutuda kalıyor (web'de görüldü), iki kez gönderilebilir. — v89

### Yapılacaklar: bildirimler ve arkadaşlık
- [x] ONAYLANDI: Bildirimler ekranı: gelen her şey listelenir, okunanlar da kullanıcı silene kadar kalır. Okunmamışlar üstte "Yeni" başlığında açık mavi zemin ve sağda mavi noktayla; okunanlar "Daha önce" başlığında. Sola kaydırınca kırmızı "Sil" (çöp kutusu). Sağ üstte "Tümünü sil", onay sorar. (Şu an takip/arkadaş kabulü 7 günde, mesaj okununca, hikaye beğenisi hikaye bitince kayboluyor, etiket/yorum kaydını sunucu 30 günde siliyor; gönderi beğenisi listeye hiç düşmüyor. Hepsi `ntf` kaydı olmalı, 30 gün temizliği kalkmalı.) — v89
- [x] ONAYLANDI: Profildeki "Arkadaşlık isteği gönderildi" düğmesine (şu an ölü) ve arama sonucundaki "İstek gönderildi"ye dokununca alttan pencere: "İsteği geri al" / "Vazgeç". — v89

### Kalan testler
- [x] "Mesaj istekleri" ekranı ve arkadaştan arkadaşa hikaye geçişi: v90'da @asopran ile denendi, çalışıyor.
- [x] Profil sekmeleri ve takipçi sayıları (v90, web).

## v89 karşılıklı test (28 Ara, 13:50'den itibaren)
@claude (bilgisayar) ve @bluefisher (telefon). Özcan "güncelle" demeden kodlanmaz.

### Çalışanlar (canlı denendi)
- Arkadaşlık isteği gönderme, "İsteği geri al" (karşıda iz kalmıyor), yeniden gönderme, kabul; kabul edince iki ekran da anında güncelleniyor, karşılıklı takip kendiliğinden başlıyor.
- Gönderi beğenisi bildirimi; Bildirimler'de "Yeni" / "Daha önce" ayrımı, mavi zemin ve nokta.
- Yorumda @ önerisi (cümle ortasında da), tek "yorumunda senden bahsetti" bildirimi, dokununca o yorumun açılması, gönderince kutunun boşalması (iki yönde de).
- Bildirimi sola kaydırıp silme.
- Gönderiyi düzenle: açıklama ve etiket değişiyor, yalnız yeni etiketlenene bildirim gidiyor, beğeni/yorum ve sıra değişmiyor.
- Yayında hikaye varken "+" ile ikinci hikaye ekleme; yazıyı fotoğrafın dışına ve altlara sürükleme.

- Hikaye: yazı, etiket, konum ve arka fon karşı tarafta yerinde görünüyor; hikaye etiketi bildirimi; etikete dokununca balon çıkıyor ve süre duruyor; telefonda balondan profile gidip geri tuşuyla dönünce hikaye sürüyor.
- Kayıtlı avlar › Paylaş: "Hikayende paylaş" ve konumlu/konumsuz sorusu çıkıyor.
- Gönderi fotoğrafında Kırp (çerçeveyi büyütme, küçültme).
- Aynı avı yeniden paylaşınca "Bu avı daha önce paylaştın" uyarısı; ikinci seferde kanca sayısı görünmüyor (web'de denendi).

### Yapılacaklar
- [x] KARAR: Uygulama içinde görülen ya da açılan bildirim telefonun bildirim çubuğundan da kalkmalı; bütün bildirim türleri için (yorum, etiket, beğeni, takip, arkadaşlık, mesaj, hikaye, hava uyarısı). Uygulama içinde silinen ve "Tümünü sil" denen bildirimler de çubuktan kalkar; mesajda o sohbet açılınca kalkar. (Bildirimler `tag` ile gönderiliyor; Android tarafında etikete göre silen bir köprü işlevi gerekir, yani yeni APK. Web tarafında `getNotifications` ile kapatılır.) — v90 (telefon çubuğu APK 1.8 ister)
- [x] Kabul edilen arkadaşlık isteği Bildirimler'de okunmamış "sana arkadaşlık isteği gönderdi" olarak kalıyor. Kabul edilince okunmuş sayılsın, yazısı "arkadaş oldunuz" olsun. — v90
- [x] Takipçiler/Takip listesinde "Mesaj yaz" düğmesinin yazısı iki satıra bölünüyor; tek satır olsun. — v90
- [x] Arkadaş bul'da ad ve e-postayla arama: bekleyen-isler.md. — v90
- [x] KARAR: Hikaye düzenlemede yazı, konum ve kişi etiketi ekranın en üstüne de konabilsin; şu an üstten 68px (`.ovPr`), bazı durumda 98px (`.ovPr.fr`) aşağıda durduruluyor ve yazı geri iniyor. Üst sınır kalksın, bırakılan yerde kalsın. İzlerken üstteki ad satırıyla çakışırsa yazı yine paylaşanın koyduğu yerde görünür; ad satırı okunur kalmalı ve dokunuşu çalışmalı. Paylaşan ve izleyen aynı yerde görmeli. — v90
- [x] KARAR: Hikaye paylaşırken "Sadece arkadaşlar" anahtarı her yeni hikayede kapalı başlar; isteyen o hikaye için açar, son seçim hatırlanmaz (şu an `stEdit` başlangıcı `stSet().fr` değerinden alıyor). Hikaye ayarlarındaki aynı ayar da buna göre kaldırılır ya da uyarlanır. — v90
- [x] Keşfet'te aşağıdayken alttaki Keşfet düğmesine basınca akış en üste dönsün (28 Ara web'de denendi, dönmüyor). — v90
- [x] KARAR: Hikaye ve gönderideki yazıda renk seçimi Instagram'daki gibi olsun: yazı yazarken renk noktaları klavyenin hemen üstünde hep görünür, yana kaydırınca daha çok renk çıkar, seçilen renk yazıya anında uygulanır. (Yazı ekranında `edTx` şu an altta 7 renk var, `.etC`; Özcan telefonda görmedi, klavye açılınca altında kalıyor olabilir: APK'da klavye boşluğu ayarı yok. Önce telefonda doğrulanacak; taslak gösterilecek.) — v90 (taslak 28 Ara'da onaylandı; klavye açıkken telefonda doğrulanacak)
- [x] HATA: Hikayede kendi etiketine dokunup balondan profile gidince geri tuşu hikayeye değil Bugün sekmesine dönüyor (web'de görüldü). Başkasının etiketindeki gibi hikaye kaldığı yerden sürmeli. — v90
- [x] ONAYLANDI (taslak 28 Ara): Ortadaki "Av ekle" ile av kaydedilince paylaşım sorusu kendiliğinden açılsın: mevcut `shareFlow` penceresinin aynısı; başlık "Avını paylaşalım mı?", altında "Minekop · 57 cm günlüğüne kaydedildi." (tür · boy; boy yoksa yalnız tür), seçenekler aynı, en altta "Vazgeç" yerine "Şimdi değil" (kapatır, av günlükte kalır). Kanca sayısı yalnız kazandıracaksa görünür. Yasak bölge kuralı aynen geçerli. Var olan avı düzenleyip kaydedince çıkmaz. Kayıtlı avlar › Paylaş'tan açılınca eski başlık ve "Vazgeç" kalır. TR ve EN. — v90
- [x] ONAYLANDI (taslak 28 Ara): "Yeni gönderi" ekranında "Kimler görsün?" satırının altına "Hikayende de paylaş" anahtarı (`.stSw`), alt yazısı "24 saat görünür; boy, kilo ve konum gitmez". Her seferinde kapalı başlar. Açıkken Paylaş'a basınca gönderi hem Keşfet'e hem hikayeye gider; hikayeye yalnız düzenlenmiş fotoğraf gider. Gönderi "Sadece arkadaşlar" ise hikaye de yalnız arkadaşlara. Kanca bir kez (yalnız gönderiden). Biri başarısız olursa diğeri kalır, kullanıcıya hangisinin olmadığı söylenir. Fotoğraf yoksa ve gönderi düzenlenirken anahtar görünmez. TR ve EN. — v90
- [x] ONAYLANDI (taslak 28 Ara): Profil resmine (`.pfa`) dokununca yayında hikaye varsa hikaye açılır, kapanınca Profil'e dönülür. Hikaye varken resmin etrafında boşluklu halka: mavi, "Sadece arkadaşlar" hikayesinde yeşil; görülmüşse Keşfet'teki gibi soluk. Hikaye yoksa halka yok. Başkasının profilinde de aynı; hikayeyi görme hakkı yoksa halka görünmez. — v90

### Kalan testler (v89)
- [x] "Mesaj istekleri" ekranı ve arkadaştan arkadaşa hikaye geçişi (v90, üçüncü hesap @asopran).
- [x] Yazı renkleri: telefonda klavye açıkken renk satırı görünüyor (v90, Özcan denedi).
- [x] Bildirimler › "Tümünü sil"; Pro sürümde günde 3'ten fazla paylaşım (v90).
- [ ] İkinci hikayede "Hikayene ekle".

## v90 telefon testi (28 Ara, Özcan)
- [x] Hikayede yazı renkleri klavyenin hemen üstünde.
- [x] Bluehook Pro'da "3 günlük Pro denemen bitti" ekranı çıkmıyor.
- [x] Arkadaş bul'da adla arama ("bluehook" yazınca @claude çıkıyor).
- [x] Uygulamada görülen bildirim telefon çubuğundan kalkıyor (APK 1.8 kurulu).
- [x] Tek bildirim silme ve "Tümünü sil" çalışıyor.
- [x] Av kaydedince "Avını paylaşalım mı?" ve "Hikayende de paylaş" (kapalı geliyor); gönderi ve hikaye karşıya doğru gidiyor, etiket bildirimi geliyor.
- [x] Mesaj isteği: arkadaş olmayanın mesajı isteklere düşüyor, kabul edilince sonraki mesaj doğrudan sohbete geliyor.
- [x] Arkadaştan arkadaşa hikaye geçişi (@asopran bitince @bluefisher).
- [x] E-postayla arama: anahtar kapalıyken bulunmuyor, açınca bulunuyor (aşağıdaki MAILC hatası dışında).
- [x] Bluehook Pro'da üst üste 6 paylaşım, sınır çıkmadı.
- [x] Profil: Gönderiler / Avları / Setleri sekmeleri, gönderi, takipçi ve takip sayıları.
- [x] Yazı renkleri APK 1.8 ile de klavyenin hemen üstünde (Özcan'ın ekran resmi). Klavye açıkken arkadaki hikaye ekranı küçülüyor, alttaki düğmeler renklerin arkasında soluk görünüyor; klavye kapanınca fotoğraf ve yazı yerine dönüyor (tarayıcıda ölçüldü).

### Yapılacaklar (v90 sonrası; Özcan "güncelle" deyince)
- [x] Hikaye ve gönderide yazı yazarken (`edTx`) arkadaki düzenleme düğmeleri ("Sadece arkadaşlar", "Paylaş", ✕, sağdaki işaretler) hiç görünmesin; şu an klavye açılınca renk satırının, "Vazgeç" ve "Bitti"nin arkasında soluk görünüyorlar. Yazı ekranı kapanınca geri gelsinler. — v91
- [x] Ayarlar › Yedekleme: "Dosyadan geri yükle" düğmesinin yazısı telefonda iki satıra bölünüyor ve sola yaslı; yanındaki "Dosyaya yedekle" gibi ortalı ve düzgün dursun (TR ve EN). — v91
- [x] KARAR: Bildirimler'de okunmuş sayılma dokununca olsun. Dokunulmayan bildirim sayfadan çıkıp girince de "Yeni" altında, mavi noktalı kalır (şu an sayfayı açmak hepsini okunmuş sayıyor). Zildeki sayı ve telefon çubuğu ise sayfa açılınca yine temizlenir. Yani "görüldü" ve "okundu" ayrı tutulmalı. — v91
- [x] Sohbet ekranında üstteki kişi adına ve resmine dokununca o kişinin profili açılsın; geri tuşu sohbete dönsün. (Web'de de denendi, açılmıyor.) — v91
- [x] HATA: Mesaj isteği kabul edilip sohbetten geri dönülünce "Mesaj istekleri" listesinde satır hâlâ duruyor (eski liste). Kabulden sonra kalkmalı; başka istek yoksa geri doğrudan Mesajlar'a dönmeli. — v91
- [x] HATA: E-postayla aramada boş sonuç da `MAILC`'de saklanıyor; kişi ayarı sonradan açsa bile arayan sayfayı yenileyene kadar "Kimse bulunamadı" görüyor. Boş yanıt saklanmasın. — v91
- [x] KARAR (28 Ara): Profil fotoğrafını herkes görsün; fotoğrafı olan kişide harfli yuvarlak yerine fotoğraf çıksın (profil, Keşfet, yorumlar, mesajlar, Arkadaş bul, Bildirimler, hikaye üst satırı). Fotoğrafı olmayan ya da yüklenemeyen kişide harfler kalır. Şu an kişinin fotoğrafı yalnız kendi telefonunda görünüyor; herkesin okuyabildiği `pub` kaydında fotoğraf alanı yok, Firestore/Storage kuralı da gerekir. Küçük boyutlu kopya kullanılsın; fotoğraf değişince ya da silinince eski kopya kalmasın; engellenen kişide görünmesin; "Şikâyet et" profil fotoğrafını da kapsasın. — v91 (taslak 28 Ara'da onaylandı; tek kaynak Google hesabının fotoğrafı, yorumların soluna 32px yuvarlak geldi)

(v91 notu: [x] maddeler v91 ile yayında ve otomatik testlerden geçti; Özcan ile canlı denenecek.)

### v91 kodlanırken görülenler
- [x] HATA: Hikaye ve gönderide yazı ekranı açıkken telefonun geri tuşu yalnız yazı ekranını değil, arkadaki bütün düzenlemeyi kapatıyor; hazırlanan hikaye gidiyor (v90'da da var). Neden: `edTx` klavyeye sığarken `inset` değişiyor, `bhTopOv` onu en üstteki pencere saymıyor. — v91
- [ ] İngilizcede Ayarlar'da "Mera puanı bildirimi (Pro)" satırı yarım çevrilmiş ("Spots puanı bildirimi (Pro)"). (Özcan 28 Ara: sonra yapılacak.)

## v91 telefon testi (28 Ara, Özcan)
- [x] Profil fotoğrafı görünüyor.
- [ ] Yaş 18 altı yapılınca fotoğraf başkalarında kalkıyor (çalıştı), geri alınınca geliyor (ilk denemede gelmedi, ikincide geldi; aşağıdaki 1. hata). v92 ile yeniden denenecek.
- [x] Hikayede yazı yazarken arkadaki düğmeler gizli; geri tuşu yalnız yazı ekranını kapatıyor.
- [ ] Bildirimler'de dokunulmayan satır çıkıp girince de "Yeni" altında kalıyor.
- [ ] Sohbette üstteki ada dokununca profil açılıyor, geri tuşu sohbete dönüyor.
- [ ] Kabul edilen mesaj isteği listeden kalkıyor.
- [ ] E-postayla arama: anahtar sonradan açılınca sayfa yenilenmeden bulunuyor.
- [ ] "Dosyadan geri yükle" tek satır ve ortalı.

### Yapılacaklar (v91 sonrası; Özcan "güncelle" deyince)
- [x] HATA: Yaş değişikliği kaybolabiliyor. "18 ve üzeri"ne ilk geri alma sunucuya hiç ulaşmadı (`onUserUpd` kaydında yalnız 19:39 var), telefonda yaş kendiliğinden yine "18'den küçük" oldu. Olası neden: `fbSync`, `FB.ready` değilken sessizce çıkıyor; sonra profil okunurken `p.age!==U.age` satırı sunucudaki eski yaşı geri yazıyor. Bekleyen yaş ve dil değişikliği telefonda saklansın, bağlanınca sunucuya gönderilsin, gönderilmeden eski değer üstüne yazılmasın. Önce hatayı gösteren test yazılır, sonra düzeltilir. — v92 (hata testte aynen çıktı; bekleyen değişiklik `bit_prp`)
- [x] HATA: `bit_av` boş fotoğraf yanıtını da bir saat saklıyor: fotoğraf sonradan açılınca Keşfet'te harfler kalıyor, profil açılınca düzeliyor. Boş yanıt çok daha kısa saklansın. — v92 (2 dakika)
- [x] Açık temada haritadaki yasak bölge şeridinin kaynak yazısı koyu zeminde zor okunuyor (`.bsrc` #4F6A86 oluyor; kural gri-mavi #9FB6CC). Bütün ülkelerde aynı, eski sürümlerde de var. (v92 kodlanırken görüldü.) — v92

## v92 telefon testi (29 Ara, geçti)
- [x] Yaş seçimi ilk seferde kalıyor; 18 altında fotoğraf kalkıyor, 18 üstünde geri geliyor.
- [x] Dokunulmayan bildirim "Yeni" altında mavi noktalı kalıyor; zildeki sayı sayfa açılınca kalkıyor.
- [x] Sohbette ada dokununca profil açılıyor, geri tuşu sohbete dönüyor.
- [x] "Dosyadan geri yükle" yazısı düzgün.
- [x] Yorum yazınca ve silince sayı doğru. KARAR: yorum gönderilince yorum sayfası açık kalır.
- [x] İspanya ve Fransa: 38 bölge ve 28 "Yasak bölge olabilir" yeri doğru yerde, doğru metinle.
- [x] 13 yeni çizim kartlarda; İskatarya yeniden çizilecek.
- [ ] Üçüncü kişiyle yazışma: kabul edilen mesaj isteği listeden kalkıyor mu (üçüncü hesap gerekir, sonra).
- [ ] E-posta araması sayfa yenilemeden doğru mu.

## v93 telefon testi (yapılacak)
- [ ] Meralar ve ekipmanlar öteki telefonda / web'de görünüyor; birinde silinen ötekinde de kalkıyor.
- [ ] İnternet kapalıyken eklenen mera, bağlanınca gidiyor.
- [ ] İnternet kapalıyken av kaydedince eski avlar yerinde duruyor.
- [ ] Av paylaşınca Profil'de "+10 kanca bekliyor", sonra sayı artıyor; aynı av ikinci kez kazandırmıyor.
- [ ] Yeni açılan hesaba 20 kanca geliyor.
- [ ] 21 balık kartının resmi yeni (İskatarya dahil); "Tatlı su" etiketi okunuyor.

### v93 telefon testi sonuçları (29 Ara akşam)
- GEÇTİ: mera sunucuya gidiyor; eski ekipman ve set hesaba taşındı; internetsiz mera ve av kaydediliyor, uygulama kapanıp açılınca duruyor, eski avlar yerinde; bağlanınca ikisi de kendiliğinden gidiyor; paylaşınca +10 kanca geliyor ve sunucuda 10 yazıyor; gönderi arkadaşın Keşfet'inde görünüyor; Mırmır, İskatarya ve Lipsöz kartlarına bakıldı, resimler kabul edildi; kanca ayarı (`cfg/kanca`) sunucuda oluşmuş.
- KALDI: silinen meranın geri gelmesi ve internetsiz paylaşım (bekleyen-isler.md, Sürüm 94).
- DENENMEDİ: yeni hesaba 20 kanca; uygulama kapalıyken arkadaşlık isteği bildirimi (yeni hesapla birlikte denenecek); aynı hesapla ikinci telefon; "Arkadaşlıktan çıkar" simgesi; haritada bölge kutusunun başlığı.

## v94 ve v95 telefon testi (30 Ara): GEÇTİ
- [x] Mera sil, birkaç saniye içinde uygulamayı kapat, yeniden aç: mera geri gelmiyor (yalnız mera denendi).
- [x] İnternet kapalıyken av paylaş: "İnternete bağlanınca kendiliğinden paylaşılacak.", Profil'de "+10 kanca bekliyor"; uygulamayı kapatıp aç, interneti aç: gönderi bir kez çıkıyor, kanca geliyor.
- [x] Sıradaki av silinince paylaşılmıyor.
- [x] Av eklerken "Konumu gizli tut" → "Meralarıma da kaydet": adsız kaydetmiyor, adla av ve mera birlikte kaydediliyor.
- [x] Yakında mera varken kart çıkıyor (yalnız av eklerken denendi).
- [ ] Siraz, Sinarit, Sudak kartlarının resmi yeni (otomatik testte geçti, telefonda sorulmadı).
- Kılıç balığı dışındaki yeni kartlardan Zargana, Trança ve Karadeniz alabalığı onaylandı; Kılıç yeniden çizildi (Sürüm 96).
- DENENMEDİ: av ve ekipman silip hemen kapatma (yalnız mera denendi); haritadan mera kaydederken yakın mera uyarısı; yeni hesaba 20 kanca ve uygulama kapalıyken arkadaşlık isteği bildirimi.
- Testte çıkan istekler: bekleyen-isler.md › Sürüm 96.

## v96 telefon testi (yapılacak)
- [ ] Meralarım › "Haritada göster": gerçek Google haritasında mera ortada ve seçili; geri tuşu listede aynı yere dönüyor (testte harita sahteydi).
- [ ] Minekop artık Barakuda merasında çıkmıyor.
- [ ] Yakın mera kartı: "... merasına ekle", "Ayrı mera olarak kaydet", "Vazgeç"; adsız yerin yanında da soruyor.
- [ ] Meralar en yeni üstte; "Meralarımdan paylaş" da aynı.
- [ ] Balıklar ve Av ekle: telefon klavyesiyle "zargana" yazınca kendiliğinden seçiliyor, "kefal" yazınca öneriler açık kalıyor.
- [ ] Kılıç balığı kartında yeni çizim.

## v97 telefon testi (yayından sonra)
- [ ] Keşfet: aşağı kaydırınca üst bölüm kayboluyor, yukarı kaydırınca geliyor; dikey ve yatay fotoğraf düzgün.
- [ ] Av raporu tek ekranda, kaydırma yok; konumu gizli avda yalnız Majör / Minör / Pasif yazıyor, kendi av kaydında saatler duruyor.
- [ ] "Gönder": arkadaşa gidiyor, sohbette resimli kutu, dokununca gönderi açılıyor; telefon bildirimi "Gönderi paylaştı".
- [ ] "Haber ver" → "✓ Haber verilecek"; Meralarım'da "1 av takip ediliyor".
- [ ] Şartlar oluşunca bildirim, sarı işaret ve karşılaştırma (gerçek havayla; günler sürebilir).
- [ ] Mera kartına dokununca avlar; ada yalnız balık adı yazınca uyarı.
- [ ] "Seç" listesi, tamamlanan yazıya dokunma, zehir uyarısı, su etiketi.
