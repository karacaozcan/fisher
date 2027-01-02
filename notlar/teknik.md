# Teknik bilgi: veri alanları ve kod kuralları

Uygulama, sunucu ya da kural kodu değişmeden önce okunur; kendiliğinden yüklenmez. Yeni alan ya da teknik kural buraya yazılır.

## Testler
- `testler/test.py` — genel otomatik test (`python3 testler/test.py deneme`). `test_hesap.py` (hesap değişince veri ayrılması), `test_yanit.py` (yoruma yanıt), `test_ekran.py`, `test_v87.py`, `test_v88.py` (düzenleme, Keşfet, istekler, profil), `test_v89.py` (hikaye katmanları, kırpma, gönderi düzenleme, paylaşma, Bildirimler; sahte sunucuyu test_v88'den alır), `test_v90.py`, `test_v91.py`, `test_v92.py`, `test_v93.py` (iki telefon, tek sahte sunucu), `test_v94.py` (kapanan uygulama, internetsiz sıra; sahte sunucuyu test_v93'ten alır), `test_v95.py` (68 balık kartının resmi), `test_v96.py` (meralar, yakın mera kartı, balık adının seçilmesi; sahte Google haritası ve sahte hava), `test_v98.py`, `test_v99.py` (Keşfet'te ülke filtresi), `test_v100.py` (yeni kartlar, boş ülke, ileri saat, bildirimden sohbet, mesajlar, günlükte rapor, ek şartlar), `test_v97.py` (Keşfet, Av raporu, Haber ver, mera penceresi, Seç listesi; yardımcıları test_v96'dan alır), `test_bildirim.js` (sunucu, `node` ile), `kural_testi.js` (Firestore kuralları; Firebase benzeticisi ve `npm i firebase @firebase/rules-unit-testing` ister).

## Sürüm sürüm alanlar ve kod kuralları
- **v85 (27 Ara, deneme sitesinde):**
  - Aynı telefonda hesap değişince veriler ayrılıyor (`acOn`, `AC_K` listesi, `bit_owner`). Çıkışta veriler `anahtar@uid` olarak saklanıyor, giriş ekranı açılıyor; aynı hesapla girince geri geliyor; misafir verisi giriş yapan hesaba geçiyor.
  - Yorumlarda "Yanıtla" (`cmThread`): "@kullanıcıadı" ile başlayan yorum o kişinin yorumunun altında girintili.
  - Bildirime (`post:pid`) dokununca Keşfet'te gönderi açılıp vurgulanıyor (`cmGoPost`).

- **v86–v88 (27–28 Ara):** gerçek hikayeler, karşılıklı test düzeltmeleri, hikaye ve gönderi düzenleme, Hikayene ekle, tek sayfa Keşfet, mesaj istekleri, otomatik takip, kişi profili. Ayrıntı notlar/arsiv/surum-arsivi.md.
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

- **v98 (31 Ara, deneme sitesinde):** kod "v98" bloğunda; küçükler yerinde.
  - Yeni kartlar `YK`/`YU` satırıdır, `araclar/kartlar.py` yazar, elle değiştirilmez. `YKM[n][4]` Türkiye listesinde, `inTR(n)`. Adı değişen kart `FREN` tablosuna eklenir (`fixFish`, `fNm`).
  - Yasal sınır doğrudan `LIMITS`'ten okunmaz: `LM(tür, enlem, boylam)`; yer verilmezse seçili konum, o da yoksa telefonun bölge ayarı (`bhTR`). Sınır verisi `TR_SU` (`araclar/turkiye_siniri.py`, Natural Earth). `noLaw` kart metninden Türkiye kurallarını ayıklar.
  - Av ekle: başlangıç hâli `lfZero()`; `S.lfLive` form yaşıyor, `S.lfPt` yeni formun hazır değerleri (haritadaki "Av kaydet"). Forma yeni alan eklenirse `lfZero`'dan geçer, `test_v98.py form` listesine de eklenir.
  - Köprü (APK 1.9): `noteOk()`, `noteSet()`; `onResume` → `window.__bhNote()`.

