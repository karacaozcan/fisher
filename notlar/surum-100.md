# Sürüm 100: yeni kartlar, mesajlar, Keşfet ve test düzeltmeleri

2 Oca 2027, Özcan: "Tamam, yapalım o zaman", "Hata istemiyorum". Kodlama başlayabilir; yayın yine onun onayıyla (`/surum`). Yalnız uygulama değişir: kural, functions, dizin ve APK değişmez. Değiştirmek gerekirse önce sorulur.

Maddelerin tam kararı `bekleyen-isler.md` "Sıradaki işler"dedir (numarası parantezde); ikisi çelişirse oradaki geçerlidir.

## Kapsam
1. [x] **70 yeni balık kartı ve zehir uyarıları**: `kartlar-70.md` baştan sona uygulanır (kartlar.py, `AC_ASIL`, Çivisiz kalkan sınırı, test sayıları).
2. [x] **Disiplinlere "Çapar"** (0), EN "Sabiki", "Jig"den sonra; tanışma ve Av ekle aynı liste. Yem listesindeki "Çapari" ayrıdır, değişmez.
3. [x] **"Ülke seç" yalnız kuralı ve yasak bölgesi uygulamada olan ülkeler** (0b): liste veriden gelir. Arama kutusu şimdilik kalır.
4. [x] **Seçilen ülkede gönderi yoksa "Tüm dünya"** (0c), taslak `ulke-uyarisi-taslak.png`. test_v99'daki "kendi ülkesine döner" beklentisi değişir.
5. [x] **İleri saat engeli** (0d), taslak `ileri-saat-taslak.png`.
6. [x] **Mesaj bildiriminden sohbet açılması** (0e, hata): yavaş bağlanan hesapla test.
7. [x] **Mesajlarda gün ve sığan balık resmi** (0f), taslak `mesajlarda-gun-taslak.png`.
8. [x] **Mesajlar'da kullanıcı adı** (0g).
9. [x] **Av günlüğü kaydında "Av raporu"** (0h), taslak `av-gunlugu-rapor-taslak.png`; DENEME olarak girer, kesin kararı Özcan telefonda verir.
10. [x] **Av kaydına eksik şartlar**: akıntı (hız, yön, 14 günlük normale oranı), bulut, dalga yönü, nehirde debi (`balik-puani/oku.md`, "EKSİK"). Yalnız kullanıcının kendi av kaydına yazılır; ekranda, gönderide (`posts.cx`) ve Haber ver kaydında (kural yalnız 8 alan kabul eder) OLMAZ. Veri gelmezse av yine kaydedilir; eski avlar değişmez.
11. [x] İngilizce av raporunda ekipman boyu "4.20 m" (şimdi "4,20 m"). Bariz hata.

**Durum (2 Oca):** kodlandı, testler geçti, YAYIN ONAYI BEKLİYOR.

## Kodlarken alınan kararlar
- "Ülke seç" listesi: Türkiye + `BINTL.tam` (şimdi ES, FR). İtalya, Yunanistan, Kıbrıs, Mısır ve Fas'ın haritada yasak bölgeleri var ama Özcan üç ülke dediği için listede yok; verisi tamamlanan ülkenin kodu `BINTL.tam`'a yazılır.
- Boş görünen ülke sunucuya bir kez daha sorulur; sorulamazsa seçim değişmez.
- Kaydedilmiş avın saatini düzenleyen ekran uygulamada yok; ileri saat engeli yalnız Av ekle'de. Gece yarısını geçen formda elle seçilen saat ekranda yazan günde kalır.
- Mesaj tarihinde yıl, yalnız başka yıldan ve altı aydan eskiyse yazar.
- Gönderide disiplin Türkçe asıl adıyla saklanır, okuyanın dilinde çıkar.
- Av günlüğündeki puan halkası açık temada 80+ için yeşil (kalıcı kural). Av raporunun içindeki 80+ dairesi de açık temada yeşil (Özcan, 2 Oca).
- Ek şartlar kayıttan sonra arkadan gelir; internet yoksa sırada bekler.
- Hız (v99 ile aynı makinede): ilk açılış yavaşlamadı; çevrimdışı kurulum 20,3 MB'tan 26,9 MB'a çıktı, süresi 0,53 sn'den 0,61 sn'ye.
- İngilizcede iki bozuk cümle düzeltildi (Özcan, 2 Oca): Av ekle'deki fotoğraf açıklaması ve mesaj isteği. İkincinin nedeni: çevrilen yazı ekranda ikinci kez çevriliyor, "you've" içindeki "ve" "and" oluyordu; İngilizce metinlerde "'ve" kullanılmaz.

## Bu sürümde YOK
- Almanya kuralları, göletler ve "yakında su yok" uyarısı: `surum-101.md`.
- Taslağı ya da kararı eksik olanlar: profilde ülke ve şehir, profil resmini büyütme, Pro simgesi, fotoğraftan tarih ve saat. Balığa göre puan da ayrı sürümde.

## Test (Özcan: "Hata istemiyorum")
- Her madde için `testler/test_v100.py`; eski testlerin hepsi geçmeden yayın sorulmaz. Her madde TR ve EN, açık ve koyu tema, 360 px genişlikte ekran görüntüsüyle bakılır.
- 1: 70 kartın her biri açılır (resim, su etiketi, uyarı); "levrek", "mezgit", "uskumru", "pisi", "yayın", "sarıkuyruk" eski kartı seçer; eski av, gönderi, favori ve takipler değişmez; Çivisiz kalkan 44 cm, yasak dönem ve yurt dışı; 226 karta çıkınca ilk açılış ve çevrimdışı kurulum süresi v99 ile karşılaştırılır.
- 3-4: listeden kalkmış ülke seçiliyse; kendi ülkesi listede yoksa; internetsizken seçim değişmez; birden çok ülke; kendi gönderisi sayılmaz; filtre değişince uyarı kalkar.
- 5: bugün, dün, gece yarısı geçişi, kayıtlı avı düzenleme, 1-2 dakika fark.
- 6: uygulama kapalıyken, yavaş bağlanan hesap, internetsiz; `fr`, `fol`, `st`, `hb` hedefleri de.
- 7-8: bugün, dün, geçen yıl; kullanıcı adı olmayan kişi; mesaj istekleri; "Gönder" penceresi; kullanıcının dikey fotoğrafı.
- 9: konumu gizli av, konumsuz av, puanı olmayan eski av; kendi kaydında saatler görünür, gönderide görünmez.
- 10: gönderiye ve Haber ver kaydına yeni alanların yazılmadığını sınayan test.

## Yayından sonra telefonda denenecek
Yeni kartların resimleri, Av günlüğünde rapor (karar), mesaj bildiriminden sohbet, mesaj günleri, "Ülke seç", ileri saat.
