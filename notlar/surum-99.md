# Sürüm 99: kapsam (hazırlanıyor, "güncelle" denmeden başlanmaz)

## Hazır
1. **Balık kartı derinlikleri**: `python3 araclar/kartlar.py` çalıştırılır (35 kart düzeltildi).
2. **Almanya iç su kuralları**: `notlar/ulkeler/almanya-sinirlar.json` ve `almanya-eyaletler.json`. Kart, Av ekle uyarısı ve paylaşım engeli avın yapıldığı eyalete göre çalışır. `max` (en çok boy) yeni. Eyalet sınırına 2 km'den yakında tek eyalet varsayılmaz.

## Kodlamadan önce tamamlanacak
3. **Ücretli göletler**: karar bekleyen-isler.md'de. `almanya-goletler.json` içinde 17 göletin su sınırı hazır (`sinir`: gölet başına çokgen listesi, [enlem, boylam]). Balıkçı kıyıda durduğu için çokgenin 20 m çevresi de gölet sayılır; Klein Wall, Zippelsförde ve Ermstal'da dere yakın, orada 10 m. Sınırlar OpenStreetMap'ten: uygulamada "© OpenStreetMap katkıcıları" kaynağı yazılmalı. Adaylar doğrulanacak. Sınırı olmayan gölet kullanılmaz.
4. **Taslaklar (Özcan onaylar)**: kartta eyalet kuralı, Av ekle'de gölet adı, "Bu gölet listede yok" bildirimi, av raporunda gölet adı.
5. Notların İngilizcesi (`not`, `genel`, `golet`).
6. **11 Alman tatlı su türünün kartı** (karar 1 Oca; liste bekleyen-isler.md'de): bilgiler ve çizimler. Özcan bilgisayarı açınca başlanır.

## Test
- Her eyaletten bir noktayla boy, dönem ve yasak tür; yıl dönümünü aşan dönemler; eyalet sınırı; gölet içinde ve dışında av; telefonu gölette olmadan haritadan seçilen yer (gölet kuralı uygulanmaz); Türkiye'deki avda hiçbir şey değişmez.
