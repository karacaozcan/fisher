# Sürüm 101: bildirimler, balık araması, Av ekle'de ekipman

2 Oca 2027, Özcan: "gerekli güncellemeleri yap, bitmiş hâlde görmek istiyorum." Almanya, göletler ve "yakında su yok" uyarısı sürüm 102'ye geçti (`surum-102.md`). Ayrıntılar bekleyen-isler.md'deki maddelerde; taslaklar ONAYLI.
Kural ve functions değişmez. **Yeni APK gerekir (1.10, versionCode 11).** Sıra: APK, sonra uygulama; eski APK 1.9'da hiçbir şey bozulmaz.

## Kapsam
1. [x] **Bütün bildirimlerde aynı kural** (KARAR, 2 Oca, Özcan: "bildirim gitmesi gereken her şeyde aynı kuralı uygula"):
   - Dokununca HER bildirim kendi ekranını açar; uygulama açıkken, arka planda ve kapalıyken aynı.
   - Karşılığı uygulamada görülünce ya da zamanı geçince telefon çubuğundan kalkar, simgedeki sayı düşer.
   - Kodda bulunan eksik: sunucudan gelenlerin hedefi (`go`) var, ama uygulamanın kendi gösterdiği (`bhNotify` → `notify` → `showNote`) HİÇBİR bildirimin hedefi yok: arkadaşlık isteği, yeni arkadaş, mesaj, yeni takipçi, "Senin günün geliyor" ve mera puanı yalnız uygulamayı açıyor. Köprüye hedef eklenir (eski APK'da eski çağrı çalışır); her bildirimde ayrı `PendingIntent` kimliği kullanılır, yoksa hedefler birbirine karışır. Web'de de `notificationclick` aynı hedefe gider.
   - `bhClear` mera etiketini (`sn`+mera) hiç silmiyor. Bütün etiketler tek tabloda toplanır (tür, etiket, hedef, ne zaman kalkar); yeni tür eklenip tabloya yazılmazsa test kalır.

   | Bildirim | Dokununca | Ne zaman kalkar |
   |---|---|---|
   | Mesaj, mesaj isteği | o sohbet | sohbet açılınca |
   | Arkadaşlık isteği, yeni arkadaş | Arkadaşlar | sayfa ya da Bildirimler açılınca |
   | Yeni takipçi | Takipçiler | sayfa ya da Bildirimler açılınca |
   | Beğeni, yorum, yanıt, etiket | o gönderi (yorumda yorum sayfası) | gönderi ya da Bildirimler açılınca |
   | Hikaye etiketi, hikaye beğenisi | o hikaye | hikaye ya da Bildirimler açılınca |
   | Sert hava | Bugün, uyarı | Bildirimler açılınca ya da gün geçince |
   | Benzer şartlar ("Haber ver") | o mera ve karşılaştırma | açılınca ya da gün geçince |
   | Senin günün geliyor | Bildirimler'deki satırı | açılınca ya da gün geçince |
   | Mera puanı | Meralarım (tek meraysa o mera) | Meralarım ya da Bildirimler açılınca, saati geçince |

   - Zamanı geçen bildirim uygulama kapalıyken de kalkmalı: APK'da `setTimeoutAfter`.
2. [x] **Mera puanı bildirimi tek bildirimde**: bekleyen-isler.md 0i.
3. [x] **Balık aramasında seçilen balık listede ve ülkeye göre arama**: 0j. Türkiye süzmesi bu sürümde (`tr` ve eski 68 kart). Öteki ülkelerin verisi henüz yok: orada bugünkü gibi bütün dünya çıkar; veri gelince kod değişmeden çalışacak biçimde yazılır.
4. [x] **"Çapar" → "Çapari"**: 0k.
5. [x] **Av ekle'de ekipman bölümü**: 0l (yer, açılma, "Kayıtlı setlerim", "Set oluştur").
6. [x] **"You've" geçen 7 İngilizce metin**: bekleyen-isler.md, v100 telefon testi.

## Test
- Yukarıdaki tablonun HER satırı: uygulama açık, arka planda, kapalı; dokununca doğru ekran; bakılınca çubuktan kalkma. Sunucudan ve uygulamadan gelen aynı olay iki bildirim olmaz.
- Eski APK (hedefsiz `notify`) ile hata yok. Hesap bağlanmadan dokunma: en çok 10 sn beklenir.
- Aynı saatte 1, 2 ve 6 mera; mera silinmiş; mera bildirimi ayarı kapalı; Pro olmayan.
- Arama: "levrek", "sargoz", "somon", "sarıkuyruk", "levreği" biten adlar; Türkiye ve Amerika; Tüm dünya; yasak tür; Av ekle'de yurt dışı.
- Ekipman: set seç, tek ürün seç, hiç seçme; kapat ve kaydet; seti olmayan; hiç ekipmanı olmayan; "Set oluştur"dan dönünce form ve fotoğraf duruyor; geri tuşu.
- Açık ve koyu tema, TR ve EN, 360 px. Eski testlerin hepsi.

## Durum (2 Oca)
Kodlandı, dalda (`claude/zealous-bohr-z0dr2s`); YAYIN ONAYI BEKLİYOR. Yayından önce Claude sohbeti kontrol edecek. Sıra: APK 1.10 (main'de `apk.yml`), sonra uygulama. Test: `testler/test_v101.py` ve öykünücüde `android/test/bildirim_test.py`.
- Claude'un eklediği: 7 gün'deki "Av hatırlatıcısı" da tabloya girdi (dokununca 7 gün; 7 gün ya da Bildirimler açılınca, saati geçince kalkar). APK'da artık telefona da bildirim olarak düşer; uygulama açık ya da arkadayken çalışır, tamamen kapalıyken çalışmaz (eskiden de öyleydi).
- "levrek" Türkiye'de dört kart gösterir: Levrek, Benekli levrek, Güneş levreği, Perch (tatlısu levreği); dördü de Türkiye'de yaşıyor.
- Öteki ülkelerin verisi `notlar/balik-ulkeleri.json` olarak eklenir (`{"US": ["balık adı", …]}`), `python3 araclar/kartlar.py` çalıştırılır; kod değişmez. O zamana kadar orada bütün dünya çıkar.
- Denemeler (2 Oca): uygulama, kural ve sunucu testlerinin hepsi GitHub'da geçti. APK öykünücüde (Android 14) denendi: 22 bildirim satırı açıkken, arkadayken ve kapalıyken. Bulunup düzeltilen iki hata: (1) birden çok bildirim telefonda tek grupta toplanınca dokunuş hedefi açmıyor, hepsi birden siliniyordu; (2) uygulama kapanıp açılınca eski bildirimin hedefi yeniden açılabiliyordu.
- Öykünücüde denenemeyen: Keşfet'i açan bildirimlerde (gönderi, yorum, hikaye) hedefin telefona ulaştığı öykünücüde, ekranın açıldığı tarayıcı testinde bakıldı; GitHub'ın öykünücüsü Keşfet çizilince çöküyor (v100'de de). Yayından sonra telefonda bakılır.
- APK'lar dalda derlenir, yayınlanmaz: GitHub › Actions › "Bluehook APK" çıktısı `Bluehook-deneme-apk`.
