#!/bin/bash
# Tin tuc fptwifishop.vn - chay tren Mac, trong thu muc "viet bai tin tuc":
#   bash bai.sh xem <slug> [dan-y | 10-30 | "chu can tim"]   doc bai dang chay tren web, dang chu gon
#   bash bai.sh cu [so bai]                                 cham diem bai cu, in bai nen viet lai truoc (chi tiet: tam/bai-cu.tsv)
#   bash bai.sh luu <sha> <slug> [slug...]                   luu HTML bai da lam tu GitHub ve thu muc nay
#   bash bai.sh tai <slug>                                   tai trang vao tam/<slug>.html (de bai.py nhap)
cd "$(dirname "$0")" || exit 1
S=https://fptwifishop.vn
G=https://raw.githubusercontent.com/thaofptwifishop/fptwifishop-modules
lay() { curl -sf -m 60 "$G/${SHA:-main}/$1" -o "$2" || { echo "khong tai duoc $1"; exit 1; }; }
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
luu)
  SHA=$1; shift
  for s in "$@"; do lay "tin-tuc/bai/$s.html" "$s.html"; echo "da luu $s.html"; done ;;
tai)
  mkdir -p tam; curl -sf -m 30 "$S/${1#/}" -o "tam/${1#/}.html" && echo "tam/${1#/}.html" || echo "khong mo duoc" ;;
*) sed -n '2,6p' "$(basename "$0")" ;;
esac
