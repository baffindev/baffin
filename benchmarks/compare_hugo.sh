#!/usr/bin/env bash
set -euo pipefail

BIN="$(cd "$(dirname "$0")/.." && pwd)/baffin"
GEN="$(cd "$(dirname "$0")" && pwd)/gen_site.py"
WORK="$(mktemp -d /tmp/baffin-vs-hugo-XXXXXX)"
trap 'rm -rf "$WORK"' EXIT

echo "=== Binary sizes ==="
echo "baffin: $(ls -lh "$BIN" | awk '{print $5}')  ($("$BIN" version))"
echo "hugo:   $(ls -lh "$(which hugo)" | awk '{print $5}')  ($(hugo version))"

run_one() {
  python3 -c '
import resource, subprocess, sys, time
label = sys.argv[1]
t0 = time.perf_counter()
r = subprocess.run(sys.argv[2:], stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
dt = (time.perf_counter() - t0) * 1000
ru = resource.getrusage(resource.RUSAGE_CHILDREN)
if r.returncode != 0:
    print(f"{label}: FAILED rc={r.returncode} stderr={r.stderr.strip()}")
    sys.exit(r.returncode)
print(f"{label:28s} {dt:7.1f} ms  rss={ru.ru_maxrss/1024:6.1f} MiB")
' "$@"
}

for PAGES in 1000 10000; do
  BS="$WORK/baffin-$PAGES"
  HS="$WORK/hugo-$PAGES"
  echo ""
  echo "================ $PAGES pages (+ 200 static files) ================"
  python3 "$GEN" --engine baffin --out "$BS" --pages "$PAGES" --static 200
  python3 "$GEN" --engine hugo --out "$HS" --pages "$PAGES" --static 200

  echo "--- Cold build (empty public/, no cache) via hyperfine ---"
  hyperfine --warmup 1 --runs 5 --style basic \
    --prepare "rm -rf '$BS/public' '$BS/.baffin'" \
    --command-name "baffin-hardlink-$PAGES" "$BIN build $BS" \
    --prepare "rm -rf '$BS/public' '$BS/.baffin'" \
    --command-name "baffin-copy-$PAGES" "$BIN build $BS --copy-static" \
    --prepare "rm -rf '$HS/public' '$HS/resources'" \
    --command-name "hugo-$PAGES" "hugo -s $HS --quiet"

  echo "--- Output file counts ---"
  echo "baffin html: $(find "$BS/public" -name '*.html' | wc -l)  total: $(find "$BS/public" -type f | wc -l)"
  echo "hugo   html: $(find "$HS/public" -name '*.html' | wc -l)  total: $(find "$HS/public" -type f | wc -l)"

  echo "--- Warm no-op build ---"
  "$BIN" build "$BS" >/dev/null
  hugo -s "$HS" --quiet
  run_one "baffin-warm-$PAGES" "$BIN" build "$BS"
  run_one "hugo-warm-$PAGES" hugo -s "$HS" --quiet

  echo "--- Single post edit ---"
  printf '\nUpdated post content.\n' >> "$BS/content/blog/post-00000.md"
  printf '\nUpdated post content.\n' >> "$HS/content/blog/post-00000.md"
  run_one "baffin-edit-post-$PAGES" "$BIN" build "$BS"
  run_one "hugo-edit-post-$PAGES" hugo -s "$HS" --quiet

  echo "--- Single partial edit ---"
  printf '<!-- v2 -->\n' >> "$BS/templates/partials/nav.html"
  printf '<!-- v2 -->\n' >> "$HS/layouts/partials/nav.html"
  run_one "baffin-edit-partial-$PAGES" "$BIN" build "$BS"
  run_one "hugo-edit-partial-$PAGES" hugo -s "$HS" --quiet
done
