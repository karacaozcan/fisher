# Sürüm 99: yeni kartlar ve Keşfet'te ülke filtresi

1 Oca 2027, Özcan: sürüm bölündü ("koda çok yüklenmemek adına"). Almanya kuralları ve göletler sürüm 101'de (`surum-101.md`), balığa göre puan ayrı bir sürümde (`balik-puani/oku.md`, onay bekliyor). "Güncelle" denmeden başlanmaz.

**Durum (1 Oca):** üç madde kodlandı, testler geçti; kurallar, dizinler ve functions YAYINDA (1 Oca 16:20; Claude sohbeti). Dizinler hazır, `srv/cc` oluştu: 16 gönderi, 0 hata; 15'i TR. Bir eski gönderide (Minekop, 28 Ara) yer bilgisi olmadığı için ülke bulunamadı, yalnız "Tüm dünya"da görünür. Uygulama da YAYINDA (1 Oca; APK değişmedi).

## Kapsam
1. [x] **Balık kartı derinlikleri**: `python3 araclar/kartlar.py` çalıştırılır (35 kart düzeltildi, 14 kart eklendi).
2. [x] **14 yeni kart HAZIR** (1 Oca; çizimleri Özcan onayladı, `cizim/onayli/`): Gölge balığı, Kocaağız, Tatlı su gelinciği, Alp, Kaynak, Göl ve Deniz alabalığı, Koregon, Karaburun, Orfe, Tuna alabalığı, Somon (Atlantik somonu), Tarpon, Orfoz - Dev (Goliath). `kartlar.py` çalışınca uygulamaya girer; test_v98'deki "74 yeni kart, toplam 142" sayıları 88 ve 156 olur. "somon" arama adı şimdi Karadeniz alabalığında: oradan çıkarılır ("karadeniz somonu" kalır), yoksa "somon" yazınca yanlış kart da çıkar. Tarpon ve Goliath ABD listesinde çıkar; Afrika (Senegal–Kongo), Karayipler, Meksika ve Brezilya listeleri hazırlanınca oralara da eklenir. Alman sınır verisinde bu türler `tur`a taşındı. Koregon kartı Große Maräne, Blaufelchen, Felchen ve Renke kurallarını birlikte karşılar. Derinliği kaynakta olmayanlarda sayı yazılmadı. Dönem ve yem 1 Oca'da av kaynaklarıyla karşılaştırıldı, 8 kart düzeltildi:
   - İki ayrı kaynakla uyan: Kocaağız, Orfe, Tatlı su gelinciği, Somon, Deniz alabalığı, Tuna alabalığı. Tek rehber ya da forum bilgisi: Gölge balığı, Alp, Kaynak ve Göl alabalığı, Karaburun, Koregon (Koregon'da kaynaklar ayrılıyor).
   - Kaynağın ayı Almanya'da yaygın yasağa girince kartta yasaksız bölüm yazıldı (Gölge balığı kaynakta Eylül–Şubat, Tuna alabalığı Kasım–Mart, Alp ve Kaynak alabalığı Ekim'e kadar).

   - Alman sınır verisi bu sürüme girmez; yeni kartlar öteki ülkelerdeki gibi "Bu ülkenin kuralını resmî kaynaktan kontrol et" der. 74 kartın dönem ve yem kontrolü sürüyor, düzeltme çıkarsa sonraki sürüme kalır.

