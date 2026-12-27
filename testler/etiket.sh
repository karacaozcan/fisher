#!/usr/bin/env bash
# Her deneme sürümüne bir etiket koyar: deneme-v84, deneme-v85 ...
# Aynı sürüm numarasıyla yeni dosya yüklenirse etiket yeni hale taşınır.
# Etiketi olmayan eski sürümler de geçmişten bulunup bir kez etiketlenir.
set -uo pipefail
surum() { git show "$1:deneme/index.html" 2>/dev/null | grep -aoE 'sürüm [0-9]+ · DENEME' | head -1 | grep -oE '[0-9]+'; }

simdi=$(surum HEAD)
[ -n "$simdi" ] || { echo "Sürüm numarası bulunamadı"; exit 1; }
son=$(git log -1 --format=%H -- deneme)
git tag -f "deneme-v$simdi" "$son" && git push -f origin "refs/tags/deneme-v$simdi" || exit 1
echo "✅ Etiket: deneme-v$simdi" | tee -a "${GITHUB_STEP_SUMMARY:-/dev/null}"

gorulen=" $simdi "
for c in $(git log --format=%H -- deneme/index.html); do
  v=$(surum "$c"); [ -n "$v" ] || continue
  case "$gorulen" in *" $v "*) continue;; esac
  gorulen="$gorulen$v "
  git rev-parse -q --verify "refs/tags/deneme-v$v" >/dev/null && continue
  git tag "deneme-v$v" "$c" && git push -q origin "refs/tags/deneme-v$v" || echo "Eski sürüm etiketlenemedi: v$v"
done
exit 0
