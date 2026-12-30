# Bluehook — Claude Code devir notu

Kullanıcı: Özcan (Türkçe konuşur; kısa, gereksiz açıklamasız yaz). Bu dosya Claude Code'da işi sürdürmek için yazıldı (son güncelleme 30 Ara 2026, sürüm 97 yayında).

## Notlar (her oturumda okunur)
Bu klasördeki notlar Özcan'ın kararlarının tamamıdır; bir şey unutulmasın diye her oturumda otomatik yüklenir. Yeni bir karar, kural ya da yapılacak iş çıkınca ilgili nota hemen ekle ve aynı commit'te gönder; biten işi bekleyen-isler.md'den silip surum-arsivi.md'ye yaz.
- @notlar/calisma-kurallari.md — Özcan ile çalışma ve uygulamanın kalıcı kuralları
- @notlar/bekleyen-isler.md — sıradaki işler ve verilen kararlar
- @notlar/aktivite-puani.md — puan araştırması, kararlar ve açık konular
- @notlar/magaza-oncesi.md — Google Play öncesi yapılacaklar ve mağaza sonrası planlar
- @notlar/surum-arsivi.md — hangi sürümde ne yapıldı
- @notlar/test-notlari.md — Özcan ile birlikte yapılan canlı testlerin bulguları (Claude sohbetinden); düzeltilmemiş maddeler bekleyen iştir
- @notlar/uzantilar.md — kurulacak Claude Code uzantıları; her oturumun başında kurulu mu diye kontrol et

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
- `testler/test.py` — genel otomatik test (`python3 testler/test.py deneme`). `test_hesap.py` (hesap değişince veri ayrılması), `test_yanit.py` (yoruma yanıt), `test_ekran.py`, `test_v87.py`, `test_v88.py` (düzenleme, Keşfet, istekler, profil), `test_v89.py` (hikaye katmanları, kırpma, gönderi düzenleme, paylaşma, Bildirimler; sahte sunucuyu test_v88'den alır), `test_v90.py`, `test_v91.py`, `test_v92.py`, `test_v93.py` (iki telefon, tek sahte sunucu), `test_v94.py` (kapanan uygulama, internetsiz sıra; sahte sunucuyu test_v93'ten alır), `test_v95.py` (68 balık kartının resmi), `test_v96.py` (meralar, yakın mera kartı, balık adının seçilmesi; sahte Google haritası ve sahte hava), `test_v97.py` (Keşfet, Av raporu, Haber ver, mera penceresi, Seç listesi; yardımcıları test_v96'dan alır), `test_bildirim.js` (sunucu, `node` ile), `kural_testi.js` (Firestore kuralları; Firebase benzeticisi ve `npm i firebase @firebase/rules-unit-testing` ister).
- `kurallar/firestore.txt` — konsoldaki Firestore kurallarının tam kopyası; kural değişince ikisi birlikte güncellenir. `hikaye-storage.txt` Storage kuralının hikaye bölümü.
- `testler/hepsi.sh`: bütün testler (yeni test dosyası kendiliğinden katılır; kural testi Java 25 ister). GitHub'da uygulama, sunucu, kural ya da test değişince aynı betik çalışır (`deneme-test.yml`). Tarayıcı testlerde dışarıya kapalıdır (`--host-resolver-rules`): sayfadaki engel çevrimdışı katmanı (sw.js) kapsamaz, gerçek Firebase'e gidebilir.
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

- **v86–v88 (27–28 Ara):** gerçek hikayeler, karşılıklı test düzeltmeleri, hikaye ve gönderi düzenleme, Hikayene ekle, tek sayfa Keşfet, mesaj istekleri, otomatik takip, kişi profili. Ayrıntı notlar/surum-arsivi.md.
  - v88 kodu `deneme/index.html` sonundaki "v88" bloğunda. Blok içindeki işlevler sonradan yeniden atanıyor; testte `window.__bh` üzerinden çağrılmalı, sayfadaki genel ad eski işlevi verir.
  - Firestore alanları: hikaye `ov` (katmanlar), `bg`, `tg`, `sh` (Hikayene ekle); gönderi `note`, `bg`, `tg`, `tu`; `prefs` `acp`, `dl` (mesaj istekleri); `pub` `k`, `ds`, `st`, `fi`, `fo`; `ntf` (Bildirimler kayıtları, yalnız sunucu yazar).

- **v89 (28 Ara, deneme sitesinde):** v88 test düzeltmeleri. Kod `deneme/index.html` sonundaki "v89" bloğunda; küçükler yerinde.
  - Alanlar: gönderi `cid` (avın günlükteki kimliği); av kaydı `kn` (kanca kazandırdı/paylaşıldı); `prefs` `ns` (Bildirimler'in son okunduğu an); `ntf` türleri `tp ts rp cm mn lk sl fo fa fr ms` (`mn` yorumda etiket, `cid` yorumun kimliği); telefonda `bit_ntdl` (silinen satırlar); `tagd` (etiket bildirimi gönderilenler, yalnız sunucu).
  - Hikaye katmanlarında `py` 9:16 alanın dışına taşabilir (-0,6–1,6); `ovSafe` izlerken güvenli alana oturtur.

- **v90 (28 Ara, deneme sitesinde):** kod `deneme/index.html` sonundaki "v90" bloğunda; küçükler yerinde.
  - Alanlar: `pub.nk` (ada göre arama için kelime başları, yalnız sunucu yazar; `nkOf` ile uygulamadaki `nmW` aynı kalmalı); `prefs.em` (e-posta adresimle bulunabileyim); `mailq` (günlük e-posta arama sayacı) ve `srv` yalnız sunucu.
  - `bhClear(etiketler)` telefon çubuğundaki bildirimi kaldırır; etiketler `functions/index.js` ve `bhNotify` ile aynı olmalı (`ntTags`).

- **v91 (28 Ara, deneme sitesinde):** kod `deneme/index.html` sonundaki "v91" bloğunda; küçükler yerinde.
  - Bildirimlerde "görüldü" (`bit_ntfs`, `bit_ntseen`, `prefs.ns`; zil ve telefon çubuğu) ile "okundu" (`bit_ntrb`/`prefs.rb` geçiş anı, `bit_ntrd`/`prefs.rd` dokunulan kayıtlar, `bit_ntry` yerel satırlar) ayrıdır; Yeni / Daha önce ayrımı `ntUn` ile yapılır.
  - Profil fotoğrafı: `pub.ph` (yalnız sunucu; `setAv`, Google hesabındaki fotoğrafın 192 px kopyası, Storage `avatars/{uid}/`). Uygulamada kişi yuvarlağı `frAv(ad, kullanıcı, boy, uid)` ile çizilir; uid verilmezse fotoğraf çıkmaz. Telefonda `bit_av` (bir saatlik saklama).

- **v92 (29 Ara, deneme sitesinde):**
  - `bit_prp` {uid: {age, lang}}: sunucuya ulaşmamış yaş/dil değişikliği (`fbSync(k)`); varken sunucudaki yaş telefona yazılmaz.
  - Harita notlarında (`BINTL.notes`) `x:1`: yasağı ya da sınırı kesinleşmemiş yer; kesik turuncu daire, av kaydını ve paylaşımı engellemez.
  - Yorum eklerken ve silerken gönderiye `cm` ile birlikte `lc` (yorumun kimliği) tek işlemde yazılır.

- **v93 (29 Ara, deneme sitesinde):**
  - `users/{uid}/meras/{id}` ve `users/{uid}/gear/{tür_id}`: alanlar + `up` (değişiklik anı); silinen kayıt `{del, up}` olarak durur. Kod `hsSync`, `hsMark`; meralar yalnız `meraSave`, ekipman yalnız `gearSave` ile yazılır (yoksa değişiklik gönderilmez). Telefonda `bit_hsu` (gönderilmemişler), `bit_hsv_{uid}` (sunucuda görülen son `up`).
  - Kanca: `wallet/{uid}` (`b` bakiye, `t` toplam, `d` UTC gün, `n` o günkü sayı), `wallet/{uid}/aw/{avın kimliği}`, `gift/{özet}`, `cfg/kanca` (bütün değerler). Yalnız sunucu yazar. Telefonda `bit_wl`, `bit_wlp` (bekleyenler), `bit_kcfg`. `pub.k` alanını sunucu yazar.

- **v94 (30 Ara, deneme sitesinde):**
  - Tarayıcı localStorage'ı diske geç yazar. Hesaba gidecek kayıtlar IndexedDB `kv/snap` içine de anında yazılır (`dskT`, `store.set` içinden; anahtarlar `DSK_K`), açılışta `dskLoad` sırası (`bit_sn`) yeni olanı geçerli sayar. Kaybolmaması gereken yeni bir anahtar `DSK_K`'ye eklenir. `bit_cs_rm`: silinen avların kimlikleri.
  - Firestore isteği `fsW` ile beklenir (15 sn; bağlantı ölüyse yenilenir).
  - Paylaşım sırası: IndexedDB `kv/shq`, kod `SQ`, `sqFlush`, `poPublish`; bekleyen kancada (`bit_wlp`) `q:1` = henüz gönderilmedi.

- **v96 (30 Ara, deneme sitesinde):**
  - Avda `mr`: avın bağlandığı meranın kimliği; yoksa ya da mera silindiyse `mpMeras` 100 metre (`MR_M`) içindeki en yakına bağlar. Mera listeleri yalnız `mpMeras` ile alınır, sıra (en yeni üstte) oradan gelir.

- **v97 (30 Ara, deneme sitesinde):** kod `deneme/index.html` sonundaki "v97" bloğunda; küçükler yerinde.
  - `functions/score.js`: aktivite puanının sunucu kopyası. Uygulamada `hourScore`, `solunar`, `WV`, `curEst`, `coastInfo`, `lakeFetch`, `lakeWave` ya da SunCalc değişirse burada da harfi harfine değişir (`test_bildirim.js` denetler).
  - `hab/{uid}` ("Haber ver"): `pr` `pu` `tz` `lang` `up` `L` (takip edilen avlar, en çok 5) uygulama yazar; `R` (`L` oluşan aralıklar, `x` süresi dolanlar) yalnız sunucu. `habs/{uid}` yalnız sunucu (gönderilen aşamalar, kıyı yönü). Telefonda `bit_hab`. Eşleşme sınırları `HB` (functions/index.js).
  - Av şartlarında (`cx`) `sr` `ss` gün doğumu ve batımı, `sl` solunar aralık (`M`/`m`/`p` + saatler). Konumu gizli, konumsuz ya da bölgesi elle yazılmış gönderiye `sr` `ss` yazılmaz, `sl` yalnız harftir; gönderinin `cx` alanı hep `cxPub(av, loc, bölge)` ile hazırlanır. Mesajda `k:'post'`, `pid`, `pc`. Mera penceresi `mrWin`, takip listesi `hbList`, `bhGo` hedefleri `hb` ve `hb:<mera>:<başlangıç>`.

## Google Play öncesi eksikler (özet; ayrıntı notlar/magaza-oncesi.md)
- Gizlilik politikası ve hesap silme için herkese açık web sayfaları.
- Kapalı test: en az 12 kişi, kesintisiz 14 gün.
- APK hedef API 36.
- Open-Meteo ticari plan (önce Özcan'la konuşulur).
- Google OAuth izin ekranındaki ad "Balık İştah Tahmini" → "Bluehook".
- Veri güvenliği formu; mağaza sürümünde harita Android'in kendi Google haritasına taşınacak.
