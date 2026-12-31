# Sürüm 98: v97 testinin düzeltmeleri

Özcan 31 Ara'da "yeni versiyon yayınlamak istiyorum, koda verelim" dedi. Küçük düzeltme sürümüdür. Ayrıntı ve metinler `bekleyen-isler.md` içinde "v97 testinde verilen kararlar" ve "v97 testinde bulunan hatalar" başlıklarındadır; burada kapsam ve sıra yazar.

## Kapsam
1. [ ] **Av ekle eski değerleri taşımasın** (en önemlisi). Kaydetmeden çıkınca da, kaydettikten sonra da form baştan başlar; saat o anki saat, konum o anki yer. "Haritadan seç"e gidip dönünce ve "Vazgeç" deyince yazılanlar silinmez. "Konumu gizli tut" da kapalı başlar.
2. [ ] **Sunucu:** düz mesajın telefon bildiriminde "Fotoğraf gönderdi" yerine mesajın kendisi yazar (`functions/index.js`, `onMsg`).
3. [ ] Sohbete girince klavye kendiliğinden açılmaz; yalnız "Mesaj yaz" kutusuna dokununca açılır.
4. [ ] Sohbet açılınca en son mesaja tam iner (gönderi kutusunun resmi sonradan yüklense de).
5. [ ] Meralarım'daki takip satırı: küçük mavi hap, içi dolu sarı zil, "1 avın şartları meralarında aranıyor ›". Görünüm onaylı.
6. [ ] Takip penceresinde "60 gün kaldı" yerine bitiş tarihi ("Takip 1 Mart'a kadar sürüyor").
7. [ ] Av raporundaki soru: "Bu şartlar meralarından birinde oluşunca haber verelim mi?"
8. [ ] Balık kartındaki zehir uyarısı, ekranın başka yerine dokununca da kapanır; içine dokunmak ve kaydırmak kapatmaz; geri tuşu önce onu kapatır.
9. [ ] Av ekle'de yer haritadan gelmişse düğmede "Haritadan seçildi" yazar.
10. [ ] İngilizcede Ayarlar'daki "Mera puanı bildirimi (Pro)" satırı tam çevrilir.

## Bu sürümde YOK
- Fotoğrafsız gönderiye düzenlerken fotoğraf ekleme ve "Bildirimlerin kapalı · Aç" uyarısı: önce taslak gösterilecek.
- Yeni balık kartları, yeni resimler, ülkeye göre balık listesi ve sınırlar (8 çizim yenileniyor): sürüm 99.
- ABD ve Almanya yasak bölgeleri: doğrulama bitince.

## Yayın sırası
Bütün testler geçer → Claude sohbeti functions'ı yayınlar → Özcan "yayında" deyince uygulama `/surum` ile çıkar. Firestore kuralı değişmez.
