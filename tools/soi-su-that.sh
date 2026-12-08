#!/bin/bash
# Run on the Mac (device_bash): [SHA=<commit>] bash soi-su-that.sh [url-path ...]   (SHA avoids GitHub raw cache of main)
# Downloads the main live pages + every province page, checks them against data/chung.json (tools/check-chung.js from GitHub main).
# Skips items Thao chose to keep (data/chung.json soi_bo_qua). Prints only pages with wrong facts (phi hoa mang, hotline, khuyen mai het han, uu dai camera...).
S=https://fptwifishop.vn
RAW=https://raw.githubusercontent.com/thaofptwifishop/fptwifishop-modules/${SHA:-main}
D=$(mktemp -d); mkdir -p "$D/tools" "$D/data" "$D/trang"
curl -s -m 30 "$RAW/tools/check-chung.js" -o "$D/tools/check-chung.js"
curl -s -m 30 "$RAW/data/chung.json" -o "$D/data/chung.json"
if [ $# -gt 0 ]; then P="$*"; else
  P="/ /lap-mang-fpt /lap-dat-fpt-play /bang-gia-fpt /fpt-camera /fpt-doanh-nghiep /modem-access-point-fpt /cong-tac-vien /fcitizen"
  for t in $(curl -s -m 30 "https://api.github.com/repos/thaofptwifishop/fptwifishop-modules/contents/data" | grep -o '"name": "tinh-[a-z-]*\.json"' | sed 's/.*tinh-//;s/\.json"//'); do P="$P /lap-mang-fpt-$t"; done
fi
for p in $P; do n=$(echo "${p#/}" | tr '/' '_'); curl -s -m 30 "$S$p" -o "$D/trang/${n:-trang-chu}.html" & done; wait
node "$D/tools/check-chung.js" "$D/trang" | sed "s#$D/trang/##" | node -e '
const b=JSON.parse(require("fs").readFileSync(process.argv[1],"utf8")).soi_bo_qua||[];
require("fs").readFileSync(0,"utf8").split("\n").filter(l=>l&&!b.some(x=>l.includes(": "+x.ten+":")&&(!x.trang||l.includes(" "+x.trang+".html:")))).forEach(l=>console.log(l))' "$D/data/chung.json"
echo "soi $(echo $P | wc -w) trang"
rm -rf "$D"
