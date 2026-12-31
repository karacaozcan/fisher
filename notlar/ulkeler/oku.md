# Ülke verileri (hazırlık yedeği)

Uygulamada henüz yok; sürüm 99 ve sonrasında kodlanacak. Biçim `notlar/ispanya-fransa-bolgeler.json` ile aynı.
- ABD: bölgeler ve kurallar. Kodlamadan önce `abd-kurallar.md` içindeki KONTROL GEREK bölümü çözülür.
- Almanya: 16 eyaletin kuralları ve deniz bölgeleri. Kodlamadan önce `almanya-kurallar.md` içindeki KONTROL GEREK bölümü çözülür; "[2]" işaretli rakamlar resmî metinden doğrulanır.

## Almanya iç suları (sonraki sürüm için hazır veri)
- `almanya-sinirlar.json`: eyalet → tür → `cm`, `max`, `ban`, `banned`, `not`; `genel` (bütün türler), `golet` (ücretli gölet). Biçim `LIMITS` ile aynı, `max` (en çok boy) yeni.
- `almanya-eyaletler.json`: eyalet sınırları. Sınıra 2 km'den yakın avda tek eyalet varsayılmaz, "eyalet sınırındasın, iki eyaletin kuralına bak" denir.
- `max` üstü balık da alınamaz (Hamburg, Hessen). `kartsiz` türler arama ve kartta çıkmaz; kart yapılınca `tur`a taşınır.
- Notlar Türkçe; İngilizceleri kodlanırken eklenir. Kodlamadan önce ekran taslağı Özcan'a gösterilir.

## Almanya ücretli göletleri
- `almanya-goletler.json` (golet_yap.py üretir). Yalnız `onayli` ve `sinir`ı dolu gölet uygulamaya girer; şu an hiçbirinin sınırı çizilmedi.
- Önce kuralın uygulanmadığı üç eyalet toplanır: Brandenburg, Saksonya-Anhalt, Baden-Württemberg. Kuralın zaten geçerli olduğu eyaletlerde (NI, NW, SH, HE) liste sonucu değiştirmez.
- Baden-Württemberg'de ücretli olması yetmez, balık çiftliği tesisi sayılması gerekir.
- Rehber siteler yalnız aday bulmak içindir; eyaleti bile yanlış yazabiliyorlar (Forellenhof Ittertal). Her sürümden önce onaylıların açık olduğu yeniden bakılır.