3. [x] **Keşfet'te ülke filtresi** (KARAR, 1 Oca, Özcan: örnek 1, "yer kaplamıyor"; taslak `kesfet-ulke-filtresi-taslak.png`): üstte "+" düğmesinin solunda dünya simgesi. Dokununca alttan "Ülke seç" açılır: kendi ülkesi en üstte ("Senin ülken"), "Tüm dünya", arama kutusu, tik kutulu ülkeler, "Yalnız ülkem" ve "Göster". Başta yalnız kendi ülkesi işaretli; seçim hatırlanır. Kendi gönderileri filtreden etkilenmez.
   - Gönderiye paylaşırken ülke kodu yazılır (kural ve sunucu değişir); eski gönderilerin ülkesi doldurulur. Ülkesi bilinmeyen gönderi yalnız "Tüm dünya"da çıkar.
   - KARAR (1 Oca, Özcan): altta ikinci bir pencere ya da "Tüm dünyayı göster" düğmesi YOK. Her şey otomatik kendi ülkesiyle çalışır: paylaşırken ülke sorulmaz, kendiliğinden yazılır; seçilen ülkelerde gönderi yoksa kendi ülkesinin gönderileri çıkar (bu kısım 1 Oca'da değişti: bekleyen-isler.md 0c). Orada da yoksa yalnız kısa "Henüz paylaşım yok" yazısı.
   - KARAR (1 Oca, Özcan): konumu gizli gönderide ülke belli olabilir; o da ülkesine göre filtrelenir. Gönderiye yalnız ülke kodu yazılır: şehir, bölge, koordinat ve Almanya'da eyalet YAZILMAZ. Kartta ve raporda yine "Konum gizli" görünür, ülke adı ayrıca yazılmaz. Gizlilik politikasına eklenir.
   - KARAR (1 Oca, Özcan ONAYLADI): filtre yalnız Keşfet'tedir. Hikayede ülke filtresi yok (takipçiler ve arkadaşlar görür). "Herkes"e paylaşılan gönderiyi, o ülkeyi seçen her ülkeden kullanıcı görür; konum gizli olsa da. "Sadece arkadaşlar" gönderisi bundan etkilenmez.
   - Konumsuz kaydedilen avda ülke kullanıcının kayıtlı ülkesinden gelir.

## Yayın sırası
Kural ve functions değişir (gönderide ülke kodu). İlk üçünü Claude sohbeti yayınlar:
1. Kurallar: `kurallar/firestore.txt`.
2. Dizinler: `kurallar/firestore.indexes.json` (yeni: `posts` cc+ts ve uid+ts). Kurulması birkaç dakika sürebilir; kurulmadan uygulama son 60 gönderiyi telefonda süzer.
3. Functions: `index.js` ile birlikte yeni `ulke.js` ve `ulke.json` da yüklenir. Yeni işlev `onPostCc`. Eski gönderilerin ülkesini `stClean` ilk çalışmasında (her saatin 17. dakikası) doldurur; `srv/cc` kaydı oluşunca bitmiştir.
4. Uygulama: `srv/cc` oluştuktan sonra, Özcan "yayında" deyince. Yoksa eski gönderiler yalnız "Tüm dünya"da görünür.

## Kodlarken alınan kararlar (Özcan'a söylenir)
- Ülke, telefondaki sınır dosyasından bulunur (`ulke.json`; internetsiz çalışır, konum başka hizmete gitmez). Denizde en yakın kıyının ülkesi. Sınıra 1-2 km yakın yerde komşu ülke çıkabilir.
- "Kendi ülken" son gerçek konumdan gelir; haritada başka yere bakmak değiştirmez, başka ülkeye gidince değişir. Konum yoksa telefonun bölge ayarı.
- "Tüm dünya" işaretlenince ülkeler kalkar, ülke seçilince "Tüm dünya" kalkar. Hiçbiri işaretli değilse kendi ülkesi.
- "Sadece arkadaşlar" gönderisine ülke kodu yazılmaz (filtreye girmediği için gerekmez).
- KKTC'de ülke "Kıbrıs" çıkar (resmî ülke kodu olmadığı için).
- "somon" yazınca Somon seçilir, Tuna alabalığı (tuna somonu) altta öneri kalır, Karadeniz alabalığı çıkmaz.
- Karaburun ve Kocaağız yer adı da olduğu için mera adı olarak serbest.

## Test
- Eski avlar, gönderiler ve favoriler yeni kartlardan etkilenmez; "somon" yazınca Somon çıkar; yeni resimler çevrimdışı açılır.
- Filtre: yalnız kendi ülkesi, birden çok ülke, "Tüm dünya", gönderisi olmayan ülke (kendi ülkesine döner), konumu gizli gönderi (ülke filtresine girer, ülke adı hiçbir yerde yazmaz), konumsuz av, ülkesi bilinmeyen eski gönderi, "Sadece arkadaşlar", kendi gönderisi.
- Gönderi kaydında ülke kodundan başka yer bilgisi olmadığını sınayan test.
