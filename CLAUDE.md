# Bluehook — Claude Code devir notu

Kullanıcı: Özcan (Türkçe konuşur; kısa, gereksiz açıklamasız yaz). Bu dosya Claude Code’da işi sürdürmek için yazıldı (deneme sürüm 100 yayında, 2 Oca 2027).

## Notlar (her oturumda okunur)
Aşağıdaki `@` ile başlayan notlar her oturumda kendiliğinden yüklenir. Yeni karar, kural ya da iş çıkınca ilgili nota hemen ekle ve aynı commit’te gönder. Biten iş bekleyen-isler.md’den `notlar/arsiv/`e taşınır (silinmez); içindeki kalıcı karar calisma-kurallari.md’ye, teknik bilgi teknik.md’ye yazılır.
- @notlar/calisma-kurallari.md — Özcan ile çalışma ve uygulamanın kalıcı kuralları
- @notlar/bekleyen-isler.md — sıradaki işler, açık kararlar ve telefon testleri
- @notlar/aktivite-puani.md — puan araştırması, kararlar ve açık konular
- @notlar/magaza-oncesi.md — Google Play öncesi yapılacaklar ve mağaza sonrası planlar
- @notlar/uzantilar.md — kurulacak Claude Code uzantıları; her oturumun başında kurulu mu diye kontrol et

