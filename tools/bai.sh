#!/bin/bash
# Tin tuc fptwifishop.vn - chay tren Mac, trong thu muc "viet bai tin tuc":
#   bash bai.sh xem <slug> [dan-y | 10-30 | "chu can tim"]   doc bai dang chay tren web, dang chu gon
#   bash bai.sh cu [so bai]                                 cham diem bai cu, in bai nen viet lai truoc (chi tiet: tam/bai-cu.tsv), roi goi MCP gsc_chon_bai de xep theo hien thi
#   bash bai.sh top <url|slug> [...]                        dan y + so chu cua bai top (slug = bai cua minh de so), khong in noi dung
#   [SHA=<sha>] bash bai.sh so <slug> <url> <url> [url]   bai top co gi minh thieu, minh co gi rieng (SHA = ban nhap trong repo; ladypage cung dung duoc)
#   bash bai.sh luu <sha> <slug> [slug...]                   luu HTML bai da lam tu GitHub ve thu muc nay
#   bash bai.sh tai <slug>                                   tai trang vao tam/<slug>.html (de bai.py nhap)
#   bash bai.sh gia                                          tai bang gia goc + bao gia nao lech (tam/bgf.html, lfp.html, lmf.html)
#   bash bai.sh soi "<tinh>" ["phuong, xa"] ["MA GOI, ..."] soi nhanh gia fpt.vn + link AM so voi /bang-gia-fpt, vai dong, khong can trinh duyet
#   bash bai.sh lech [bai | slug...]                         trang, bai nao tren web cu hon repo / bi sua tay, in lenh dan (bai = chi bai tin)
cd "$(dirname "$0")" || exit 1
S=https://fptwifishop.vn
G=https://raw.githubusercontent.com/thaofptwifishop/fptwifishop-modules
# always the newest version of this file (skipped inside the repo)
F=$(basename "$0")
if [ -z "$BAI_MOI" ] && [ ! -d ../.git ]; then M=$(mktemp); if curl -sf -m 15 "$G/main/tools/bai.sh" -o "$M" && [ -s "$M" ] && ! cmp -s "$M" "$F"; then cp "$M" "$F.moi" && mv -f "$F.moi" "$F"; rm -f "$M"; BAI_MOI=1 exec bash "$F" "$@"; fi; rm -f "$M"; fi
lay() { curl -sf -m 60 "$G/${SHA:-main}/$1" -o "$2" || { echo "khong tai duoc $1"; exit 1; }; }
tai1() { curl -sfL -m 30 --compressed -A 'Mozilla/5.0' "$1" -o "$2" || rm -f "$2"; }
kho() { T=$(mktemp -d); git clone -q ${SHA:+-n} https://github.com/thaofptwifishop/fptwifishop-modules "$T/r" || { echo "khong tai duoc repo"; exit 1; }; [ -z "$SHA" ] || git -C "$T/r" checkout -q "$SHA"; }
lenh=$1; shift
case "$lenh" in
xem)
  T=$(mktemp -d); lay tools/gon.py "$T/gon.py"
  curl -sf -m 30 "$S/${1#/}" -o "$T/trang.html" || { echo "khong mo duoc $S/${1#/}"; exit 1; }
  python3 -B "$T/gon.py" "$T/trang.html" "${@:2}"; rm -rf "$T" ;;
cu)
  T=$(mktemp -d); lay tools/gon.py "$T/gon.py"; lay tools/bai-cu.py "$T/bai-cu.py"
  lay data/trang.json "$T/trang.json"; lay data/chung.json "$T/chung.json"; lay tin-tuc/danh-sach.json "$T/danh-sach.json"
  mkdir -p tam; python3 -B "$T/bai-cu.py" "$T" tam/bai-cu.tsv "${1:-15}"; rm -rf "$T" ;;
