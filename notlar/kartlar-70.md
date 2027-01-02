# 70 yeni balık kartı (2 Oca 2027): HAZIR, sonraki sürüme girer

Özcan (2 Oca): "Direkt programa yüklenecek şekilde hazırlayabilirsin hepsini." Çizimler ve kartlar için ayrıca onay gerekmez; yayın yine "güncelle" deyince.

## Kodda yapılacak
1. `python3 araclar/kartlar.py` çalıştırılır: 70 kart, 70 resim ve 5 yeni zehir uyarısı uygulamaya girer. Yeni toplam 226 kart (158'i `yeni-kartlar.json`).
2. `AC_ASIL`'e eklenir, yoksa bu adlar yazılınca kart artık kendiliğinden seçilmez: `levrek:'Levrek', mezgit:'Mezgit', uskumru:'Uskumru', pisi:'Pisi', perch:'Perch', yayin:'Yayın', 'gol alabaligi':'Göl alabalığı', morina:'Morina', halibut:'Halibut', sarikuyruk:'Kuzu balığı'`. Ötekiler altta öneri kalır (sargoz ve somon gibi). "kob" seçilmez (Kobya da var), "dev orfoz" iki kartı listeler.
3. Testlerdeki sayılar: test_v98'de 88 → 158, 156 → 226; test_v97'deki 156 ve "Türkiye suları" sayıları da değişir. "sargoz" testinde altta artık iki öneri var (Zebra sargoz, Sivriburun karagöz); "dev orfoz" iki kart listeler. Claude sohbeti geçici kopyada denedi: kalanlar yalnız bu sayılar ve iki ad, test.py/test_v96/test_v99 geçti.
4. **Türkiye sınırı** (`LIMITS`'e eklenir): `'Çivisiz kalkan':{cm:45,cnt:'1 adet',ban:[[4,15,6,15]],note:'Kalkan sınırı (bütün Scophthalmus türleri)'}`. Av ekle uyarısı ve paylaşım engeli bu kartta da denenir. Öteki beşi (Benekli levrek, Karpuzcuk, Zebra sargoz, Tombik, Tiryaki) "Diğer türler": boy sınırı yok, en fazla 5 kg/kişi; hiçbiri yasak listesinde değil.
   - Kontrol (2 Oca, Resmî Gazete asılları): 2024/21 Çizelge 1 ve 7, 2026/26 değişikliği. Tebliğde kalkan "Scophthalmus spp.", levrek yalnız Dicentrarchus labrax, mercan yalnız Pagellus erythrinus, sargoz yalnız Diplodus sargus, yazılı orkinos yalnız Euthynnus alletteratus.
5. Resim boyutu: 70 resim çevrimdışı önbelleğe (sw.js) eklenir; ilk kurulum süresi telefonda denenir.

## Zehir uyarıları (Özcan: "zehirli türler ve uyarımıza dikkat edelim")
- Kırmızı "Dikenleri zehirli" + ortak ilk yardım: Tiryaki, Kanal yayını, Mavi yayın, Yassıbaş. Kraliçe balığı: "Dikenleri zehirli olabilir" (kanıt yakın akrabasında).
- Sarı "Tropik sularda zehirleyebilir" (siguatera, yeni uyarı; kendi belirti ve ilk yardım adımları var): Bonefish, Crevalle tralı, Kral uskumru, İspanyol uskumrusu, Kızıl snapper, Gri snapper, Dev tral, Mavi yüzgeçli tral, Mangrov snapperi, Orfoz - Dev (Hint-Pasifik); eski karttan Orfoz - Dev (Goliath).
- Kara deniz levreği: FishBase "Venomous" yazıyor, başka kaynak doğrulamıyor; uyarı konmadı, ipucunda "dikenleri çok keskindir" yazıyor.
- Kaynaklar: FishBase (70 türün sayfası tek tek okundu), FDA Table 3-2, CDC ve ECDC siguatera sayfaları, Museums Victoria (yassıbaş), BMC Evol Biol 9:282 (yayınlar), VAPAGuide / Halstead 1972 (kraliçe balığı).

## Kaynak durumu
- Yer, derinlik, su türü ve en büyük boy: FishBase. Kaynakta derinlik sınırı olmayan türde sayı yazılmadı.
- Dönem, bulunan resmî ya da av takvimleriyle: FWC (Florida), Virginia, California Sea Grant, Wisconsin DNR, britishseafishing, Avustralya ve Güney Afrika av takvimleri. Tek tek kaynağı bulunmayanlar genel bilgiden: Dorado, Nil levreği, Kaplan balığı, Kızıl mercan, Horoz balığı, Kraliçe balığı, Mermer alabalık, Halibut, Tautog, Bonefish ve Akdeniz türleri. Yem ve ipuçlarının bir bölümü de genel bilgidir.
- Ad değişikliği: "Sarıkuyruk" kartı "Sarıkuyruk - Okyanus" oldu, çünkü Türkiye'de sarıkuyruk bizim Kuzu balığı. "Dev orfoz (Hint-Pasifik)" Goliath gibi "Orfoz - Dev (Hint-Pasifik)" yazıldı.
- Türkiye suları listesine girenler: Benekli levrek, Çivisiz kalkan, Karpuzcuk, Zebra sargoz, Tombik, Tiryaki.