- **v99 (1 Oca, yayında):** kod "v99" bloğunda; küçükler yerinde.
  - Gönderide `cc`: iki büyük harfli ülke kodu (yalnız `posts`). Uygulama `ulCc` ile yazar; yazmadıysa sunucu (`onPostCc`, eskiler için `ccFill`, işareti `srv/cc`). Başka yer bilgisi yazılmaz.
  - `ccAt` uygulamada ve `functions/ulke.js`'de harfi harfine aynı; `deneme/ulke.json` = `functions/ulke.json` (`araclar/ulkeler.py` üretir; `TR_SU` değişince yeniden çalıştırılır). `test_bildirim.js` denetler.
  - Telefonda `bit_ulke` (kendi ülkesi), `bit_ulf` (seçim: yok / `{a:1}` / `{c:['*','DE']}`). Akış dinleyicileri `kuStart` ile kurulur, `KSF.pub` oradan dolar.
- **v100 (2 Oca, yayında):** kod "v100" bloğunda; küçükler yerinde.
  - Avda `cx` ek alanları (`CXE`): `cv`, `cd` akıntı hızı ve yönü, `cn` önceki 14 günün ortalamasına oranı, `cc` bulut, `vd` dalga yönü, `rd` nehir debisi. `cxEk` kayıttan sonra yazar; sıra `bit_cxq`. `cxPub` siler: gönderiye hiç yazılmaz.
  - `BINTL.tam`: Keşfet'te "Ülke seç" listesine giren ülkeler. `KU.m`: "henüz paylaşım yok" satırı (yalnız bellekte).

## Notlardan taşınan teknik kurallar
- Avda seçilen meranın kimliği: `mr`.
- `findMail` uygulamadan çağrılabilmeli: Cloud Run'da herkese açık çağrı izni olmalı (`firebase deploy` kendisi verir). Giriş ve doğrulanmış e-posta şartını işlev kendisi denetler.
- Storage kurallarında `avatars` için izin olmamalı; dosyayı yalnız sunucu yazar, resim adresindeki anahtarla okunur.
**Kanca ayarı:** Firestore `cfg/kanca`: `all` 10, `fr` 5, `day` 3, `neu` 20, `pro` 40, `proOn` kapalı. Konsoldan değişir, uygulama güncellemesi gerekmez.
- İspanya'nın kalanı ve Fransa bölgeleri v92'de kodlandı (veri: `notlar/ispanya-fransa-bolgeler.json`). Notlarda `x:1` = "Yasak bölge olabilir" (kesik turuncu daire); yeni ülkelerde de kullanılır.
**KURAL:** aynı adla yenilenen resmin adresine `FIMG_F`'de `?2` eklenir (`?3`…); yoksa telefonlar sakladığı eski resmi gösterir.
- **v101 (2 Oca, yayın onayı bekliyor) + APK 1.10:**
  - Bütün telefon bildirimleri `NTB` tablosunda: etiket, hedef (`bhGo`), baktıkça kalktığı ekranlar (`ntSeen`), süreli mi. Uygulama yalnız `bhNotify(tür, başlık, yazı, değerler, biteceği an)` ile bildirim gönderir. Yeni tür, sunucudan gelen dahil, önce tabloya yazılır; yazılmazsa `test_v101.py tablo` kalır.
  - Köprü: `note(json)` `{t,b,tag,go,x}`; `clearNotes` sonunda `*` olan etiketi önek sayar. Telefon → sayfa: `bhGo(hedef, etiket)`, `__bhPush(etiket)`. Eski APK'da `notify` kullanılır. Web'de `sw.js` `notificationclick` → `postMessage` ya da `?go=&tag=`.
  - Her bildirimin `gid` kimliği var; aynı dokunuş iki kez işlenmez (uygulama kapanıp açılınca telefon eski dokunuşu yeniden verir).
  - Her bildirim kendi grubundadır (`setGroup(tag)`): telefon kendisi gruplarsa gruba dokununca hedef açılmaz, hepsi birden silinir (öykünücüde görüldü).
  - Aynı olay sunucudan ve uygulamadan gelirse tek bildirim (`BhMsgService.twin`, 60 sn). `wx…`/`hb…` günü geçince telefonda kendiliğinden kalkar.
  - Arama: `attachAC(..., {k, cc})`; ülke `acCc`, balık o ülkede mi `acIn`, veri `ULB`. Disiplin adı hep `dsN`/`dsT` ile yazılır ("Çapari" yem olarak da var, İngilizcesi farklı).
  - Ekipman bölümü `gearFormUI`, `egSet`; "Set oluştur" gidiş dönüşü `egNew`/`egBack` (`S.egR`).
  - `apk.yml` yalnız main'de yayınlar, dalda APK'lar çıktı olarak kalır. `apk-test.yml` "bildirim" işi (on parça) APK'yı `BH_TEST_HOME` ile yerel sayfaya bağlayıp öykünücüde dener.
