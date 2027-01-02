# Sürüm 101: Almanya kuralları ve ücretli göletler (hazırlanıyor, "güncelle" denmeden başlanmaz)

## Hazır
1. **Almanya iç su kuralları**: `notlar/ulkeler/almanya-sinirlar.json` ve `almanya-eyaletler.json`. Kart, Av ekle uyarısı ve paylaşım engeli avın yapıldığı eyalete göre çalışır. `max` (en çok boy) yeni. Eyalet sınırına 2 km'den yakında tek eyalet varsayılmaz.

## Kodlamadan önce tamamlanacak
2. **Ücretli göletler**: karar bekleyen-isler.md'de. `almanya-goletler.json` içinde 17 göletin su sınırı hazır (`sinir`: gölet başına çokgen listesi, [enlem, boylam]). Balıkçı kıyıda durduğu için çokgenin 20 m çevresi de gölet sayılır; Klein Wall, Zippelsförde ve Ermstal'da dere yakın, orada 10 m. Sınırlar OpenStreetMap'ten: uygulamada "© OpenStreetMap katkıcıları" kaynağı yazılmalı. Adaylar doğrulanacak. Sınırı olmayan gölet kullanılmaz.
3. **Ekranlar ONAYLANDI** (1 Oca, Özcan): `almanya-ekran-taslak-1.png` ve `-2.png` (kartta eyalet kuralı, Av ekle'de gölet adı, "Bu gölet listede yok", av raporunda gölet adı). **Gölet kuralı: `golet-kurali.md` MUTLAKA okunur**; paylaşımı açan şartlar ve zorunlu testler oradadır. Sunucu ve kural değişikliği gerekir (sıra: kurallar, functions, uygulama).
4. Notların İngilizcesi (`not`, `genel`, `golet`).

5. **Av ekle'de "yakında su yok" uyarısı** (sürüm 100'den buraya alındı, 2 Oca): su verisinin kaynağı, kullanım sınırı ve lisansı denetlenmeden kodlanmaz. Ayrıntı: `balik-puani/oku.md` sonu, taslak `yakinda-su-yok-taslak.png`.

6. **Mera puanı bildirimi** (KARAR, 2 Oca): tek bildirimde toplanır, dokununca Meralarım açılır, saati geçen kalkar. Ayrıntı: bekleyen-isler.md 0i. Yeni APK gerekir.
7. **"You've" geçen 7 İngilizce metin**: bekleyen-isler.md, v100 telefon testi.
8. **Balık aramasında ülke ve seçili balık** (KARAR, 2 Oca): bekleyen-isler.md 0j. Tür-ülke verisi gelmeden ülke süzmesi kodlanmaz; seçilen balığın listede görünmesi beklemez.
9. **"Çapar" → "Çapari"**: bekleyen-isler.md 0k.
10. **Av ekle'de ekipman bölümü kapalı gelir**: bekleyen-isler.md 0l.

## Test
- Her eyaletten bir noktayla boy, dönem ve yasak tür; yıl dönümünü aşan dönemler; eyalet sınırı; gölet içinde ve dışında av; telefonu gölette olmadan haritadan seçilen yer (gölet kuralı uygulanmaz); Türkiye'deki avda hiçbir şey değişmez.
