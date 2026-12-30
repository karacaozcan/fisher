---
name: surum
description: Deneme sürümünü bir artırır, bütün testleri çalıştırır, notları günceller ve yayın için Özcan'ın onayını bekler. Yalnız elle çağrılır.
disable-model-invocation: true
---

# Yeni deneme sürümü

Sırayla yap; bir adım kalırsa dur, nedenini Özcan'a yaz. Onaydan önce `main` dalına hiçbir şey gönderme.

1. **Hazırlık.** `git fetch origin main && git merge --no-edit origin/main`. `notlar/teknik.md` varsa oku. `git diff --stat origin/main` ile bu sürüme ne girdiğine bak.
2. **Numara.** Yeni numara, `origin/main`'deki numaranın bir fazlasıdır; dalda zaten artırılmışsa yeniden artırma. Dört yer birlikte değişir:
   ```bash
   E=$(git show origin/main:deneme/sw.js | grep -oE 'bit-deneme-v[0-9]+' | grep -oE '[0-9]+'); Y=$((E+1))
   sed -i "s|<span class=\"vtag\">v$E</span>|<span class=\"vtag\">v$Y</span>|; s|Bluehook · sürüm $E · DENEME|Bluehook · sürüm $Y · DENEME|; s|var BH_V=$E;|var BH_V=$Y;|" deneme/index.html
   sed -i "s|bit-deneme-v$E|bit-deneme-v$Y|" deneme/sw.js
   bash testler/surum_kontrol.sh
   ```
3. **Testler.** Bütün testler: `bash testler/hepsi.sh`. Uzun sürerse adlarını vererek bağımsız parçalara böl, aynı anda en çok 4 test çalıştır; hiçbirini atlama. Kural testi Java 25 ister (`apt-get install -y openjdk-25-jre-headless`, sonra `JAVA_HOME` ve `PATH`). Kalan test varsa düzelt ve yeniden çalıştır; testi kapatma. Bitince `rm -rf test-ekranlari testler/__pycache__`.
4. **Notlar.** `CLAUDE.md`'deki sürüm numarası ve test listesi, `notlar/bekleyen-isler.md` (biten işler çıkar, sunucu, kural ya da APK gerekiyorsa yayın sırası yazılır), sürüm arşivi (ne yapıldı), telefon testinde denenecekler. Durum "yayın onayı bekliyor" yazılır.
5. **Commit.** Çalışma dalına commit'le ve gönder.
6. **Onay.** Özcan'a kısa yaz: sürüm numarası, ne değişti, test sonucu, önce yapılması gereken sunucu, kural ya da APK işi, kodlarken alınan kararlar. Son paragrafta tek soru sor: "Sürüm NN'yi yayınlayayım mı?" Cevap gelene kadar bekle.
7. **Yayın (yalnız onaydan sonra).** Kural ya da sunucu değiştiyse Özcan'ın yayında olduklarını söylemesi beklenir. `main` dalına gönder, GitHub testinin geçtiğini ve deneme sitesinde yeni numaranın yazdığını kontrol et, notlarda durumu "YAYINDA" yap ve gönder, Özcan'a haber ver.
