# Bluehook — Claude Code devir notu

Kullanıcı: Özcan (Türkçe konuşur; kısa, gereksiz açıklamasız yaz). Bu dosya Claude Code'da işi sürdürmek için yazıldı (27 Ara 2026, sürüm 85).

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
- `testler/test.py` — genel otomatik test (`python3 testler/test.py deneme`). `test_hesap.py` (hesap değişince veri ayrılması), `test_yanit.py` (yoruma yanıt). `etiket.sh` her sürüme `deneme-vNN` etiketi koyar.
- Testlerde sayfa 127.0.0.1'den açılır; bu durumda `window.__bh` test kancası açılır (canlıda yok).

## Sürüm çıkarma kuralları
1. Sürüm numarası 4 yerde birlikte artar: `index.html` içinde `<span class="vtag">vNN</span>`, `Bluehook · sürüm NN · DENEME`, `var BH_V=NN;` ve `sw.js` içinde `bit-deneme-vNN`.
2. Önce tüm testler geçmeli. Bir yeri yaparken başka yer bozulmamalı.
3. Özcan "düzelt" ya da "güncelle" demeden düzeltme/yayın yapılmaz; notlar biriktirilir, tek seferde yapılır.
4. Arayüz değişikliği önce resim olarak gösterilir. Taslaklar mevcut ekranlardan başlar, var olan kısımlar izinsiz değiştirilmez.
5. Zip gönderilmez; değişen dosyalar tek tek verilir.
6. Ödeme, plan yükseltme ya da kart gerektiren her iş önce Özcan'la konuşulur.
7. Saatler iki noktalı (14:30). Türkçede "Majör/Minör". Açık temada yüksek puan yeşil. Kurumsal tema her yerde aynı.

## Şu ana kadar yapılanlar (özet)
- v50–v55 hesap (Google/e-posta, kullanıcı adı, hesap silme), Firestore/Storage av eşitleme.
- v56–v75 yeni Bugün tasarımı, temalar, 7 gün eğrisi, geri tuşu sistemi, paylaşım kartı, harita ve yasak bölgeler (TR, KKTC, GKRY, Yunanistan, İtalya, İspanya kısmi, Mısır, Fas), Keşfet, hikaye satırı (örnek).
- v76–v80 arkadaş/takip/engelleme/mesaj, yorumlar + emoji, küfür filtresi, FCM telefon bildirimleri, sert hava uyarısı.
- v81–v84 puan kuralları, Ekipmanlar (Shimano/Daiwa/Veret model önerileri; boy ve atış ağırlığı otomatik), av disiplinleri, başka kullanıcının profil sayfası, Bildirimler'de istek/takipçi/mesaj, ücretsiz/Pro sınırları (arkadaş ekleme ücretsiz, ücretsizde günde 20 mesaj ve 3 paylaşım).
- **v85 (27 Ara, deneme sitesinde):**
  - Aynı telefonda hesap değişince veriler ayrılıyor (`acOn`, `AC_K` listesi, `bit_owner`). Çıkışta veriler `anahtar@uid` olarak saklanıyor, giriş ekranı açılıyor; aynı hesapla girince geri geliyor; misafir verisi giriş yapan hesaba geçiyor.
  - Yorumlarda "Yanıtla" (`cmThread`): "@kullanıcıadı" ile başlayan yorum o kişinin yorumunun altında girintili.
  - Bildirime (`post:pid`) dokununca Keşfet'te gönderi açılıp vurgulanıyor (`cmGoPost`).
  - Hata düzeltmesi: gerçek gönderilerde yorum "Sil" düğmesi hiç görünmüyordu (`cmCList` id/uid taşımıyordu).

## Kalan işler (öncelik sırasıyla)
1. **Yanıt bildirimi (sunucu):** `functions/index.js` içindeki `onCmt` şu an gönderiye daha önce yorum yapan herkese "Yorumuna cevap" gönderiyor. Yorum "@kullanıcıadı" ile başlıyorsa sadece o kişiye "X yorumuna cevap verdi" gitmeli. Deploy gerekli.
2. **Gerçek fotoğraflı hikayeler:** takipçilere/arkadaşlara gider, 24 saatte silinir, izleyen/beğenen listesi, hikayeye yanıt Mesajlar'a düşer + bildirim, "Daha fazla" menüsü (Sil, Kaydet, Gönderi olarak paylaş, Bağlantıyı kopyala, Hikaye ayarları). Firestore + Storage kuralları ve Functions gerekir. Şu an hikayeler yerel/örnek.
3. **Tanışma ekranında ülke/bölge:** şu an sadece Türkiye bölgeleri. Ülke otomatik bulunsun (konum, yoksa telefon dili/bölgesi), "Ülken X olarak kaydedildi, değiştirmek ister misin?" sorulsun. Önce resim göster.
4. **Sert hava Pro bildirimi:** 7 gün içindeki sert hava için tarihli telefon bildirimi; sunucu bildirimi de gün gün yazmalı ("Bugün gök gürültülü sağanak, Yarın kuvvetli rüzgâr").
5. **Elle girilen ekipmanın öğrenilmesi (sunucu):** küfür filtresinden geçer; aynı model 4'ten fazla farklı kullanıcı tarafından girilince öneri listesine eklenir.
6. Profilde takipçi/takip sayıları, Basit–Pro karşılaştırma tablosu, balık kartı çizimleri (Gemini), yeni diller.

## Google Play öncesi eksikler
- Gizlilik politikası ve hesap silme için herkese açık web sayfaları (şu an sadece uygulama içinde).
- Kapalı test: en az 12 kişi, kesintisiz 14 gün.
- APK hedef API 36 olmalı (notlarda 34).
- Open-Meteo ticari plan (~29 $/ay, alınmadan önce Özcan'la konuşulur).
- Google OAuth izin ekranındaki ad "Balık İştah Tahmini" → "Bluehook".
- Veri güvenliği formu; mağaza sürümünde harita Android'in kendi Google haritasına taşınacak.

## Bilinen hatalar / riskler
- Yanıt bildirimi gereksiz geniş gidiyor (madde 1).
- Hikayeler örnek: mesaj gitmediği hâlde "gönderildi" yazıyor (madde 2).
- Ekipmanlarda birimler sabit metrik; ayarlardaki birime göre değişmiyor.
- Çıkışta oturum süresi dolmuşsa yerel avlar sunucuya gönderilmeden saklanır (veri kaybolmaz, aynı hesapla girince gönderilir).
