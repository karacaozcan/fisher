# Claude Code uzantıları: kurulum ve kontrol listesi

Özcan istedi (28 Ara 2026). Claude Code her oturumun başında bu listeyi kontrol eder:
1. Terminalde `claude plugin list` çalıştır; skill'ler için proje klasöründeki `.claude/skills` klasörüne bak.
2. "Kurulacak" satırlarından eksik olan varsa Özcan'a tek cümleyle söyle, onayını alıp kur. Kurulu olanı yeniden kurma.
3. Kurulunca kutuyu [x] yap, tarihi yaz ve commit'e ekle. Kurulum hata verirse nedenini satırın altına yaz.
4. Hepsi kuruluysa hiçbir şey söyleme, işe geç.

## Kurulacak
- [ ] **Firebase bilgileri (Google, resmî)**: `npx skills add firebase/agent-skills --agent=claude-code` (depo klasöründe). Kontrol: `.claude/skills` içinde `firestore-security-rules-auditor`. Yalnız skill'ler kurulur; eklenti biçimi canlı veritabanı bağlantısını da kurar, onu ayrıca sor. İlk iş: `kurallar/firestore.txt` denetimi; bulguyu sade dille anlat, onaysız değiştirme.
- [ ] **Security Guidance (Anthropic, resmî)**: Claude Code içinde `/plugin install security-guidance@claude-plugins-official`, sonra `/reload-plugins`. Kontrol: `claude plugin list`. "Marketplace not found" derse önce `/plugin marketplace add anthropics/claude-plugins-official`.

## Mağaza öncesi kurulacak
- [ ] **Android skill'leri (Google, resmî)**: github.com/android/skills içinden yalnız gerekenler (izinler, performans).

## İsteğe bağlı, Özcan'a sorulur
- [ ] GitHub eklentisi (yalnız `fisher` deposuna yetki), Semgrep (ücreti önce kontrol edilir).

## Kurulmayacak
- "Agency Agents" ve benzeri toplu paketler, Superpowers, Playwright eklentisi, Frontend Design. Bilinmeyen kaynaktan skill kurulmaz.