top)
  T=$(mktemp -d); lay tools/dan-y.py "$T/dan-y.py"; i=0; U=()
  for u in "$@"; do i=$((i+1)); case "$u" in http://*|https://*) ;; *) u="$S/${u#/}" ;; esac; U+=("$u"); tai1 "$u" "$T/$i.html" & done; wait
  i=0; for u in "${U[@]}"; do i=$((i+1))
    if [ -s "$T/$i.html" ]; then python3 -I -B "$T/dan-y.py" "$T/$i.html" "${u%%\?*}"; else echo "=== $u: khong mo duoc -> firecrawl_scrape"; fi
  done; rm -rf "$T" ;;
so)
  K=; T=$(mktemp -d); lay tools/dan-y.py "$T/dan-y.py"; lay tools/so-top.py "$T/so-top.py"; s=${1#/}; shift; i=0; A=()
  if [ -n "$SHA" ]; then
    curl -sf -m 60 "$G/$SHA/tin-tuc/bai/$s.html" -o "$T/minh.html" || { K=$T; kho; cat "$T/r/modules/$s/"*_copN.html > "$K/minh.html" 2>/dev/null || { echo "khong co bai hay ladypage $s o $SHA"; exit 1; }; rm -rf "$T"; T=$K; }
  else curl -sfL -m 30 "$S/$s" -o "$T/minh.html" || { echo "khong mo duoc $S/$s"; exit 1; }; fi
  for u in "$@"; do i=$((i+1)); tai1 "$u" "$T/$i.html" & done; wait
  i=0; for u in "$@"; do i=$((i+1)); n=${u#*://}; n=${n%%/*}
    if [ -s "$T/$i.html" ]; then A+=("$n=$T/$i.html"); else echo "$u: khong mo duoc -> firecrawl_scrape"; fi
  done; python3 -B "$T/so-top.py" "$T/minh.html" "${A[@]}"
  # the compared draft is the one that gets published: keep it on the Mac now (saves the "luu" step)
  if [ -n "$SHA" ] && [ -z "$K" ]; then cp "$T/minh.html" "$s.html.moi" && mv -f "$s.html.moi" "$s.html" && echo "da luu $s.html vao thu muc nay" || echo "CHUA LUU $s.html"; fi; rm -rf "$T" ;;
luu)
  SHA=$1; shift; n=0
  # through a temp name: macOS refuses to write into an old file that iCloud has moved off the disk ("Resource deadlock avoided")
  for s in "$@"; do
    if curl -sf -m 60 "$G/$SHA/tin-tuc/bai/$s.html" -o "$s.html.moi" && [ -s "$s.html.moi" ] && mv -f "$s.html.moi" "$s.html"; then n=$((n+1)); else echo "CHUA LUU $s.html"; fi
  done; echo "da luu $n/$# bai" ;;
tai)
  mkdir -p tam; curl -sf -m 30 "$S/${1#/}" -o "tam/${1#/}.html" && echo "tam/${1#/}.html" || echo "khong mo duoc" ;;
gia)
  mkdir -p tam
  for x in bang-gia-fpt:bgf lap-dat-fpt-play:lfp lap-mang-fpt:lmf; do curl -sf -m 60 "$S/${x%:*}?t=$RANDOM" -o "tam/${x#*:}.html" || { echo "khong mo duoc $S/${x%:*}"; exit 1; }; done
  P=$PWD/tam; kho; (cd "$T/r" && python3 -B tools/dong-bo-tat-ca.py --xem --nguon "$P/bgf.html" --play "$P/lfp.html" --lmf "$P/lmf.html"); rm -rf "$T" ;;
soi)
  T=$(mktemp -d); for f in soi-gia.js quet-gia.js quet-triple.js quet-gia-bo-qua.json; do lay "tools/$f" "$T/$f"; done
  node "$T/soi-gia.js" "$@"; rm -rf "$T" ;;
lech)
  kho; (cd "$T/r" && python3 -B tools/web-lech.py "$@"); rm -rf "$T" ;;
*) sed -n '2,11p' "$F" ;;
esac
