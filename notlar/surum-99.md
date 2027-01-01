# Sürüm 99: kapsam (hazırlanıyor, "güncelle" denmeden başlanmaz)

## Hazır
1. **Balık kartı derinlikleri**: `python3 araclar/kartlar.py` çalıştırılır (35 kart düzeltildi, 11 kart eklendi).
2. **Almanya iç su kuralları**: `notlar/ulkeler/almanya-sinirlar.json` ve `almanya-eyaletler.json`. Kart, Av ekle uyarısı ve paylaşım engeli avın yapıldığı eyalete göre çalışır. `max` (en çok boy) yeni. Eyalet sınırına 2 km'den yakında tek eyalet varsayılmaz.

## Kodlamadan önce tamamlanacak
3. **Ücretli göletler**: karar bekleyen-isler.md'de. `almanya-goletler.json` içinde 17 göletin su sınırı hazır (`sinir`: gölet başına çokgen listesi, [enlem, boylam]). Balıkçı kıyıda durduğu için çokgenin 20 m çevresi de gölet sayılır; Klein Wall, Zippelsförde ve Ermstal'da dere yakın, orada 10 m. Sınırlar OpenStreetMap'ten: uygulamada "© OpenStreetMap katkıcıları" kaynağı yazılmalı. Adaylar doğrulanacak. Sınırı olmayan gölet kullanılmaz.
4. **Ekranlar ONAYLANDI** (1 Oca, Özcan): `almanya-ekran-taslak-1.png` ve `-2.png` (kartta eyalet kuralı, Av ekle'de gölet adı, "Bu gölet listede yok", av raporunda gölet adı). **Gölet kuralı: `golet-kurali.md` MUTLAKA okunur**; paylaşımı açan şartlar ve zorunlu testler oradadır. Sunucu ve kural değişikliği gerekir (sıra: kurallar, functions, uygulama).
5. Notların İngilizcesi (`not`, `genel`, `golet`).
6. **14 yeni kart HAZIR** (1 Oca; çizimleri Özcan onayladı, `cizim/onayli/`): Gölge balığı, Kocaağız, Tatlı su gelinciği, Alp, Kaynak, Göl ve Deniz alabalığı, Koregon, Karaburun, Orfe, Tuna alabalığı, Somon (Atlantik somonu), Tarpon, Orfoz - Dev (Goliath). `kartlar.py` çalışınca uygulamaya girer; test_v98'deki "74 yeni kart, toplam 142" sayıları 88 ve 156 olur. "somon" arama adı şimdi Karadeniz alabalığında: oradan çıkarılır ("karadeniz somonu" kalır), yoksa "somon" yazınca yanlış kart da çıkar. Tarpon ve Goliath ABD listesinde çıkar; Afrika (Senegal–Kongo), Karayipler, Meksika ve Brezilya listeleri hazırlanınca oralara da eklenir. Alman sınır verisinde bu türler `tur`a taşındı. Koregon kartı Große Maräne, Blaufelchen, Felchen ve Renke kurallarını birlikte karşılar. Derinliği kaynakta olmayanlarda sayı yazılmadı. Dönem ve yem 1 Oca'da av kaynaklarıyla karşılaştırıldı, 8 kart düzeltildi:
   - İki ayrı kaynakla uyan: Kocaağız, Orfe, Tatlı su gelinciği, Somon, Deniz alabalığı, Tuna alabalığı. Tek rehber ya da forum bilgisi: Gölge balığı, Alp, Kaynak ve Göl alabalığı, Karaburun, Koregon (Koregon'da kaynaklar ayrılıyor).
   - Kaynağın ayı Almanya'da yaygın yasağa girince kartta yasaksız bölüm yazıldı (Gölge balığı kaynakta Eylül–Şubat, Tuna alabalığı Kasım–Mart, Alp ve Kaynak alabalığı Ekim'e kadar).

7. **Keşfet'te ülke filtresi** (KARAR, 1 Oca, Özcan: örnek 1, "yer kaplamıyor"; taslak `kesfet-ulke-filtresi-taslak.png`): üstte "+" düğmesinin solunda dünya simgesi. Dokununca alttan "Ülke seç" açılır: kendi ülkesi en üstte ("Senin ülken"), "Tüm dünya", arama kutusu, tik kutulu ülkeler, "Yalnız ülkem" ve "Göster". Başta yalnız kendi ülkesi işaretli; seçim hatırlanır. Kendi gönderileri filtreden etkilenmez.
   - Gönderiye paylaşırken ülke kodu yazılır (kural ve sunucu değişir); eski gönderilerin ülkesi doldurulur. Ülkesi bilinmeyen gönderi yalnız "Tüm dünya"da çıkar.
   - KARAR (1 Oca, Özcan): altta ikinci bir pencere ya da "Tüm dünyayı göster" düğmesi YOK. Her şey otomatik kendi ülkesiyle çalışır: paylaşırken ülke sorulmaz, kendiliğinden yazılır; seçilen ülkelerde gönderi yoksa kendi ülkesinin gönderileri çıkar. Orada da yoksa yalnız kısa "Henüz paylaşım yok" yazısı.
   - KARAR (1 Oca, Özcan): konumu gizli gönderide ülke belli olabilir; o da ülkesine göre filtrelenir. Gönderiye yalnız ülke kodu yazılır: şehir, bölge, koordinat ve Almanya'da eyalet YAZILMAZ. Kartta ve raporda yine "Konum gizli" görünür, ülke adı ayrıca yazılmaz. Gizlilik politikasına eklenir.
   - KARAR (1 Oca, Özcan ONAYLADI): filtre yalnız Keşfet'tedir. Hikayede ülke filtresi yok (takipçiler ve arkadaşlar görür). "Herkes"e paylaşılan gönderiyi, o ülkeyi seçen her ülkeden kullanıcı görür; konum gizli olsa da. "Sadece arkadaşlar" gönderisi bundan etkilenmez.
   - Konumsuz kaydedilen avda ülke kullanıcının kayıtlı ülkesinden gelir.

## Test
- Her eyaletten bir noktayla boy, dönem ve yasak tür; yıl dönümünü aşan dönemler; eyalet sınırı; gölet içinde ve dışında av; telefonu gölette olmadan haritadan seçilen yer (gölet kuralı uygulanmaz); Türkiye'deki avda hiçbir şey değişmez.
