#!/usr/bin/env bash
# Shared price table (module cop59, page internet-wifi-ca-nhan). Called by dong-bo-geo.sh after every price change.
set -e
cd "$(dirname "$0")/.."
python3 templates/gia-chung/build.py --phuong >/dev/null
if [ -n "$(git status --porcelain data/phuong)" ]; then
  git add data/phuong
  git commit -q -m "data/phuong: cap nhat phuong theo nhom gia"
  git rev-parse HEAD > data/phuong.sha
fi
python3 templates/gia-chung/build.py >/dev/null
if [ -z "$(git status --porcelain modules/gia-chung data/phuong.sha)" ]; then
  echo "OK: bang gia chung khong doi"
  exit 0
fi
git add modules/gia-chung data/phuong.sha
git commit -q -m "Bang gia chung: dong bo gia"
git -c push.negotiate=true push -q origin HEAD:main
echo "CAN DAN LAI bang gia chung (4 trang cung doi): mo EditViewLight?url=internet-wifi-ca-nhan, nap light-tools theo SHA roi:"
echo "  await __dang([['modules/gia-chung/bang-gia_copN.html','cop59']], '$(git rev-parse HEAD)')"
