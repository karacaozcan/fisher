#!/usr/bin/env bash
# Klasördeki bütün testleri çalıştırır: test*.py, test_*.js ve kural_testi.js. Yeni test dosyası kendiliğinden katılır.
# Biri kalınca ötekiler yine çalışır; sonunda kalanlar yazılır ve çıkış kodu 1 olur.
# Kullanım: bash testler/hepsi.sh            hepsi
#           bash testler/hepsi.sh test_v87   yalnız adı verilenler
# Kural testi Java 25 ister; Firebase araçları KT klasörüne bir kez kurulur.
set -uo pipefail
cd "$(dirname "$0")/.."
KT=${KT:-${TMPDIR:-/tmp}/bluehook-kural}; PY=${PYTHON:-python3}; SURE=${SURE:-600}
CIKTI=$(mktemp -d); OZET=${GITHUB_STEP_SUMMARY:-/dev/null}

kural() {
  if ! [ -x "$KT/node_modules/.bin/firebase" ]; then
    mkdir -p "$KT" && npm install --prefix "$KT" --no-audit --no-fund --loglevel=error \
      firebase@13.5.1 @firebase/rules-unit-testing@6.0.0 firebase-tools@16.0.1 || return 1
  fi
  echo '{"firestore":{"rules":"bos.rules"},"emulators":{"firestore":{"host":"127.0.0.1","port":8080},"ui":{"enabled":false}}}' > "$KT/firebase.json"
  echo 'service cloud.firestore { match /databases/{d}/documents { } }' > "$KT/bos.rules"
  local t="$PWD/testler/kural_testi.js"
  (cd "$KT" && NODE_PATH="$KT/node_modules" node_modules/.bin/firebase emulators:exec --project kural-testi --only firestore "node '$t'")
}
calistir() {
  local EK="${EK:-$CIKTI/ekran}/${1%.*}"; export EK
  case $1 in
    kural_testi.js) export -f kural; export KT; timeout "$SURE" bash -c kural ;;
    *.js) timeout "$SURE" node "testler/$1" ;;
    *) timeout "$SURE" "$PY" -u "testler/$1" ;;
  esac
}

if [ $# -gt 0 ]; then
  liste=(); for a in "$@"; do for f in "testler/$a" "testler/$a.py" "testler/$a.js"; do [ -f "$f" ] && liste+=("$(basename "$f")"); done; done
else
  mapfile -t liste < <(cd testler && ls test*.py test*.js kural_testi.js)
fi
[ ${#liste[@]} -gt 0 ] || { echo "Çalışacak test bulunamadı"; exit 1; }

kalan=(); satir=""
for t in "${liste[@]}"; do
  echo "::group::$t"; bas=$SECONDS
  calistir "$t" 2>&1 | tee "$CIKTI/$t.txt"; k=${PIPESTATUS[0]}; sn=$((SECONDS-bas))
  echo "::endgroup::"
  [ "$k" = 124 ] && echo "$SURE saniyede bitmedi" >> "$CIKTI/$t.txt"
  if [ "$k" = 0 ]; then satir+="✅ $t ($sn sn)"$'\n'; else kalan+=("$t"); satir+="❌ $t ($sn sn, çıkış $k)"$'\n'; fi
done

{
  echo; echo "$satir"
  if [ ${#kalan[@]} -eq 0 ]; then echo "Hepsi geçti: ${#liste[@]} test."
  else
    echo "Kalan ${#kalan[@]} / ${#liste[@]}: ${kalan[*]}"
    for t in "${kalan[@]}"; do echo; echo "$t:"; { grep -aE '❌|Error|bitmedi' "$CIKTI/$t.txt" || tail -5 "$CIKTI/$t.txt"; } | cut -c1-300 | head -8 | sed 's/^/    /'; done
  fi
} | tee -a "$OZET"
if [ -n "${GITHUB_ACTIONS:-}" ]; then for t in "${kalan[@]}"; do echo "::error title=Kalan test::$t"; done; fi
[ ${#kalan[@]} -eq 0 ]
