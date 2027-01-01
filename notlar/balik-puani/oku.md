# Balığa göre puan (Pro): gruplar ve formül

1 Oca 2027, Özcan istedi: genel puan herkese aynen kalır; Pro kullanıcı seçtiği balığın puanını görür. Türler, benzer şartlarda yaşayan ve beslenenler birlikte olacak biçimde gruplandı; kapsam dünya suları. **EKRAN ONAYLANDI (1 Oca, Özcan; `taslak-1.png`, `taslak-2.png`). Formül (ağırlıklar, "mevsim" kalemi) onayını bekliyor; "güncelle" denmeden kodlanmaz.** Ekran: `taslak-1.png`, `taslak-2.png`. Kod: `formul.js`. Kart başına değerler: `turler.json`. KARAR (1 Oca, Özcan): düğme ücretsiz kullanıcıda da görünür (yanında küçük "PRO", puan görünmez); düğme küçük, içinde balık simgesi ya da resmi YOK (yükseklik 26, yazı 12 px). KARAR (1 Oca, Özcan): düğme haritanın karşısında, aşağıda kalır (puan kartının içine girmez); karttaki "Olası aktivite puanı" yazısı değişmez; balığa göre puanın ekranlarında "Genel puan" değil "Ortalama puan" yazılır.

