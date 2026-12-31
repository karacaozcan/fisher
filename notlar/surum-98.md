# Sürüm 98: v97 testinin düzeltmeleri ve yeni balık kartları

Özcan 31 Ara'da "yeni versiyon yayınlamak istiyorum, koda verelim" dedi. Sonra "Sekiz çizim hariç diğerlerini atalım yeni sürüme" ve taslaklar için "Gerek yok. Ekle." dedi. Ayrıntı ve metinler `bekleyen-isler.md` içinde "v97 testinde verilen kararlar" ve "v97 testinde bulunan hatalar" başlıklarındadır; burada kapsam ve sıra yazar.

**Durum (31 Ara):** 17 madde kodlandı, bütün testler geçti, YAYINDA DEĞİL. Sıra: 1) kurallar, 2) functions, 3) Özcan "yayında" deyince uygulama, 4) APK 1.9. Çıkarmadan önce `yeni-kartlar.json` yeniden alınır ve `python3 araclar/kartlar.py` çalıştırılır.

## Kapsam
1. [x] **Av ekle eski değerleri taşımasın** (en önemlisi). Kaydetmeden çıkınca da, kaydettikten sonra da form baştan başlar; saat o anki saat, konum o anki yer. "Haritadan seç"e gidip dönünce ve "Vazgeç" deyince yazılanlar silinmez. "Konumu gizli tut" da kapalı başlar.
2. [x] **Sunucu:** düz mesajın telefon bildiriminde "Fotoğraf gönderdi" yerine mesajın kendisi yazar (`functions/index.js`, `onMsg`).
3. [x] Sohbete girince klavye kendiliğinden açılmaz; yalnız "Mesaj yaz" kutusuna dokununca açılır.
4. [x] Sohbet açılınca en son mesaja tam iner (gönderi kutusunun resmi sonradan yüklense de).
5. [x] Meralarım'daki takip satırı: küçük mavi hap, içi dolu sarı zil, "1 avın şartları meralarında aranıyor ›". Görünüm onaylı.
6. [x] Takip penceresinde "60 gün kaldı" yerine bitiş tarihi ("Takip 1 Mart'a kadar sürüyor").
7. [x] Av raporundaki soru: "Bu şartlar meralarından birinde oluşunca haber verelim mi?"
8. [x] Balık kartındaki zehir uyarısı, ekranın başka yerine dokununca da kapanır; içine dokunmak ve kaydırmak kapatmaz; geri tuşu önce onu kapatır.
9. [x] Av ekle'de yer haritadan gelmişse düğmede "Haritadan seçildi" yazar.
10. [x] İngilizcede Ayarlar'daki "Mera puanı bildirimi (Pro)" satırı tam çevrilir.

11. [x] **Fotoğrafsız gönderiye sonradan fotoğraf.** Özcan taslak istemedi ("Gerek yok. Ekle."). Fotoğrafsız paylaşılmış gönderide "Gönderiyi düzenle" açılınca, kart çiziminin olduğu yerde uygulamadaki var olan "Fotoğraf ekle" düğmesi çıkar; fotoğraf seçilir, kırpma ekranı Yeni gönderi'deki gibi açılır, Kaydet'le gönderiye girer. Fotoğrafı olan gönderide fotoğraf değişmez. Beğeni ve yorumlar kalır, kanca yeniden verilmez, bildirim gitmez. Fotoğraf gönderi av kaydından geldiyse avda da fotoğraf yoksa ona da eklenir. Firestore kuralı (`edOk`) yalnız fotoğrafı BOŞ olan kendi gönderisine fotoğraf eklemeye izin verir; kural testi eklenir. Fotoğrafın konum bilgisi her zamanki gibi silinir.
12. [x] **"Bildirimlerin kapalı" satırı.** Taslak istenmedi. Telefonda bildirim izni kapalıysa Bildirimler sayfasının üstünde ve "Haber ver"e basınca tek satır: "Bildirimlerin kapalı · Aç" (EN: "Notifications are off · Turn on"). "Aç" telefonun Bluehook bildirim ayarını açar; izin verilip dönülünce satır kalkar. Kurumsal görünüm, var olan satır biçimi. APK'da izin durumunu okuyan ve ayarı açan köprü gerekir (yeni APK sürümü); köprü olmayan eski APK'da satır hiç çıkmaz. Tarayıcıda `Notification.permission` "denied" ise yalnız bilgi satırı çıkar, "Aç" yazmaz.
13. [x] **66 yeni balık kartı.** Metinler, ortak adlar, su türü, yasak bilgisi ve zehir uyarıları `notlar/yeni-kartlar.json` içinde (TR ve EN). Resimler `cizim/onayli/<img>.jpg`; kesmeden, renk değiştirmeden `deneme/img/` altına.
   - `su`: tuzlu / tatli (`FRESH`) / ikisi (`BOTH`). `yasakTR:1` olanlar Orfoz gibi `banned:true`. `uyari` → `PZ` tablosu; `ilkyardim:"ortak"` var olan İskorpit adımlarıdır, vatozda başa `ilk_ek` satırı eklenir.
   - Türkiye sınırları: Lagos - Portakal benekli günde 1 adet, 1 Haziran-31 Ağustos yasak (Epinephelus kuralı; 50 cm sınırı bu türe uygulanmaz). Ötekiler "Diğer türler".
   - Eski "Lokum" kartının adı "Lokum - Gümüş" olur; "Lokum" diye kayıtlı eski avlar, gönderiler, favoriler ve bildirim takipleri kaybolmaz, yeni adla görünür.
   - Birden çok karta uyan ad kendiliğinden seçilmez, hepsi listelenir: lokum, barbun, mercan, hani, tral, sapan, balon, köpekbalığı, camgöz, lagos, ıskaroz, papağan, "ot balığı", "güneş balığı". "ıskarmoz" yazınca Iskarmoz ve Lokum - Zurna; "domuz" ve "çütre" → Domuz balığı; "peygamber" → Dülger.
   - `acFull` ve eski ad testleri yeni listeyle yeniden geçmeli.
