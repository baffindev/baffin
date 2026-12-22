#!/usr/bin/env bash
set -euo pipefail

BIN="$(cd "$(dirname "$0")/.." && pwd)/baffin"
GEN="$(cd "$(dirname "$0")" && pwd)/gen_site.py"
WORK="$(mktemp -d /tmp/baffin-bench-XXXXXX)"
trap 'rm -rf "$WORK"' EXIT

run_stats() {
  python3 -c '
import resource, subprocess, sys, time
t0 = time.perf_counter()
r = subprocess.run(sys.argv[1:])
dt = time.perf_counter() - t0
ru = resource.getrusage(resource.RUSAGE_CHILDREN)
print(f"rss_mb={ru.ru_maxrss/1024:.1f} wall_ms={dt*1000:.1f} rc={r.returncode}")
sys.exit(r.returncode)
' "$@"
}

for PAGES in 1000 10000; do
  SITE="$WORK/site-$PAGES"
  echo "=== $PAGES pages ==="
  python3 "$GEN" --out "$SITE" --pages "$PAGES" --static 200

  echo "--- cold build (--stats) ---"
  run_stats "$BIN" build "$SITE" --clean --stats

  echo "--- warm no-op build (--stats) ---"
  run_stats "$BIN" build "$SITE" --stats

  echo "--- single post edit (--stats) ---"
  printf '\nUpdated.\n' >> "$SITE/content/blog/post-00000.md"
  run_stats "$BIN" build "$SITE" --stats

  echo "--- single partial edit (--stats) ---"
  printf '<!-- v2 -->\n' >> "$SITE/templates/partials/nav.html"
  run_stats "$BIN" build "$SITE" --stats

  echo "--- hyperfine cold vs warm ---"
  hyperfine --warmup 1 --runs 5 \
    --command-name "cold-$PAGES" "$BIN build $SITE --clean" \
    --command-name "warm-$PAGES" "$BIN build $SITE"
done
