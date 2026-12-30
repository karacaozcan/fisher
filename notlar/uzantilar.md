# Claude Code uzantıları: kurulum ve kontrol listesi

Özcan istedi (28 Ara 2026). Claude Code her oturumun başında bu listeyi kontrol eder:
1. Terminalde `claude plugin list` çalıştır; skill'ler için proje klasöründeki `.claude/skills` klasörüne bak.
2. "Kurulacak" satırlarından eksik olan varsa Özcan'a tek cümleyle söyle, onayını alıp kur. Kurulu olanı yeniden kurma.
3. Kurulunca kutuyu [x] yap, tarihi yaz ve commit'e ekle. Kurulum hata verirse nedenini satırın altına yaz.
4. Hepsi kuruluysa hiçbir şey söyleme, işe geç.

## Kurulacak
- [x] (28 Ara) **Firebase bilgileri (Google, resmî)**: `npx skills add firebase/agent-skills --agent=claude-code --skill=firebase-basics --skill=firebase-auth-basics --skill=firebase-firestore --skill=firestore-rules-creation --skill=firebase-security-rules-auditor` (depo klasöründe). Yalnız bu beşi kurulur; paketin tamamı kurulmaz. Kontrol: `.claude/skills` içinde `firebase-security-rules-auditor`. Yalnız skill'ler kurulur; eklenti biçimi canlı veritabanı bağlantısını da kurar, onu ayrıca sor. İlk iş: `kurallar/firestore.txt` denetimi; bulguyu sade dille anlat, onaysız değiştirme.
- [x] (28 Ara) **Security Guidance (Anthropic, resmî)**: Claude Code içinde `/plugin install security-guidance@claude-plugins-official`, sonra `/reload-plugins`. Kontrol: `claude plugin list`. "Marketplace not found" derse önce `/plugin marketplace add anthropics/claude-plugins-official`.
- [x] (28 Ara) **RTK (rtk-ai/rtk)**: uzun komut çıktılarını kısaltıp kotadan tasarruf eder. `cargo install --git https://github.com/rtk-ai/rtk` ya da depodaki sürümler, sonra `rtk init -g`, Claude Code yeniden başlatılır. Kontrol: `rtk gain` tasarruf tablosu göstermeli; "command not found" derse yanlış RTK (Rust Type Kit) kurulmuştur, kaldır. Her komutun önüne geçtiği için kurmadan Özcan'a haber ver; test çıktısında eksik bir şey görünürse komutu RTK'siz tekrarla.
- [x] (28 Ara) **Agent Browser (Vercel)**: deneme sitesini kendi açıp kontrol eder. `npm i -g agent-browser && agent-browser install`, sonra `npx skills add vercel-labs/agent-browser --agent claude-code`. Kontrol: `agent-browser --version`.
  - Kural: yalnız test hesabıyla çalışır; Özcan'ın kendi hesabıyla giriş yapılmaz.
- [x] (28 Ara) **Karpathy kuralları (multica-ai/andrej-karpathy-skills)**: düşün, sade tut, yalnız gereken yere dokun, hedefi belirle. Topluluk işi, Karpathy'nin resmî paketi değil. `claude plugin marketplace add multica-ai/andrej-karpathy-skills`, `claude plugin install andrej-karpathy-skills@karpathy-skills`. Kontrol: `claude plugin list`.
- [x] (28 Ara) **Grill me (Matt Pocock)**: yalnız iki skill: `npx skills@latest add mattpocock/skills --skill=grill-me --skill=grilling`. Paketin geri kalanı kurulmaz. Kontrol: `.claude/skills` içinde ikisi. `grill-me` yalnız elle çağrılır; kendiliğinden soru için `grilling` kullanılır.
  - Kural: yeni ve büyük bir özelliğe başlamadan önce Özcan söylemeden `grilling` ile soru sor (sade dille, teker teker). Küçük düzeltmelerde sorma.

### Kurulum notları (28 Ara)
- Kalıcı (depoda, `.claude/skills`): Firebase (5 beceri), Grill me (`grill-me`, `grilling`), Agent Browser skill'i, `surum` (kendi yazdığımız, yalnız elle çağrılır).
- Otomatik (28 Ara): bulutta "fisher" ortamının kurulum betiği RTK 1.4.0, Agent Browser 0.45.1, Security Guidance ve Karpathy'yi her yeni makinede kurar; kurulamayanı atlar. Yeni oturum "fisher" ortamı seçilerek açılmalı ("Default" ortamında betik yok). İlk yeni oturumda kontrol edildi (28 Ara): hepsi kendiliğinden kuruldu.
- RTK: hazır sürüm (`rtk-x86_64-unknown-linux-musl.tar.gz`) checksum'ı doğrulanıp kuruldu; veri gönderimi kapalı (`rtk telemetry disable`). Filtresiz çıktı: `rtk bypass <komut>`.
- Agent Browser: `agent-browser install` gerekmez; `AGENT_BROWSER_EXECUTABLE_PATH=/opt/pw-browsers/chromium` ve `--args "--no-sandbox"` ile çalışır. Deneme sitesinde denendi (v88 açıldı); karacaozcan.github.io bulut ağında izinli (28 Ara).
- `kurallar/firestore.txt` denetimi yapıldı (28 Ara); düzeltilen kurallar aynı gün yayına alındı ve `testler/kural_testi.js` genişletildi. Bulguların ayrıntısı Özcan'ın sohbetinde.
- `grilling` soruları toplu soruyor; Özcan'a yine teker teker sorulur.

## Mağaza öncesi kurulacak
- [ ] **Android skill'leri (Google, resmî)**: github.com/android/skills içinden yalnız gerekenler (izinler, performans).

## İsteğe bağlı, Özcan'a sorulur
- [ ] GitHub eklentisi (yalnız `fisher` deposuna yetki), Semgrep (ücreti önce kontrol edilir).

## Kurulmayacak (Özcan ile konuşuldu)
- 30 Ara'da kaldırılan beceriler (yeniden kurulmaz): xcode-project-setup, extension-to-functions-codebase, firebase-ai-logic-basics, firebase-analytics, firebase-app-hosting-basics, firebase-crashlytics, firebase-data-connect, firebase-hosting-basics, firebase-remote-config-basics, firebase-ssr.
- Superpowers, Everything Claude Code, UI UX Pro Max, Ponytail, Caveman, Frontend Design, Find Skills, Matt Pocock paketinin geri kalanı, "Agency Agents" ve benzeri toplu paketler, Playwright eklentisi, Headroom, Context Mode. Bilinmeyen kaynaktan skill kurulmaz.