## Nasıl hesaplanır
`puan = su sıcaklığı çarpanı × (ışık + dalga + akıntı ya da debi + basınç + ay)`; beş kalemin ağırlığı gruba göre değişir, sonuç 0–100'e yayılır (ham 0,52 → 0; 0,92 → 100).
- **Su sıcaklığı çarpandır:** balık kendi aralığının dışında beslenmiyorsa ışık ve dalga ne kadar uygun olsa da puan düşer. Aralık her TÜRÜN kendisine aittir, grubun değil.
- **Işık:** türün beslenme saatine göre beş düzen (gündüz, gece, gün doğumu/batımı, gün doğumu/batımı ve gece, her saat).
- **Dalga:** grubun sevdiği aralık; köpük avcıları 0,4–1,3 m, durgun su balıkları 0–0,5 m.
- **Akıntı:** meranın son 14 gün normaline oranı (aktivite-puani.md'deki karar). Nehirde debi kalemi.
- **Basınç 10, ay 5:** bilimsel dayanakları zayıf olduğu için payları küçük. Basınç değerleri Özcan'ın verdiği tablo.
- Sert havada (dalga > 2 m ya da rüzgâr ≥ 30 km/s) en fazla 40: aynı kural.
- Tatlı suda su sıcaklığı tahmini olduğundan çarpan yumuşatılır (göl 0,8, nehir 0,5).
- Verisi olmayan kalem hesaptan çıkar, ağırlığı ötekilere dağılır. Su sıcaklığı ya da su hareketinin (dalga, akıntı, debi) tamamı bilinmiyorsa balığa göre puan HİÇ verilmez; ekranda yalnız genel puan kalır.

## Gruplar
| No | Grup | Ortak özellik | Işık | Dalga | Akıntı/debi | Basınç | Ay | Kartlar |
|---|---|---|---|---|---|---|---|---|
| 1 | Köpük avcıları | Dalgalı, köpüklü kıyı; alacakaranlık ve gece | 32 | 33 | 20 | 10 | 5 | Çinekop, Levrek, Lüfer, Deniz alabalığı |
| 2 | Köpükte dipten yiyenler | Dalganın karıştırdığı kum ve kaya dibi | 28 | 37 | 20 | 10 | 5 | Granyöz, Karagöz, Melanurya, Mırmır, Minekop, Sargoz, Yaladerma, Sivriburun karagöz |
| 3 | Durgun su balıkları | Sakin, berrak, sığ su | 35 | 30 | 20 | 10 | 5 | Kefal, Çipura, İsparoz, Lokum - Gümüş, Sarpa, Sokar, Gırtgırt |
| 4 | Kaya ve çayır, gündüzcüler | Kayalık ve deniz çayırı; ışıkta avlanır | 35 | 25 | 25 | 10 | 5 | Fangri, İskatarya, Mercan, Sinarit, Trança, Domuz balığı, Dülger, Papağan balığı, Iskaroz, Hani, Yazılı hani, Kaya balığı, Lapin, Gün balığı, Tetik balığı - Kraliçe, Tetik balığı - Titan, Tetik balığı - Okyanus |
| 5 | Kovuk ve gece balıkları | Kovuk, taş arası; loşta ve karanlıkta | 40 | 20 | 25 | 10 | 5 | Lipsöz, Çizgili lahoz - Plaka gridası, Eşkina, İskorpit, Kum gridası, Züber - Şeytan, Aslan balığı, Ateş balığı, Lagos - Portakal benekli, Mığrı, Müren, Gelincik, Köpekbalığı - Hemşire, Orfoz - Dev (Goliath) |
| 6 | Kıyıda hızlı avcılar | Burun, akıntı, yem balığı sürüsü | 30 | 20 | 35 | 10 | 5 | Akya, Kuzu balığı, Barakuda, Iskarmoz, Yazılı orkinos, Palamut, Ceylan balığı, Tral, Çatal balığı, İskender balığı, Köpekbalığı - Boğa, Köpekbalığı - Kaplan, Köpekbalığı - Karayüzgeç, Köpekbalığı - Limon, Köpekbalığı - Atlantik sivriburun, Sarı tral |
| 7 | Açık deniz | Açık su; akıntı ve su sıcaklığı | 30 | 20 | 35 | 10 | 5 | Lambuka, Mavi yüzgeçli orkinos, Albakor, Kılıç balığı |
| 8 | Küçük sürü balıkları | Liman ve kıyı suyu; sakin deniz | 40 | 25 | 20 | 10 | 5 | İstavrit, İzmarit, Kolyoz, Kupez, Uskumru, Zargana, İbikli, Sardalya, Tirsi, Gümüş balığı, Hamsi |
| 9 | Kum ve çamur dibi | Dibe yapışık ya da dipte arayan | 35 | 20 | 30 | 10 | 5 | Barbun, Dil balığı, Kalkan balığı, Kırlangıç, Mezgit, Pisi, Tekir, Trakonya, Vatoz, Barbun - Paşa (sarı çizgili), Kedi balığı, Köpekbalığı - Adi, Mercan - Kılkuyruk, Lokum - Zurna, Elektrik balığı |
| 10 | Nehir ağzı ve lagün (sıcak deniz) | Gelgit ve akıntı ağızları | 30 | 20 | 35 | 10 | 5 | Köpekbalığı - Küçük çekiç, Tarpon |
| 11 | Soğuk su balıkları | Alabalık, somon; serin ve akan su | 30 | 20 | 35 | 10 | 5 | Alabalık (doğal), Gökkuşağı alabalığı, Gölge balığı, Alp alabalığı, Kaynak alabalığı, Göl alabalığı, Koregon, Tuna alabalığı, Somon |
| 12 | Tatlı su avcıları | Göz ile avlanır; rüzgârlı, bulutlu gün | 35 | 25 | 25 | 10 | 5 | Fırat turnası, Perch, Tatlı su turnası, Güneş levreği, Kocaağız |
| 13 | Tatlı suda loş ışık avcıları | Sudak ve benzerleri; akşam ve gece | 45 | 20 | 20 | 10 | 5 | Sudak, Tatlı su gelinciği |
| 14 | Dipten beslenen sazangiller | Ilık, durgun ya da yavaş su dibi | 35 | 25 | 25 | 10 | 5 | Çin sazanı, Kadife, Karabalık, Pullu sazan, Aynalı sazan, Şabut, Maya, Siraz, Çapak, Bıyıklı balık, Karaburun |
| 15 | Yüzeye yakın sazangiller ve otçullar | Sığ, bitkili su | 35 | 25 | 25 | 10 | 5 | İnci kefali, Kasna, Kızılkanat, Kızılgöz, Tilapya, Ot sazanı, Orfe |
| 16 | Yayın grubu | Gece, koku ile; su yükselince | 40 | 15 | 30 | 10 | 5 | Yayın |

Eksik balık listesindeki adaylar da gruplandı (`turler.json`, `aday`): kart yapılınca hazır.

## Puan verilmeyenler
- **Avı yasak ya da yenmez:** Orfoz, Karadeniz alabalığı, Kemane - Sapan, Köpekbalığı - Camgöz, Köpekbalığı - Camgöz (mahmuzlu), Balon balığı - Benekli, Balon balığı - Süveyş, Balon balığı - Cüce, Balon balığı - Kaplan, Yılan balığı, Köpekbalığı - Mavi, Köpekbalığı - Mako (Sivriburun), Köpekbalığı - Büyük beyaz, Köpekbalığı - Bozcamgöz, Köpekbalığı - Keler, Köpekbalığı - Sapan, Köpekbalığı - Dikburun, Köpekbalığı - Çekiç, Köpekbalığı - Kum, Köpekbalığı - İpeksi.
- **Derin su:** Bakalyaro, Mandagöz mercan, Fener balığı.
- Kullanıcının bulunduğu ülkede avı yasak olan tür seçilemez (ülke kuralı verisiyle).

## Kartların değerleri
°C: beslenme neredeyse biter – tam başlar – tam biter – neredeyse biter. Dayanak: A = beslenme ya da av çalışması, B = dünya dağılımından hesap (AquaMaps), C = tahmin.

| Kart | Grup | Su sıcaklığı (°C) | En iyi saat | Sıcaklık kaynağı | Dayanak |
|---|---|---|---|---|---|
| Kefal | 3 | 5.8 – 12.8 – 29.8 – 33.8 | gündüz | AquaMaps (1196 hücre) | B |
| Akya | 6 | 8.9 – 14.7 – 29.6 – 33.6 | gün doğumu/batımı (kart/avcı bilgisi) | AquaMaps (110 hücre) | B |
| Kuzu balığı | 6 | 9.1 – 16.1 – 30.2 – 34.2 | gün doğumu/batımı (kart/avcı bilgisi) | AquaMaps (699 hücre) | B |
| Lipsöz | 5 | 9.8 – 14.1 – 29.3 – 33.3 | gece (kart/avcı bilgisi) | AquaMaps (343 hücre) | B |
| Barakuda | 6 | 12.1 – 15.1 – 28.5 – 33 | gün doğumu/batımı ve gece (kart/avcı bilgisi) | AquaMaps (54 hücre); üst sınır elle (sıcak deniz) | B |
| Barbun | 9 | 3.4 – 7.2 – 26.5 – 32 | gündüz (kart/avcı bilgisi) | grup ortalaması; üst sınır elle (sıcak deniz) | C |
| Çinekop | 1 | 4 – 11 – 29.4 – 33.4 | gün doğumu/batımı ve gece (avcı bilgisi, 1 Oca) | AquaMaps (850 hücre) | B |
| Çipura | 3 | 13 – 17 – 29 – 34 | gün doğumu/batımı (kart/avcı bilgisi) | beslenme çalışmaları (13 °C altında keser) | A |
| Çizgili lahoz - Plaka gridası | 5 | 9 – 15.5 – 29.8 – 33.8 | gün doğumu/batımı (kart/avcı bilgisi) | AquaMaps (105 hücre) | B |
| Dil balığı | 9 | 4.3 – 7.3 – 26.5 – 32 | gece | AquaMaps (692 hücre); üst sınır elle (sıcak deniz) | B |
| Eşkina | 5 | 10.2 – 13.2 – 28 – 33 | gece | AquaMaps (135 hücre); üst sınır elle (sıcak deniz) | B |
| Fangri | 4 | 8.9 – 14 – 29.6 – 33.6 | gün doğumu/batımı (kart/avcı bilgisi) | AquaMaps (561 hücre) | B |
| Granyöz | 2 | 5.7 – 9.7 – 29.6 – 33.6 | gün doğumu/batımı ve gece (kart/avcı bilgisi) | AquaMaps (147 hücre) | B |
| Iskarmoz | 6 | 11.7 – 15.3 – 30.5 – 34.5 | gün doğumu/batımı ve gece (kart/avcı bilgisi) | AquaMaps (158 hücre) | B |
| İskatarya | 4 | 1.8 – 8.8 – 29.9 – 33.9 | gündüz (kart/avcı bilgisi) | AquaMaps (378 hücre) | B |
| İskorpit | 5 | 9.7 – 12.7 – 28 – 33 | gece (kart/avcı bilgisi) | AquaMaps (248 hücre); üst sınır elle (sıcak deniz) | B |
| İsparoz | 3 | 11.7 – 14.7 – 28.5 – 33.5 | gündüz (kart/avcı bilgisi) | AquaMaps (219 hücre); üst sınır elle (sıcak deniz) | B |
| İstavrit | 8 | 1.9 – 7.2 – 26 – 31.5 | gün doğumu/batımı ve gece (kart/avcı bilgisi) | AquaMaps (1475 hücre); üst sınır elle (sıcak deniz) | B |
| İzmarit | 8 | 11.7 – 14.7 – 27 – 32.5 | gündüz (kart/avcı bilgisi) | AquaMaps (162 hücre); üst sınır elle (sıcak deniz) | B |
| Kalkan balığı | 9 | 3.6 – 6.6 – 16.8 – 20.8 | her saat (kart/avcı bilgisi) | AquaMaps (644 hücre) | B |
| Karagöz | 2 | 11.4 – 14.4 – 27.5 – 32.5 | gün doğumu/batımı ve gece (avcı bilgisi, 1 Oca) | AquaMaps (243 hücre); üst sınır elle (sıcak deniz) | B |
| Kırlangıç | 9 | 2.5 – 7.2 – 25.5 – 30.5 | her saat (kart/avcı bilgisi) | AquaMaps (645 hücre); üst sınır elle (sıcak deniz) | B |
| Kolyoz | 8 | 8.4 – 12.8 – 28.5 – 33 | gün doğumu/batımı ve gece (kart/avcı bilgisi) | AquaMaps (166 hücre); üst sınır elle (sıcak deniz) | B |
| Kum gridası | 5 | 14 – 17 – 29.9 – 33.9 | gün doğumu/batımı (kart/avcı bilgisi) | AquaMaps (210 hücre) | B |
| Kupez | 8 | 7 – 12.8 – 29.6 – 33.6 | her saat | AquaMaps (488 hücre) | B |
| Lambuka | 7 | 19 – 24 – 30 – 33 | gündüz | uydu etiketi (25–29 °C) | A |
| Levrek | 1 | 7 – 13 – 28 – 33 | gün doğumu/batımı ve gece | beslenme çalışmaları; AquaMaps; üst sınır elle (sıcak deniz) | A |
| Lokum - Gümüş | 3 | 13 – 17 – 30 – 34 | gündüz (kart/avcı bilgisi) | grup ortalaması | C |
| Lüfer | 1 | 4 – 11 – 29.4 – 33.4 | gün doğumu/batımı ve gece (avcı bilgisi, 1 Oca) | AquaMaps (850 hücre) | B |
| Melanurya | 2 | 10.3 – 13.8 – 29.6 – 33.6 | gün doğumu/batımı (kart/avcı bilgisi) | grup ortalaması | C |
| Mercan | 4 | 9.8 – 12.8 – 28 – 33 | her saat (kart/avcı bilgisi) | AquaMaps (253 hücre); üst sınır elle (sıcak deniz) | B |
| Mezgit | 9 | 3.6 – 6.6 – 17.1 – 21.1 | her saat (kart/avcı bilgisi) | AquaMaps (938 hücre) | B |
| Mırmır | 2 | 11.8 – 14.8 – 30.2 – 34.2 | gece (avcı bilgisi, 1 Oca) | AquaMaps (252 hücre) | B |
| Minekop | 2 | 9.7 – 12.7 – 28.5 – 33 | gün doğumu/batımı ve gece (kart/avcı bilgisi) | AquaMaps (72 hücre); üst sınır elle (sıcak deniz) | B |
| Mavi yüzgeçli orkinos | 7 | 2.7 – 8.6 – 29.4 – 33.4 | gün doğumu/batımı (kart/avcı bilgisi) | AquaMaps (1516 hücre) | B |
| Albakor | 7 | 6.7 – 13.7 – 29.9 – 33.9 | gün doğumu/batımı (kart/avcı bilgisi) | AquaMaps (8356 hücre) | B |
| Yazılı orkinos | 6 | 9.3 – 16.3 – 29.9 – 34 | gün doğumu/batımı (kart/avcı bilgisi) | AquaMaps (394 hücre) | B |
| Uskumru | 8 | -0.4 – 5.7 – 20.1 – 24.1 | gündüz | AquaMaps (2047 hücre) | B |
| Kılıç balığı | 7 | 7.4 – 14.4 – 30 – 34 | gece | AquaMaps (10684 hücre) | B |
| Pisi | 9 | 3 – 6 – 19.6 – 23.6 | gece | AquaMaps (733 hücre) | B |
| Palamut | 6 | 3.4 – 10.4 – 29.8 – 33.8 | gün doğumu/batımı (kart/avcı bilgisi) | AquaMaps (726 hücre) | B |
| Sargoz | 2 | 10.8 – 13.8 – 28.5 – 33.5 | gün doğumu/batımı ve gece (avcı bilgisi, 1 Oca) | AquaMaps (253 hücre); üst sınır elle (sıcak deniz) | B |
| Sarpa | 3 | 11.5 – 14.5 – 28.5 – 33.5 | gündüz (kart/avcı bilgisi) | AquaMaps (253 hücre); üst sınır elle (sıcak deniz) | B |
| Sinarit | 4 | 10 – 13 – 28 – 33 | gündüz | AquaMaps (163 hücre); üst sınır elle (sıcak deniz) | B |
| Tekir | 9 | 0.2 – 7.2 – 27 – 32.5 | gündüz (kart/avcı bilgisi) | AquaMaps (756 hücre); üst sınır elle (sıcak deniz) | B |
| Trança | 4 | 11.9 – 16.5 – 29.9 – 33.9 | gündüz (kart/avcı bilgisi) | AquaMaps (219 hücre) | B |
| Zargana | 8 | -0.7 – 6.3 – 28 – 33 | gündüz (kart/avcı bilgisi) | AquaMaps (376 hücre); üst sınır elle (sıcak deniz) | B |
| Züber - Şeytan | 5 | 11.2 – 15.6 – 29.7 – 33.7 | gün doğumu/batımı (kart/avcı bilgisi) | AquaMaps (130 hücre) | B |
| Alabalık (doğal) | 11 | 3 – 9 – 17 – 22 | gün doğumu/batımı (kart/avcı bilgisi) | Elliott 1981; LfU Bayern | A |
| Gökkuşağı alabalığı | 11 | 3 – 10 – 18 – 24 | gün doğumu/batımı (kart/avcı bilgisi) | Coutant 1977 | A |
| Çin sazanı | 14 | 6 – 15 – 27 – 33 | her saat (kart/avcı bilgisi) | Coutant 1977 (cins) | A |
| Kadife | 14 | 8 – 17 – 26 – 32 | gün doğumu/batımı ve gece (kart/avcı bilgisi) | LfU Bayern | A |
| Karabalık | 14 | 7 – 14 – 26 – 31 | her saat (kart/avcı bilgisi) | tahmin | C |
| Pullu sazan | 14 | 8 – 18 – 28 – 33 | gün doğumu/batımı ve gece | FAO; LfU Bayern | A |
| Aynalı sazan | 14 | 8 – 18 – 28 – 33 | gün doğumu/batımı ve gece | FAO; LfU Bayern | A |
| Fırat turnası | 12 | 7 – 14 – 27 – 32 | gün doğumu/batımı (kart/avcı bilgisi) | tahmin | C |
| Şabut | 14 | 8 – 15 – 28 – 33 | her saat (kart/avcı bilgisi) | tahmin | C |
| Maya | 14 | 8 – 15 – 28 – 33 | her saat (kart/avcı bilgisi) | tahmin | C |
| İnci kefali | 15 | 2 – 7 – 20 – 26 | gündüz (kart/avcı bilgisi) | tahmin | C |
| Siraz | 14 | 6 – 13 – 25 – 30 | her saat (kart/avcı bilgisi) | tahmin | C |
| Sudak | 13 | 4 – 12 – 26 – 32 | gün doğumu/batımı ve gece | LfU Bayern | A |
| Kasna | 15 | 3 – 9 – 25 – 31 | gündüz (kart/avcı bilgisi) | LfU Bayern | A |
| Perch | 12 | 3 – 11 – 25 – 30 | gündüz | LfU Bayern | A |
| Tatlı su turnası | 12 | 2 – 8 – 22 – 28 | gündüz | Elliott; LfU Bayern; Kuparinen 2010 | A |
| Yayın | 16 | 8 – 16 – 27 – 32 | gece | tahmin | C |
| Trakonya | 9 | 0.3 – 7.3 – 26.5 – 32 | gece | AquaMaps (380 hücre); üst sınır elle (sıcak deniz) | B |
| Sokar | 3 | 19.7 – 22.7 – 31.8 – 35.8 | gündüz (kart/avcı bilgisi) | AquaMaps (37 hücre) | C |
| Vatoz | 9 | 1.2 – 7.2 – 25.5 – 31 | gece | AquaMaps (842 hücre); üst sınır elle (sıcak deniz) | B |
| Aslan balığı | 5 | 17.9 – 21.9 – 31 – 35 | gün doğumu/batımı ve gece (kart/avcı bilgisi) | AquaMaps (156 hücre) | B |
| Barbun - Paşa (sarı çizgili) | 9 | 20.5 – 23.5 – 30.8 – 34.8 | her saat (kart/avcı bilgisi) | AquaMaps (306 hücre) | B |
| Kedi balığı | 9 | 0.2 – 7.2 – 25 – 30 | gece | AquaMaps (933 hücre); üst sınır elle (sıcak deniz) | B |
| Köpekbalığı - Adi | 9 | 5 – 8 – 29.2 – 33.2 | gece (kart/avcı bilgisi) | AquaMaps (474 hücre) | B |
| Mercan - Kılkuyruk | 9 | 19.9 – 22.9 – 31 – 35 | gündüz (kart/avcı bilgisi) | AquaMaps (64 hücre) | B |
| Ceylan balığı | 6 | 15.7 – 20.6 – 30.9 – 34.9 | gün doğumu/batımı (kart/avcı bilgisi) | AquaMaps (573 hücre) | B |
| Lokum - Zurna | 9 | 18.4 – 21.4 – 29.9 – 33.9 | her saat (kart/avcı bilgisi) | AquaMaps (7 hücre) | C |
| İbikli | 8 | 16.9 – 22.9 – 31.2 – 35.2 | her saat (kart/avcı bilgisi) | AquaMaps (210 hücre) | B |
| Tral | 6 | 10.7 – 17.7 – 30 – 34 | gün doğumu/batımı (kart/avcı bilgisi) | AquaMaps (913 hücre) | B |
| Çatal balığı | 6 | 17.9 – 23.2 – 31.1 – 35.1 | gün doğumu/batımı (kart/avcı bilgisi) | AquaMaps (243 hücre) | B |
| Ateş balığı | 5 | 20.4 – 23.4 – 31.1 – 35.1 | gece | AquaMaps (597 hücre) | B |
| Domuz balığı | 4 | 2.8 – 9.8 – 29.9 – 33.9 | gündüz (kart/avcı bilgisi) | AquaMaps (921 hücre) | B |
| Dülger | 4 | 0.6 – 7.6 – 30.5 – 34.5 | gündüz (kart/avcı bilgisi) | AquaMaps (1485 hücre) | B |
| Papağan balığı | 4 | 19.4 – 22.4 – 31.1 – 35.1 | gündüz (kart/avcı bilgisi) | AquaMaps (649 hücre) | B |
| Lagos - Portakal benekli | 5 | 18.4 – 22.7 – 31.1 – 35.1 | gün doğumu/batımı (kart/avcı bilgisi) | AquaMaps (339 hücre) | B |
| Iskaroz | 4 | 12.8 – 15.8 – 29 – 34 | gündüz (kart/avcı bilgisi) | AquaMaps (99 hücre); üst sınır elle (sıcak deniz) | B |
| İskender balığı | 6 | 12.1 – 17.8 – 30.2 – 34.2 | gün doğumu/batımı (kart/avcı bilgisi) | grup ortalaması | C |
| Hani | 4 | 10.4 – 14.8 – 29.6 – 33.6 | gündüz (kart/avcı bilgisi) | AquaMaps (420 hücre) | B |
| Yazılı hani | 4 | 11.5 – 14.5 – 28 – 33 | gündüz (kart/avcı bilgisi) | AquaMaps (219 hücre); üst sınır elle (sıcak deniz) | B |
| Kaya balığı | 4 | 3.4 – 6.4 – 28 – 33 | her saat (kart/avcı bilgisi) | AquaMaps (422 hücre); üst sınır elle (sıcak deniz) | B |
| Lapin | 4 | 11.5 – 14.5 – 28 – 33 | gündüz (kart/avcı bilgisi) | AquaMaps (100 hücre); üst sınır elle (sıcak deniz) | B |
| Gün balığı | 4 | 10.3 – 14.5 – 29.6 – 33.6 | gündüz | AquaMaps (296 hücre) | B |
| Yaladerma | 2 | 7.3 – 14.3 – 29.8 – 33.8 | gündüz (kart/avcı bilgisi) | AquaMaps (249 hücre) | B |
| Mığrı | 5 | 1 – 7.4 – 26 – 31.5 | gece | AquaMaps (719 hücre); üst sınır elle (sıcak deniz) | B |
| Müren | 5 | 11.5 – 14.5 – 28 – 33 | gece | AquaMaps (208 hücre); üst sınır elle (sıcak deniz) | B |
| Gırtgırt | 3 | 13 – 17 – 30 – 34 | her saat (kart/avcı bilgisi) | grup ortalaması | C |
| Gelincik | 5 | 3.3 – 7.8 – 24.9 – 28.9 | gece (kart/avcı bilgisi) | AquaMaps (154 hücre) | B |
| Sardalya | 8 | 0.3 – 7.3 – 27 – 32 | gün doğumu/batımı ve gece | AquaMaps (714 hücre); üst sınır elle (sıcak deniz) | B |
| Tirsi | 8 | 3.2 – 7 – 24.2 – 28.2 | gün doğumu/batımı (kart/avcı bilgisi) | AquaMaps (466 hücre) | B |
| Gümüş balığı | 8 | 8.2 – 11.2 – 28 – 33 | her saat (kart/avcı bilgisi) | AquaMaps (162 hücre); üst sınır elle (sıcak deniz) | B |
| Elektrik balığı | 9 | 7.3 – 10.3 – 29.7 – 33.7 | gece | AquaMaps (342 hücre) | B |
| Çapak | 14 | 5 – 13 – 26 – 31 | gün doğumu/batımı ve gece (kart/avcı bilgisi) | LfU Bayern | A |
| Kızılkanat | 15 | 6 – 14 – 28 – 33 | gündüz (kart/avcı bilgisi) | LfU Bayern | A |
| Kızılgöz | 15 | 3 – 10 – 25 – 30 | her saat (kart/avcı bilgisi) | LfU Bayern | A |
| Tilapya | 15 | 14 – 22 – 32 – 37 | gündüz | FishBase | A |
| Güneş levreği | 12 | 7 – 17 – 28 – 34 | gündüz (kart/avcı bilgisi) | Coutant 1977 | A |
| Bıyıklı balık | 14 | 7 – 13 – 24 – 29 | gün doğumu/batımı ve gece | FishBase; LfU Bayern | A |
| Ot sazanı | 15 | 10 – 18 – 30 – 36 | gündüz (kart/avcı bilgisi) | FishBase | A |
| Tetik balığı - Kraliçe | 4 | 15.1 – 22.1 – 30.2 – 34.2 | gündüz (kart/avcı bilgisi) | AquaMaps (385 hücre) | B |
| Tetik balığı - Titan | 4 | 21.3 – 24.3 – 31.2 – 35.2 | gündüz (kart/avcı bilgisi) | AquaMaps (368 hücre) | B |
| Tetik balığı - Okyanus | 4 | 14.1 – 21.1 – 30.1 – 34.1 | gündüz (kart/avcı bilgisi) | AquaMaps (176 hücre) | B |
| Köpekbalığı - Boğa | 6 | 13.9 – 20.9 – 30.2 – 34.2 | gün doğumu/batımı ve gece (kart/avcı bilgisi) | AquaMaps (477 hücre) | B |
| Köpekbalığı - Kaplan | 6 | 11.5 – 17.8 – 30.3 – 34.3 | gece | AquaMaps (1430 hücre) | B |
| Köpekbalığı - Karayüzgeç | 6 | 13.9 – 20.9 – 30.9 – 34.9 | gün doğumu/batımı (kart/avcı bilgisi) | AquaMaps (994 hücre) | B |
| Köpekbalığı - Limon | 6 | 14.6 – 21.6 – 30.1 – 34.1 | gün doğumu/batımı ve gece (kart/avcı bilgisi) | AquaMaps (179 hücre) | B |
| Köpekbalığı - Hemşire | 5 | 15.9 – 22.9 – 30.2 – 34.2 | gece | AquaMaps (329 hücre) | B |
| Köpekbalığı - Atlantik sivriburun | 6 | 13.4 – 18.3 – 29.5 – 33.5 | her saat (kart/avcı bilgisi) | AquaMaps (209 hücre) | B |
| Sarı tral | 6 | 7.2 – 12.2 – 30 – 34 | gün doğumu/batımı (kart/avcı bilgisi) | AquaMaps (546 hücre) | B |
| Sivriburun karagöz | 2 | 12.8 – 15.8 – 28.5 – 33.5 | her saat (kart/avcı bilgisi) | AquaMaps (109 hücre); üst sınır elle (sıcak deniz) | B |
| Hamsi | 8 | 4.2 – 7.2 – 31.3 – 35.3 | gün doğumu/batımı ve gece (kart/avcı bilgisi) | AquaMaps (863 hücre) | B |
| Köpekbalığı - Küçük çekiç | 10 | 13.9 – 20.9 – 30.2 – 34.2 | gün doğumu/batımı ve gece | AquaMaps (243 hücre) | B |
| Gölge balığı | 11 | 1 – 7 – 17 – 23 | gündüz (kart/avcı bilgisi) | LfU Bayern | A |
| Kocaağız | 12 | 4 – 10 – 22 – 28 | gün doğumu/batımı (kart/avcı bilgisi) | FishBase | A |
| Tatlı su gelinciği | 13 | -1 – 3 – 13 – 19 | gece | FishBase; LfU Bayern | A |
| Alp alabalığı | 11 | 1 – 5 – 14 – 19 | gün doğumu/batımı (kart/avcı bilgisi) | FishBase (cins) | A |
| Kaynak alabalığı | 11 | 2 – 8 – 16 – 22 | gün doğumu/batımı (kart/avcı bilgisi) | Coutant 1977 | A |
| Göl alabalığı | 11 | 3 – 9 – 17 – 22 | gün doğumu/batımı (kart/avcı bilgisi) | Elliott 1981; LfU Bayern | A |
| Deniz alabalığı | 1 | 2 – 6 – 16 – 21 | gün doğumu/batımı (kart/avcı bilgisi) | AquaMaps (659 hücre); Elliott 1981 | B |
| Koregon | 11 | 1 – 5 – 15 – 20 | gündüz (kart/avcı bilgisi) | FishBase | A |
| Karaburun | 14 | 4 – 10 – 20 – 27 | gündüz (kart/avcı bilgisi) | LfU Bayern | A |
| Orfe | 15 | 3 – 9 – 21 – 28 | gün doğumu/batımı (kart/avcı bilgisi) | FishBase | A |
| Tuna alabalığı | 11 | 1 – 5 – 15 – 20 | gün doğumu/batımı (kart/avcı bilgisi) | LfU Bayern; FishBase | A |
| Somon | 11 | 4 – 9 – 16 – 21 | gün doğumu/batımı (kart/avcı bilgisi) | L'Abée-Lund 1999 | A |
| Tarpon | 10 | 13.5 – 20.5 – 30.1 – 34.1 | gün doğumu/batımı ve gece (kart/avcı bilgisi) | AquaMaps (269 hücre) | B |
| Orfoz - Dev (Goliath) | 5 | 19.9 – 22.9 – 30.1 – 34.1 | gün doğumu/batımı (kart/avcı bilgisi) | AquaMaps (254 hücre) | B |

## Deneme (1 Oca)
- Open-Meteo'nun Aralık 2025–Kasım 2026 saatlik deniz verisiyle 18 kıyı ve 33 tür-yer eşi denendi (İstanbul, Antalya, İzmir, Trabzon, Brest, Norveç, Kuzey Denizi, Cape Cod, Florida Keys, Teksas, San Diego, Durban, Cape Town, Sydney, Darwin, Tokyo, Mumbai, Dakar). Ortalama: saatlerin %9,7'si Majör, %18,9'u Minör, ortalama puan 44.
- Kartlardaki av dönemiyle karşılaştırma: tarih aralığı yazan 53 deniz kartının 50'sinde bütün dönem ayları uygun su sıcaklığına denk geliyor. Uymayan üçü sınırda: Kalkan (ekim), Lambuka (aralık), Sokar (mayıs).
- Beklenen mevsimler kendiliğinden çıktı: Cape Cod'da çizgili levrek nisan–kasım, Antalya'da sokar haziran–kasım, İstanbul'da kalkan kasım–mayıs.

## Bilinen eksikler (dürüstçe)
- **Gerçek avla sınanmadı.** Yalnız biyoloji ve hava verisiyle kuruldu; av kayıtları arttıkça ayarlanacak.
- Ağırlıklar ve dalga aralıkları grup için uzman tahminidir; doğrudan ölçen çalışma az.
- AquaMaps sıcaklığı yıllık ortalamadır; anlık sıcaklığa geçmek için mevsim payı eklendi (2–5 °C). Bu pay varsayımdır.
- Göç hesaba girmiyor: İstanbul'da lüfer ve palamutun sonbahar akını puanda görünmüyor. Çözüm adayı: karttaki dönemden ülkeye göre "mevsim" kalemi.
- Tatlı su grupları (11–16) gerçek veriyle denenmedi. Fırat–Dicle ve Anadolu türlerinin sıcaklığı tahmin.
- Dipteki ve derindeki balık için yüzey sıcaklığı kullanılıyor; yazın yanıltabilir (kalkan, mezgit, morina).

## Av kayıtlarıyla ayarlama (İSTEK, 1 Oca, Özcan; formülde yeri ayrıldı)
- Kaydedilen avlar arttıkça önce grubun, sonra türün değerleri gerçek avla düzeltilir. Başlangıç değeri bu dosyadaki kaynaklı değerdir; kayıt azken ona yakın kalınır, arttıkça ava kayar.
- Yalnız av değil, o şartta balığa çıkılan süre de gerekir; yoksa "çok çıkılan saat" iyi saat sanılır.
- Yeni kart gelince formül değişmez: türün grubu, ışık düzeni ve sıcaklık aralığı `turler.json`'a yazılır.
- Özcan: "Gerçek, doğru, güvenilir veriler vermeliyiz Pro kullanıcısına." Dayanağı C (tahmin) olan türlerde kaynak bulunmadan puan açılmaz; yayından önce bu türler listelenir.

## Güvenilirlik şartı (Özcan, 1 Oca: "Kritik bir sıkıntı olmamalı")
- Yayından önce: (1) `node dene.js` ve yeni uygulama testleri geçer; (2) 14 tahminli tür kaynak bulunana kadar kapalı; (3) tatlı su grupları gerçek veriyle denenir; (4) formül birkaç hafta arkada çalışır, kaydedilen avlarla karşılaştırılır, sonuç Özcan'a gösterilir, sonra açılır.
- Hata çıkarsa puan sunucudaki bir ayardan (`cfg`) uygulama güncellemesi beklemeden kapatılabilmeli; genel puan bundan hiç etkilenmez.
- Avlardan öğrenmek için kullanıcı izni gerekir (magaza-oncesi.md, gizlilik).

## Kaynaklar
- AquaMaps (tür başına çevre aralığı) ve FishBase (beslenme saati, sıcaklık, beslenme düzeyi): 222 tür.
- Sıcaklık: Coutant 1977; Elliott 1981; Bayerisches LfU literatür çalışması; FAO (sazan: 18–20 °C üstünde etkin, 8 °C altında keser); çipura 13 °C altında yemez (hrcak 468148); levrek en iyi 22–24 °C (Claridge ve Potter, aktaran ULPGC); çizgili levrek < 22 °C (USGS 2005); lambuka 25–29 °C (NC Sea Grant).
- Av ve sıcaklık: somon en çok 13–16 °C'de (L'Abée-Lund 1999).
- Saat: sazan avı en çok gece (yarışma verisi, 2021); dil ve limanda gece (ICES 1968); sinarit gece daha az hareketli ve ılık üst suyu seçiyor (Aspillaga 2017); Amerikan sudağı az ışıkta (Escanaba Gölü, 2021).
- Dalga: sargoz fırtınada korunaklı yere çekiliyor (PMC4954665); dalgaya açık kıyıda balık sayısı artıyor (Clark 1997, Cape Town).
- Ay: solunar tablo alabalık avını öngörmedi (Quigley 2023); turnada dolunay ve yeni ay etkili (Kuparinen 2010). Basınç: etkisi gösterilemedi.

