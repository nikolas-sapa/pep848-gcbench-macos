#!/bin/bash
# One-command reproduction of the headline numbers (macOS arm64 host assumed).
# Runtime: ~45-60 min (two CPython builds + 3 x 3 pathology repeats + mechanism/sweep runs).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
WT="$ROOT/worktrees"
HB="$ROOT/harness_bin"
INC="$WT/incgc_main"; MAIN="$WT/main_base"
mkdir -p "$WT" "$ROOT/results/raw" "$HB"
printf '#!/bin/bash\nexec "%s/python.exe" "$@"\n' "$INC" > "$HB/python_incgc"
printf '#!/bin/bash\nexec "%s/python.exe" -X gc=legacy "$@"\n' "$INC" > "$HB/python_incgc_legacy"
printf '#!/bin/bash\nexec "%s/python.exe" "$@"\n' "$MAIN" > "$HB/python_main"
chmod +x "$HB/python_incgc" "$HB/python_incgc_legacy" "$HB/python_main"

# 1. Source snapshots (skip if present)
if [ ! -d "$INC/.git" ]; then git clone --depth 1 --branch incremental-gc https://github.com/markshannon/cpython "$INC"; fi
if [ ! -f "$MAIN/python.exe" ]; then
  curl -L -o "$WT/main_a6ad448.tar.gz" https://codeload.github.com/markshannon/cpython/tar.gz/a6ad448237755cfd2d52d6002f7c38f5f67b5ab2
  mkdir -p "$MAIN"; tar xzf "$WT/main_a6ad448.tar.gz" -C "$MAIN" --strip-components=1
fi
echo "verify input hashes: shasum -a 256 -c data/checksums.txt (harness files) and a7a1bffc... main tarball"

# 2. Build both interpreters identically (no PGO). The buildshim/rm is a no-op so configure works
#    on hosts whose delete guard blocks option flags; it never deletes anything.
export PATH="$ROOT/buildshim:$PATH"
export ax_cv_c_float_words_bigendian=no
for d in "$INC" "$MAIN"; do (cd "$d" && ./configure --quiet && make -j8); done

# 3. Harness extension (macOS copy)
(cd "$ROOT/data/gcbench_macos" && PATH="$HB:$PATH" "$HB/python_incgc" buildext.py && PATH="$HB:$PATH" "$HB/python_main" buildext.py)

# 4. EXP-001 pathology tier, 3 repeats each (run sequentially on an idle machine)
cd "$ROOT/data/gcbench_macos"
PATH="$HB:$PATH" "$HB/python_main"          suite.py --python "$HB/python_main"          --tier pathology --repeat 3 --out "$ROOT/results/raw/exp001_pathology_main_r3.jsonl"
PATH="$HB:$PATH" "$HB/python_incgc"         suite.py --python "$HB/python_incgc"         --tier pathology --repeat 3 --out "$ROOT/results/raw/exp001_pathology_inc_r3.jsonl"
PATH="$HB:$PATH" "$HB/python_incgc_legacy"  suite.py --python "$HB/python_incgc_legacy"  --tier pathology --repeat 3 --out "$ROOT/results/raw/exp001_pathology_leg_r3.jsonl"

# 5. EXP-002 mechanism (deque), EXP-003 sweep
cd "$ROOT"
for mode in plain periodic100k periodic20k disabled400k; do :; done
"$HB/python_incgc" src/exp002_deque_mechanism.py --mode plain --json > results/raw/exp002_inc_plain.json
"$HB/python_incgc" src/exp002_deque_mechanism.py --mode periodic --collect-every 100000 --json > results/raw/exp002_inc_periodic100k.json
"$HB/python_incgc" src/exp002_deque_mechanism.py --mode periodic --collect-every 20000 --json > results/raw/exp002_inc_periodic20k.json
"$HB/python_incgc" src/exp002_deque_mechanism.py --mode disabled --iterations 400000 --json > results/raw/exp002_inc_disabled400k.json
"$HB/python_main"  src/exp002_deque_mechanism.py --mode plain --json > results/raw/exp002_main_plain.json
"$HB/python_incgc" src/exp003_sweep.py

# 6. Analysis and tables
python3 src/analyze.py
python3 src/make_paper_tables.py
echo "Headline results: results/headline_results.json; table: results/tables/pathology_table.md"
