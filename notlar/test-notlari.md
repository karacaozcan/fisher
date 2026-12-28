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
- [ ] Yoruma yanıt gelince yanıtlanan kişinin uygulama içi Bildirimler listesine satır düşmüyor (telefon bildirimi geliyor).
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

Özcan "güncelle" demeden kodlanmaz. Taslaklar sohbette gösterildi; görünüm aşağıda tarif edildi.

### Çalışanlar
- Hikayede etiketleme: "seni hikayesinde etiketledi" bildirimi geldi, dokununca hikaye açıldı; yazı, konum, @etiket ve arka fon doğru göründü.

### Yapılacaklar
- [ ] HATA: Hikaye düzenlemede yazı sadece fotoğrafın içinde gezdirilebiliyor, boş fona taşınamıyor. Yazı, konum, kişi etiketi, yani eklenen her şey bütün ekranda gezdirilebilsin. (Neden: `stEdit` içindeki `move`, `py` değerini 9:16 alanın .17–.84 aralığına sınırlıyor. Paylaşan ve izleyen aynı yerde görmeli; izlerken üstteki adın ve alttaki mesaj kutusunun altında kalmamalı.)
- [ ] Hikaye düzenleme düğmeleri (ONAYLANDI): yanlarındaki Yazı/Konum/Etiketle/Arka fon yazıları kalkar, sadece işaretler kalır (`.seT span` gizli; ekran okuyucu için aria-label kalsın). `.seT i` ve `.seX`: zemin rgba(8,18,30,.72), 1px rgba(255,255,255,.45) çerçeve, `.seT i` için hafif gölge.
- [ ] Hikayede kişi etiketine dokununca (ONAYLANDI): doğrudan profil açılmaz; etiketin üstünde beyaz, oklu küçük balon çıkar (kullanıcı adı ve ›). Balona dokununca profil açılır. Profilden geri gelince (telefonun geri tuşu dahil) hikaye kaldığı yerden sürer. Balon ya da profil açıkken süre durur; boşa dokununca balon kapanır.
- [ ] EKSİK: Gönderi yorumunda @ yazınca kişi önerilmiyor. KARAR (Özcan): @ yazınca arkadaşları çıksın, harf yazdıkça liste daralsın, kişi seçilsin; yorum gönderilince o kişiye "yorumunda senden bahsetti" bildirimi gitsin (şu an sadece yanıtlanana gidiyor; sunucu işi). (Claude ekledi: yorumun ortasında da çalışsın; bildirime dokununca o yorum açılsın; aynı yorumda kişiye tek bildirim gitsin; engellenen çıkmasın; "Sadece arkadaşlar" gönderisinde yalnız görebilenler önerilsin. Kodlamadan önce Özcan'a taslak gösterilir.)

### Kalan testler
- [ ] Herkese açık hikayede etiketleyip "Hikayene ekle"yi denemek ("Sadece arkadaşlar" hikayesinde çıkmaması doğru).
- [ ] Mesaj isteği: takip ve arkadaşlık kaldırılır, Claude Keşfet'te paylaşır, Özcan beğeni ve mesaj dener.
- [ ] Gönderi paylaşma akışı, gönderide etiket, profil sekmeleri, takipçi sayıları.
- [ ] Arkadaştan arkadaşa hikaye geçişi (üçüncü hesap gerekiyor).
