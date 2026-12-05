#!/bin/bash
# Run on the Mac (cloud cannot reach fptwifishop.vn):
#   bash lay-trang.sh > trang-quet.tsv
# URLs = sitemap.xml + every url already in data/trang.json (GitHub raw).
# Columns: url, title, description, canonical, article(0/1+), product(0/1+), robots, in sitemap(1/0)
S=https://fptwifishop.vn
RAW=https://raw.githubusercontent.com/thaofptwifishop/fptwifishop-modules/main/data/trang.json
one() {
  h=$(curl -s -m 25 "$1" | tr '\n\t' '  ')
  g() { printf '%s' "$h" | grep -oi "$1" | head -1 | sed "$2"; }
  t=$(g '<title>[^<]*' 's/<title>//I')
  d=$(g '<meta name="description" content="[^"]*' 's/.*content="//')
  c=$(g '<link rel="canonical" href="[^"]*' 's/.*href="//')
  r=$(g '<meta name="robots" content="[^"]*' 's/.*content="//')
  a=$(printf '%s' "$h" | grep -o '"@type": *"\(News\)\?Article"' | wc -l | tr -d ' ')
  p=$(printf '%s' "$h" | grep -o '"@type": *"Product"\|schema.org/Product"' | wc -l | tr -d ' ')
  m=0; grep -qxF "$1" "$SM" && m=1
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$1" "$t" "$d" "$c" "$a" "$p" "$r" "$m"
}
export SM=$(mktemp)
curl -s -m 60 $S/sitemap.xml | grep -o '<loc>[^<]*' | sed 's/<loc>//' > "$SM"
export -f one
{ cat "$SM"
  curl -s -m 60 $RAW | grep -o '"url": "[^"]*' | sed "s#\"url\": \"#$S#"; } | sort -u | xargs -P 24 -I{} bash -c 'one "$@"' _ {}