14. [x] **Ülkeye göre balık listesi:** `surum-97.md` madde 8. Tür → ülke tablosu yerine `tr` alanı yeter: `tr:1` olanlar ve eski 68 kart "Türkiye suları" listesidir. Öteki ülkelerin listesi henüz yok, orada "Tüm dünya" açık gelir. `tr:0` ama `yasakTR:1` olan tür aramada bulununca "Türkiye'de avı yasak" yazar.
15. [x] **Türkiye sınırları yalnız Türkiye'de:** ülke Türkiye değilse karttaki Türkiye boy/adet/yasak bilgisi, Av ekle uyarısı ve paylaşım engeli çalışmaz; kartta "Bu ülkenin kuralını resmî kaynaktan kontrol et" yazar. Ülke bilinmiyorsa Türkiye sayılmaz.

16. [x] **Yenilenen 8 çizim de bu sürümde** (31 Ara, Özcan): Sarı tral, Sivriburun karagöz, Hamsi, Köpekbalığı - Dikburun, Çekiç, Küçük çekiç, Kum, İpeksi. Yalnız `yeni-kartlar.json` içinde olanlar eklenir (dosyadakiler onaylıdır). "tral" yazınca Tral ve Sarı tral; "sivriburun" yazınca Sivriburun karagöz, Kefal ve Köpekbalığı - Mako listelenir; "sargoz" yazınca Sargoz seçilir, Sivriburun karagöz altında öneri kalır; "çekiç" yazınca Çekiç ve Küçük çekiç.
17. [x] **Türkiye sınırı:** karasuları Ege'de 6 mil, Karadeniz ve Akdeniz'de 12 mil (Marmara'nın tamamı Türkiye). Kart sınırı, Av ekle uyarısı ve paylaşım engeli buna göre çalışır.

Yasal kontrol (31 Ara): kaya balığı (Gobius) Tebliğin yasak listesinde yok. Sardalya, tirsi ve gümüş için ayrı satır gerekmez; 12 cm'ye kadar yemlik balık sayılır (kovada en çok 30 adet, madde 7), daha büyüğü "Diğer türler". Yer, derinlik, dönem ve yem bilgilerinin bir bölümü genel bilgiden yazıldı; Claude sohbeti kaynakla kontrol edecek, düzeltme çıkarsa `yeni-kartlar.json` güncellenir. Yayından önce dosyanın son hâli alınır.

## Bu sürümde YOK
- ABD ve Almanya yasak bölgeleri: doğrulama bitince. Öteki ülkelerin boy sınırları da sonra.

## Yayın sırası
Bütün testler geçer → Claude sohbeti Firestore kuralını, sonra functions'ı yayınlar → Özcan "yayında" deyince uygulama `/surum` ile, ardından yeni APK çıkar.

## Kodlarken alınan kararlar (31 Ara, Özcan onayladı)
- (sonradan, Özcan henüz görmedi) Ege ile Akdeniz ayrımı Marmaris-Rodos hattı (28,27° D).
- Form açıkken alt çubuktaki "+"ya yeniden basmak yazılanı silmez (formdan çıkılmadı).
- Yeni av, tahmin için başka yer seçilmiş olsa da kullanıcının o anki yeriyle başlar; konum izni yoksa eskisi gibi seçili yer.
- Avın Türkiye'de olup olmadığına telefondaki sınır verisiyle bakılır (internet gerekmez). Karasuları içi (madde 17), Yunan adalarının tarafı hariç; açık deniz Türkiye sayılmaz. KKTC Türkiye sayılmaz, orada da "resmî kaynaktan kontrol et" yazar.
- Başka ülkede kart metnindeki Türkiye kuralları da (yasak dönemi, günlük adet) yazılmaz.
- "domuz" ve "peygamber" yazınca tek öneri çıkar, "balığı" yazılınca seçilir (Kılıç, Kalkan kuralı).
- Balık adı olup yer adı da olabilen kelimeler (Fener, Aslan, Zurna, Gümüş…) mera adı olarak serbest.
- Seçili tür Türkiye listesinde değilse liste "Tüm dünya" açılır.
- Düzenlerken eklenen fotoğraf, fotoğrafı olmayan ava da eklenir.

**Yayın durumu (31 Ara):** Firestore kuralları 13:11'de, functions 13:18'de yayında (31 işlevin hepsi güncellendi). Sırada uygulama ve APK.