**Kendiliğinden yüklenmeyenler (gerekince oku):**
- `notlar/teknik.md`: veri alanları, sunucu kayıtları, kod kuralları, test dosyaları. `deneme/`, `functions/`, `kurallar/` ya da `testler/` içinde kod değiştirmeden önce MUTLAKA okunur.
- `notlar/surum-97.md`: sürüm 97’nin kapsamı ve kararları. Keşfet, Av raporu, "Haber ver", Meralarım penceresi ya da "Seç" listesi değişirken ve sürüm 98 (balık listesi, madde 8) yapılırken.
- `notlar/surum-98.md`: sürüm 98’in kapsamı ve kararları (v97 testinin düzeltmeleri, yeni balık kartları, ülkeye göre liste ve sınırlar). Yayında.
- `notlar/surum-99.md`: sürüm 99’un kapsamı ve kararları (yeni kartlar, Keşfet'te ülke filtresi). Yayında.
- `notlar/surum-100.md`: sürüm 100'ün kapsamı (70 yeni kart, v98-v99 testinin düzeltmeleri, mesajlar, Keşfet ülke listesi). Yayında.
- `notlar/kartlar-70.md`: 70 yeni balık kartı ve zehir uyarıları; sürüm 100'de okunur.
- `notlar/surum-101.md`: sürüm 101 (bildirimlerde tek kural, balık araması, Av ekle'de ekipman bölümü; APK 1.10). Kodlandı, yayın onayı bekliyor.
- `notlar/surum-102.md`: ondan sonraki sürüm (Almanya kuralları, ücretli göletler, "yakında su yok" uyarısı).
- `notlar/balik-puani/oku.md`: balığa göre puan (Pro), onay bekliyor.
- `notlar/golet-kurali.md`: Almanya ücretli gölet kuralı; gölet, eyalet sınırı ya da paylaşım engeli kodlanırken MUTLAKA okunur.
- `notlar/arsiv/surum-arsivi.md`: hangi sürümde ne yapıldı; yeni sürüm bitince buraya bir satır eklenir.
- `notlar/arsiv/bekleyen-isler-biten.md`, `test-notlari.md`, `claude-md-eski.md`, `degisen-satirlar.md`: eski bir kararın ayrıntısı, ilk metni ya da eski bir hatanın geçmişi sorulunca.

Gizli ayrıntılar (e-posta, tutarlar, özel bağlantılar) depoda yok; Özcan'ın Claude sohbetinde duruyor. Firebase deploy ve kural değişiklikleri de oradan (Claude, Chrome ve Cloud Shell ile) yapılıyor; bu oturumda deploy gerekirse Özcan'a söyle.

## Amaç
Bluehook, dünya genelinde amatör balıkçılar için bir balık avı tahmin uygulaması (PWA + Android APK sarmalayıcı). Türkiye'ye özel değil, globaldir; liste/içerik "Türkiye'de kullanılan" diye süzülmez.
- Aktivite puanı (0–100) uygulamanın kalbi: hava, rüzgâr, dalga, basınç, ay, güneş, akıntı, su sıcaklığı. Majör = 80+, Minör = 60–79 (aya göre değil, toplam puana göre). Sert havada (dalga > 2 m ya da rüzgâr ≥ 30 km/s) puan en fazla 40.
- Av günlüğü, Keşfet (topluluk akışı), takip/arkadaş/mesaj, Ekipmanlar, Meralarım, harita (Google + yasak bölgeler), Balıklar rehberi, Pro abonelik.

## Depo yapısı
- `deneme/` — deneme sürümü (asıl geliştirme burada). https://karacaozcan.github.io/fisher/deneme/
- Kök `index.html`, `sw.js` — canlı sürüm (eski, v49). Sunucu adımları bitince topluca canlıya alınacak.
- `deneme/index.html` — tek dosyalık uygulama (~2,4 MB; HTML+CSS+JS bir arada). Ana kod `{ ... }` bloğu içinde; `const` değişkenler global değil.
- `deneme/sw.js` — çevrimdışı önbellek (`const V='bit-deneme-vNN'`).
- `functions/index.js` — Firebase Cloud Functions (telefon bildirimleri: beğeni, yorum, takip, mesaj, sert hava). Firebase projesi `kanca-62393`, bölge europe-west3.
- `android/` — APK sarmalayıcı (Bluehook / Bluehook Pro / Deneme). Release: `apk-deneme`.
- `kurallar/firestore.txt` — konsoldaki Firestore kurallarının tam kopyası; kural değişince ikisi birlikte güncellenir. `hikaye-storage.txt` Storage kuralının hikaye bölümü.
- `testler/hepsi.sh`: bütün testler (yeni test dosyası kendiliğinden katılır; kural testi Java 25 ister). GitHub'da uygulama, sunucu, kural ya da test değişince aynı betik çalışır (`deneme-test.yml`). Tarayıcı testlerde dışarıya kapalıdır (`--host-resolver-rules`): sayfadaki engel çevrimdışı katmanı (sw.js) kapsamaz, gerçek Firebase'e gidebilir.
- `araclar/`: `kartlar.py` (`notlar/yeni-kartlar.json` → uygulama; balık kartı değişince çalıştırılır), `turkiye_siniri.py` (Türkiye suları sınırı), `ulkeler.py` (ülke sınırları, `ulke.json`).
- `etiket.sh` her sürüme `deneme-vNN` etiketi koyar.
- Testlerde sayfa 127.0.0.1'den açılır; bu durumda `window.__bh` test kancası açılır (canlıda yok).

## Sürüm çıkarma kuralları
1. Sürüm numarası 4 yerde birlikte artar: `index.html` içinde `<span class="vtag">vNN</span>`, `Bluehook · sürüm NN · DENEME`, `var BH_V=NN;` ve `sw.js` içinde `bit-deneme-vNN`. `testler/surum_kontrol.sh` denetler (GitHub testinde ve her `git push` öncesinde kendiliğinden). Yeni sürüm `/surum` ile çıkarılır.
2. Önce tüm testler geçmeli. Bir yeri yaparken başka yer bozulmamalı.
3. Özcan "düzelt" ya da "güncelle" demeden düzeltme/yayın yapılmaz; notlar biriktirilir, tek seferde yapılır.
4. Arayüz değişikliği önce resim olarak gösterilir. Taslaklar mevcut ekranlardan başlar, var olan kısımlar izinsiz değiştirilmez.
5. Zip gönderilmez; değişen dosyalar tek tek verilir.
6. Ödeme, plan yükseltme ya da kart gerektiren her iş önce Özcan'la konuşulur.
7. Saatler iki noktalı (14:30). Türkçede "Majör/Minör". Açık temada yüksek puan yeşil. Kurumsal tema her yerde aynı.

## Google Play öncesi eksikler (özet; ayrıntı notlar/magaza-oncesi.md)
- Gizlilik politikası ve hesap silme için herkese açık web sayfaları.
- Kapalı test: en az 12 kişi, kesintisiz 14 gün.
- APK hedef API 36.
- Open-Meteo ticari plan (önce Özcan'la konuşulur).
- Google OAuth izin ekranındaki ad "Balık İştah Tahmini" → "Bluehook".
- Veri güvenliği formu; mağaza sürümünde harita Android'in kendi Google haritasına taşınacak.