## Mevsim ve göç kalemi (KARAR, 1 Oca, Özcan)
- Mevsim kalemi EKLENECEK. Av ayı dışında puan sıfırlanmaz, belirgin düşer (göç erken ya da geç gelebilir).
- Göç de hesaba katılır ve DENİZE GÖRE tutulur: aynı balık bir denizden geçerken o denizde mevsimi açık, gittiği denizde kapalıdır (ör. lüfer ve palamut Karadeniz, Boğaz, Marmara, Ege'de ayrı aylarda).
- Her göçmen kart için deniz ve ay tablosu: geçiş · var · az · yok. Geçiş ayı tam değer alır. Kaynağı bulunmayan deniz için tablo uydurulmaz: kartın genel ayları kullanılır, o da yoksa kalem hesaptan çıkar.
- Güney yarımkürede aylar ters döner; göçmen olmayan türde yalnız av ayları kullanılır.
- Durum (1 Oca): ilk tablo ve kod HAZIR: `goc.js`, deneme `node dene_goc.js`. Çarpan: geçiş ayı 1 · var 0,9 · az 0,65 · yok 0,35; av ayı dışı 0,7. Değer ayın ortasında geçerlidir, günler arasında yumuşak geçer (bir günde en çok 1,8 puan).
- Kaynaklı tablosu olanlar: Lüfer ve Çinekop (Karadeniz, Boğaz, Marmara, Ege, ABD kuzeydoğu, Florida), Palamut (Karadeniz, Boğaz, Marmara, Ege), Çipura (Ege, Akdeniz), Hamsi (Karadeniz), Lambuka (Akdeniz, Ege), Levrek (Atlantik). Kolyoz (Marmara, Ege: yazı Marmara'da, kışı Ege'de geçirir; zenodo 4558259), Mavi yüzgeçli orkinos (Doğu Akdeniz Mayıs–Temmuz, Ege ilkbahar ve sonbahar; Karakulak 2009, zenodo 4558246). Öteki göçmenler (uskumru, istavrit, yazılı orkinos, akya, kuzu balığı, kefal, albakor, somon, deniz alabalığı, tirsi, tarpon ve yeni türler) için kaynak aranacak; o zamana kadar karttaki av ayları, yalnız o kartın yazıldığı denizlerde.
- Ay ay değerlerin DERECELERİ (geçiş/var/az) kaynaktaki göç aylarından Claude'un yorumudur; kaynak ay verir, derece vermez. Av kayıtları biriktikçe düzeltilir.
- Deneme aylık ortalama su sıcaklığıyla, hep aynı iyi havada yapıldı; 18 kıyının gerçek saatlik verisiyle yeniden denenmedi (yapılacak).
- Kaynaklar: lüfer: Alpbaz ve Kınacıgil 1988 (Ceyhan 2005 içinde; Eylül'den sonra Karadeniz'den Marmara ve Ege'ye, baharda geri), arkhelaisfishing.com göç takvimi; ters yön yazan tek kaynak (balikhaber.com) çoğunlukla çeliştiği için alınmadı. Palamut: NOAA Circular 432 (Nisan sonu–Haziran Karadeniz'e, Eylül–Kasım geri), TÜDAV 2025. Çipura (1 Oca, Özcan hatırlattı: "göç çipurası / geçit"): yılda iki geçit; kısa olanı Mayıs, büyüğü Ekim sonu–Kasım (Ege; Hürriyet 2016, yelkenciningazetesi.com), Akdeniz'de Ekim–Aralık; yazın lagün ve koylarda beslenir, Ekim–Aralık denizde ürer, kışın derine çekilir (telemetri, 222 balık: Ifremer 2026, PMC12927243). Marmara için tek kaynak var, tablo yazılmadı, kartın ayları geçerli. Hamsi: researchgate 312595380 (Türkiye Karadeniz avı Eylül–Ocak). Lambuka: Massutí ve Morales-Nin 1995 (Mayıs–Aralık, av en çok Eylül–Ekim). Levrek: Sci Rep 2024 s41598-024-63347-7 (kıyıda Mart/Haziran–Eylül/Kasım). ABD lüferi: NOAA 4039, NatureServe.

## Avlardan öğrenme: süre sorulmaz (KARAR, 1 Oca, Özcan)
- "Kaç saat avlandın?" Av ekle'ye KONMAZ; giriş ve çıkış saati de sorulmaz. O merada o balık çıktıysa av, kaç saatte tutulduğuna bakılmadan formüle işler.
- Yukarıda ya da başka notta av süresi isteyen cümle varsa bu karar geçerlidir.
- Kalabalık saatlerin yanıltmaması için kullanıcıya sorulmadan, arka planda: bir türün avları aynı bölge ve aydaki bütün avlarla karşılaştırılır (o saatte herkes çok av giriyorsa fark sayılmaz). Aynı kişinin aynı gün aynı meradaki birden çok avı tek av günü sayılır.
- KARAR (1 Oca, Özcan: "bunu unutma formülde"): karşılaştırma yalnız bölge ve ayla değil, avın BÜTÜN verileriyle yapılır: su sıcaklığı, rüzgâr (hız, yön), basınç ve eğilimi, dalga, akıntı, bulut, hava sıcaklığı, gün ışığı/saat, ayın durumu, nehirde debi. Her verinin o balığa etkisi ötekiler aynı tutularak ayrı ölçülür (ör. rüzgâr etkisi, su sıcaklığı benzer avlar arasında bakılır).
- EKSİK (1 Oca, Claude koddan baktı): av kaydındaki şartlarda (`cx`) basınç, eğilim, rüzgâr, dalga, su ve hava sıcaklığı, ay ve saat VAR; akıntı (hız, yön ve meranın 14 günlük normaline oranı), bulut, dalga yönü ve nehir debisi YOK. Erken eklenmeli: eklenmeden önceki avlarda bu veriler eksik kalır. Kullanıcıya görünmez, gönderiye yazılmaz (kendi kaydında durur).

## Sonradan girilen av (1 Oca, Özcan sordu: "dün akşam tuttuğu avı ertesi sabah paylaşırsa?")
- Koddan bakıldı: şartlar avın SEÇİLEN tarih, saat ve yerine göre geçmiş hava verisinden alınır (paylaşıldığı ana göre değil). Kullanıcı tarih, saat ve yeri doğru seçerse sorun yok.
- RİSK: Av ekle o anki saat ve o anki yerle açılır; kullanıcı değiştirmeyi unutursa av yanlış hava ve yanlış yerle kaydedilir, formüle de yanlış işler.
- ÖNERİ (onay bekliyor): galeriden seçilen fotoğrafın çekim tarihi ve saati okunur, form ona göre kendiliğinden dolar, kullanıcı değiştirebilir. Fotoğraf bugünden eskiyse yer o anki konumdan alınmaz, kullanıcıya seçtirilir. Çekim tarihi olmayan fotoğrafta (WhatsApp'tan gelen gibi) bugünkü gibi kalır. Kayıtta saatin nereden geldiği (fotoğraf, elle, hazır değer) tutulur; şüpheli av öğrenmeye girmez.
- KARAR (1 Oca, Özcan: "bu kural düzgün çalışsın"): av sudan uzakta kaydedilirken uyarı çıkar. Taslak `notlar/yakinda-su-yok-taslak.png` (görünüm ONAYLANDI, 1 Oca, Özcan). Kaydet'e basınca, onay penceresinden ÖNCE: "Avın yerini kontrol et · Bulunduğun yerin yakınında deniz, göl ya da nehir görünmüyor. Balığı başka yerde tuttuysan haritadan seç." Düğmeler: "Yer doğru" ve "Haritadan seç" (form silinmez).
  - Yalnız yer telefonun o anki konumundan geldiyse sorulur; haritadan seçilen, meradan gelen ya da konumsuz avda sorulmaz. Engellemez. "Yer doğru" denen nokta (100 m) bir daha sorulmaz.
  - Ölçü: en yakın suya (deniz kıyısı, göl, nehir, dere, kanal, gölet) uzaklık 200 m'den fazlaysa (KARAR, 1 Oca, Özcan: "300 çok uzak"); konumun hata payı 200 m'den büyükse payın dışındaysa. Şimdiki `coastInfo` yalnız denizi, 600 m–3 km halkalarla ve yükseklikten anlıyor: YETMEZ (kıyıya 400 m'deki evi kaçırır, göl ve nehri bilmez). Harita su verisi (OpenStreetMap) gerekir; kullanım sınırı ve lisansı kodlamadan önce denetlenir, kaynağı yazılır.
  - Su verisi alınamazsa (internetsiz, servis cevap vermiyor) uyarı ÇIKMAZ, "su yok" sanılmaz; av kaydedilir.
  - Kıyıya yakın evlerde (200 m içinde) uyarı çıkmaz; saat için fotoğraf önerisi bunu tamamlar. "Yer doğru" denip sudan uzak kalan avın şartları öğrenmeye girmez.
  - Test: kıyıda, mendirekte, teknede, göl ve dere kenarında uyarı çıkmaz; şehir içinde, köyde, dağda çıkar; internetsiz; haritadan seçilmiş yer.

## Çipura geçidinde fırtına (aday, kaynak aranacak)
- Balıkçı kaynakları geçit çipurasının sert poyraz ya da lodosla kıyıya geldiğini ve fırtınayla gittiğini yazıyor (yelkenciningazetesi.com, memici.com.tr). Formül çipurayı durgun su balığı sayıyor; yalnız geçit aylarında "sert havadan sonraki 1-2 gün" artısı denenebilir. Av kayıtları ya da ikinci bağımsız dayanak olmadan EKLENMEZ. Sert hava kuralı (en fazla 40) her durumda geçerli.

## Antalya'da yaz çipurası (düzeltildi, 1 Oca)
- Özcan (Antalya): temmuz ve ağustosta kıyıdan nadir çıkar, çıkınca daha çok gece. Akdeniz tablosunda Temmuz–Ağustos "az"; su 26 °C ve üstündeyken ışık düzeni gece ve alacakaranlığa döner (`isikDuzeni`).
- Üst sıcaklık 27–31'den 29–34'e çıktı: yem alımı 28 °C'de en yüksek, 32 °C'de belirgin düşük ama sürüyor (researchsquare rs-10498170; gelişme 24–30 °C).

## Sıcak denizde üst sıcaklık sınırı (düzeltildi, 1 Oca; 31 kart)
- Sorun: dayanağı B olan türlerde üst sınır yıllık ortalamadan geliyordu; Antalya'da yazın (yüzey 29–30 °C) orada yaşayan kıyı balıkları neredeyse sıfır alıyordu. Üst sınır yalnız yükseltildi, hiçbiri düşürülmedi.
- Kaynaklı olan: Levrek (28 °C'de iyi durumda, 33 °C yakınında düşüyor: PLoS One 0272510; Doğu Akdeniz soyu 30 °C'de iyi: trjfas 1445). Sargoz, levrekle aynı ısı dayanımında; Karagöz daha düşük (S1095643313001645), o yüzden sınırı da düşük.
- Öteki kartlarda üst sınır Claude'un TAHMİNİDİR (dayanak: türün Levant kıyısında yazın da bulunması, ör. Antalya Körfezi 2009 yaz trolü). Derine çekilen türlere (barbun, tekir, trakonya, dil, mığrı, vatoz, istavrit, kırlangıç) daha düşük sınır verildi. Av kayıtlarıyla doğrulanacak.
- Değişmeyen soğuk su türleri: Kalkan, Mezgit, Uskumru, Pisi, Tirsi, Gelincik, Deniz alabalığı.
- Kalan sınır: elimizde yalnız YÜZEY sıcaklığı var; dip balığında yazın dipteki su daha serin olabilir. Ekranda ayrıca yazılmaz, hesapta bilinir.

## Gece avı (1 Oca, Özcan: "kıyı balıklarında gece avı daha verimli, skorlamada dikkat et; sargoz gibi")
- Formülde ışık kalemi zaten türe göre beş düzenli. Gözden geçirildi, değişenler: Sargoz, Karagöz, Lüfer, Çinekop: gün doğumu/batımından "gün doğumu/batımı ve gece"ye; Mırmır: geceye. Zaten geceye ağırlık verenler: Levrek, Minekop, Granyöz, Barakuda, İskarmoz (gün doğumu/batımı ve gece), Eşkina, İskorpit, Lipsöz, Dil balığı, Mığrı, Müren, Gelincik (gece). Çipura sıcak suda geceye döner.
- Sargoz: bilim ikiye ayrılıyor: doğal kayalıkta gündüz, yapay resifte (mendirek benzeri) gece hareketli (Springer 2022 derlemesi; Giacalone). Türk avcı kaynaklarının çoğu alacakaranlık ve geceyi yazıyor. Bu yüzden yalnız gece değil, ikisi birlikte alındı.
- Mırmır: avcı kaynakları gece; mide çalışması gece yakalanan balıklarda (Gabes); fishipedia gündüzcü yazıyor. Av kayıtlarıyla doğrulanacak. Özcan (1 Oca): mırmır gündüz de av verir, daha az; gece çok verir. Formül bununla uyumlu (aynı iyi havada öğle 54, gece 98); gündüz puanı sıfırlanmaz, kart metninde "yalnız gece" yazılmaz.
- Minekop (Özcan sordu, 1 Oca): kontrol edildi, "gün doğumu/batımı ve gece" düzeninde kalır. Gece ve alacakaranlık: zokala.app, avrehberi.com, peche-assistant.fr; sabah ve akşam: extremeoutdoor, fishing-grid.fr; tersini yazan yuy.com.tr türü yanlış tanıtıyor (Sparidae), alınmadı. Kaynaklar dalgadan sonra bulanık suyu da öne çıkarıyor ("dinen dalga" kalemi için aday).
- Kıyıdan avda geceye ek "kıyıya sokulma" payı EKLENMEDİ: tek tek türlerde kaynak yok, ışık kalemi bunu zaten taşıyor.

## EN SON İŞ: beslenme saatleri için derin araştırma (1 Oca, Özcan istedi)
- [ ] Balığa göre puanla ilgili bütün işler bitince, yayından ÖNCE: her kartın beslenme saati (gece, gündüz, gün doğumu ve batımı; mevsime ve su sıcaklığına göre değişimi) baştan, tür tür kaynakla araştırılır. Yukarıdaki ışık düzenleri o zamana kadar geçicidir. Sonuç Özcan'a özetlenir.
