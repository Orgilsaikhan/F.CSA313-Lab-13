#!/usr/bin/env bash
# Нэг тест багцын mutation score-ийг хэмжинэ: scripts/mutmut_suite.sh tests_ai1 [label]
# mutmut 3.x нь setup.cfg-ээс тохиргоо уншдаг тул багц бүрт түр setup.cfg үүсгэнэ.
set -euo pipefail
cd "$(dirname "$0")/.."
suite="${1:?suite dir}"; label="${2:-$suite}"
rm -rf mutants .mutmut-cache
cat > setup.cfg <<CFG
[mutmut]
source_paths = calc.py
also_copy =
    pytest.ini
    ${suite}/
pytest_add_cli_args_test_selection =
    ${suite}/
CFG
out="results/mutmut-${label}.txt"
{
  echo "\$ mutmut run   # source_paths = calc.py, тест = ${suite}/"
  mutmut run 2>&1 | tr '\r' '\n' | grep -vE '^\s*$' | tail -3
  echo
  echo "\$ mutmut results --all true"
  mutmut results --all true 2>&1
  echo
  echo "# Амьд үлдсэн мутантуудын diff:"
  for m in $(mutmut results 2>/dev/null | awk -F: '/survived/ {gsub(/ /,"",$1); print $1}'); do
    echo; echo "\$ mutmut show $m"; mutmut show "$m" 2>&1
  done
} > "$out"
rm -rf setup.cfg mutants .mutmut-cache
res=$(sed -n '/^\$ mutmut results --all true/,/^# /p' "$out")
killed=$(grep -c ': killed' <<<"$res" || true); total=$(grep -c '__mutmut_' <<<"$res" || true)
echo "== $out  killed $killed / $total" | tee -a "$out"
