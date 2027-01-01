# Aktivite puanı: araştırma, kararlar ve açık konular

Aktivite puanı uygulamanın kalbi; tutarlı olmalı ve her kalem sağlam bir veri kaynağına dayanmalı. Formül ve ağırlıklarda son kararı Özcan verir. Çalışma tablosu: Aktivite-puani-genel-model.xlsx (sürüm 3; Özcan'da).

## Verilen kararlar
- Model türden bağımsız ve global (Türkiye ile sınırlı değil; Avrupa da hedef).
- Kalemler: su sıcaklığı, ışık/günün saati, basınç, dalga, rüzgâr, akıntı, ayın durumu. Taslak ağırlıklar (Atlantik): su 26, ışık 21, akıntı 17→20, basınç 15, dalga 13, rüzgâr 8, ay 5. Toplamı 100'e denkleştirme açık (Özcan "sonra yaparız" dedi).
- "Gelgitsiz denizler" sütunu: Akdeniz, Ege, Marmara, Karadeniz, göller.
- Ay kaleminin başlığı "Ayın durumu"; puana küçük payla (5) girer, kullanıcı dökümde ayı kendi içinde 100 üzerinden görür, ağırlık görünmez. Ayın kendi puanının (evre/geçiş) nasıl hesaplanacağı açık.
- Basınç puana girer (15; forum kanılarına göre): yavaş düşüş 1; 1008–1014 sabit 0,8; 1014–1020 sabit 0,7; 1008 altı sabit 0,5; hızlı düşüş 0,5; yükseliş 0,4; 1020 üstü durağan 0,3; hızlı yükseliş 0,2.
- Rüzgâr: rüzgâr adına (lodos, poyraz) göre değil, her meranın kıyı yönüne göre: kıyıya esen iyi, karadan esen ×0,8; bölgede nadir esen rüzgâr ayrıca düşük puan alabilir.
- Dalga: meranın yönüne göre (dalga yönü × kıyı yönü); dinmeye başlayan dalgaya küçük artı.
- Akıntı: kalemin adı "Gelgit" değil "Akıntı". Akıntı yönü puana girmez (mera tipi fikri düştü). Veri: Open-Meteo Marine saatlik akıntı hızı (o.cv, o.cd; gelgit + dalga + genel akıntı toplamı, ~8 km). Tek formül tüm denizlerde: akıntı meranın kendi son 14 gün normaline göre puanlanır (güçlenince artar, çok sertte üst sınır). Ağırlık: Atlantik (gelgitli) en çok 20, bizim sular en çok 10; meradaki akıntı değişkenliğine göre ölçeklenir (Boğaz/Çanakkale tam, Antalya gibi durgun yerlerde azalır, boşalan pay diğer kalemlere). Amaç: durgun merada Majör hiç çıkmaz durumu olmasın (test: durgun %13, akıntılı %17).
- Gelgitli bölgelerde Akıntı kaleminde gelgit ve yüksek/alçak su saatleri gösterilecek (Open-Meteo Marine sea_level_height_msl'den türetilir; "yaklaşık, seyir amaçlı değil" uyarısıyla). Özcan ortalama düzeltmeyi seçti: +37 dk. Test: Manş ve Biskay'da 7 limanda 54 yüksek/alçak su, hepsi ±20 dk içinde (ort. sapma 7 dk). Portekiz, İrlanda, Norveç, Kuzey Denizi test edilmedi. Yayından önce resmi tablolarla (SHOM, UKHO/Admiralty) tekrar test zorunlu.
- Göl ve nehir: deniz suyu yerine otomatik "Su sıcaklığı (tahmini)": hava sıcaklığından gecikmeli model (göl: sığ k=0,1 + mevsimsel ek, derin k=0,07 +2 °C, derin göl 4 °C altına inmez; nehir: S biçimli model, 14 gün hava). Test (Orta Avrupa): göl hatası 1,3–1,8 °C, nehir yılda zayıf (3,3 °C) → güven: göl 0,8, nehir 0,5.
- Gölde dalga, uygulamadaki göl dalgası tahminiyle (rüzgâr × gölün o yöndeki açıklığı) puana girer; göl eşikleri: <0,05 m 0,6 · 0,05–0,15 0,8 · 0,15–0,6 1 · 0,6–1 0,6 · >1 0,2. Göl kış kuralı: su <10 °C'de kıyıya esen rüzgâr ×0,8, karadan cezasız. Nehirde dalga yok.
- Nehirde "Debi" kalemi: hızlı yükseliş 0,2 · hafif yükseliş 0,6 · tepe sonrası düşüş 1 · sabit 0,8 · mevsimine göre çok düşük 0,5. Mevcut uygulama kuralı (hafif yükseliş +5, düşüş −2) değişecek. Debi verisi (GloFAS) için çevredeki 9 hücreden en büyük debili seçilir.
- Sert havada (dalga > 2 m ya da rüzgâr ≥ 30 km/s) puan en fazla 40 (uygulamada var).
- Ani su sıcaklığı değişimi kuralı kaynakla teyit edilmeden eklenmez.

## Araştırma bulguları (özet)
- Güçlü etkenler: su sıcaklığı, ışık/günün saati (alacakaranlık; levrek yem isteğinin %91'i gece). Orta: rüzgâr, dalga, mevsim. Zayıf/yok: basınç (bilimde), ay. Basınç–oksijen etkisi ihmal edilebilir. Türk forumlarında basınç çok konuşuluyor, görüşler çelişkili.
- Ay: solunar için doğrudan testler etki bulmadı; evre etkisi küçük ve türe göre değişken.
- Su sıcaklığı: tür bazlı kaynaklı eşikler araştırılacak ve kartlara yazılacak (çipura 18–26 °C uygun, 13 °C altında beslenmeyi keser; levrek 18 °C'de yüksek, 22–28 °C fark yok). Mevcut tek aralık (14–24 tam, 12–27 nötr) kaynaksız.
- Dalga: bilimde dalga arttıkça kıyı balığı avı düşüyor; forumlarda hafif-orta dalga + köpük en iyi, "dalga dinmeye başlarken" en verimli. Bazı bloglardaki "4-6 m dalga ideal" muhtemelen bofor karışıklığı.
- Akdeniz'de akıntı neredeyse sabit ve zayıf (Antalya medyan 0,3 km/s); 8 km ızgara dar boğazlarda gerçeği düşük gösteriyor.
- Göllerde Open-Meteo deniz verisi boş dönüyor; Türkiye için açık su sıcaklığı ölçümü bulunamadı (büyük göllerde uydu ile kontrol edilebilir).

## Açık konular (araştırılacak / karar bekleyen)
- Ağırlıkların toplamının 100'e denkleştirilmesi.
- Ayın kendi puanı (evre/geçiş).
- Nehirde ışık payı çok yüksek (~28–35); nehir puanı ışığa fazla bağlı, konuşulacak.
- Göl/nehirde kalem az olduğu için puan uçlara kolay gidiyor.
- Eksik etkenler: gelgitsiz akıntı (Boğazlar, rüzgâr akıntısı); gece ay ışığı (ışık kaleminde gece hep 0,5, dolunay/yeniay farkı yok: tutarsızlık); yağmur sonrası nehir ağzı bulanıklığı/tatlı su; upwelling/ani soğuk su; av yasakları/üreme dönemi; gün uzunluğu/mevsim; göllerde hava sıcaklığı.
- Bulanıklık: kanıt çelişkili ve verisi yok, puana girmedi.
- Fikir (Özcan): kullanıcı sayısı artınca kaydedilen avlardan formül ayarlanacak; av sayısı o koşulda balığa çıkılan süreye oranlanmalı, anlamlı sonuç için yüzlerce kayıt gerekir.
- KARAR (1 Oca, Özcan): balığa göre puan Pro özelliği olacak; genel puan herkese aynen kalır, Pro kullanıcı seçtiği balığa göre ayrı puan görür. Ekran ONAYLANDI (1 Oca); gruplar ve formül hazır, onay bekliyor: `balik-puani/oku.md`. Arka planda tür tür değil, benzer şartlarda yaşayan ve avlanan türler gruplanır, formül gruba göre çalışır; kayıtlar arttıkça avlardan inceltilir. Gruplar ve ağırlıklar kaynakla hazırlanıp onayına sunulur, ekran önce taslak.
