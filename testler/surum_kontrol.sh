#!/usr/bin/env bash
# Sürüm numarası 4 yerde aynı mı? Değilse hangisinin ne olduğunu yazar ve 1 ile çıkar.
# Kullanım: bash testler/surum_kontrol.sh [klasör]   (varsayılan: deneme)
# GitHub testi ve .claude/settings.json (git push öncesi) bunu çalıştırır.
set -uo pipefail
cd "$(dirname "$0")/.." || exit 1
K=${1:-deneme}; hata=0; ilk=""
bak() { # ad, dosya, başındaki, sonundaki
  local n; n=$(grep -aoE "$3[0-9]+$4" "$2" 2>/dev/null | grep -oE '[0-9]+' | sort -u | paste -sd, -)
  [ -n "$n" ] || { n="yok"; hata=1; }
  ilk=${ilk:-$n}; [ "$n" = "$ilk" ] || hata=1
  case $n in *,*) hata=1;; esac
  echo "  $1: $n"
}
bak "sayfadaki etiket (vtag)" "$K/index.html" '<span class="vtag">v' '</span>'
bak "Ayarlar yazısı" "$K/index.html" 'Bluehook · sürüm ' ' · DENEME'
bak "BH_V" "$K/index.html" 'var BH_V=' ';'
bak "sw.js önbellek adı" "$K/sw.js" 'bit-deneme-v' ''
if [ $hata = 0 ]; then echo "✅ Sürüm numarası 4 yerde aynı: $ilk"; else echo "❌ Sürüm numarası 4 yerde aynı değil"; exit 1; fi
