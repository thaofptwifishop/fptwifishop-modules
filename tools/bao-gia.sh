#!/usr/bin/env bash
# Rebuild /bao-gia-internet-fpt quote maker after a price change. Called by dong-bo-geo.sh (after gia-chung.sh pins data/phuong.sha).
set -e
cd "$(dirname "$0")/.."
python3 tools/build-bao-gia.py >/dev/null
if [ -z "$(git status --porcelain modules/bao-gia-internet-fpt)" ]; then echo "OK: /bao-gia-internet-fpt khong doi"; exit 0; fi
git add modules/bao-gia-internet-fpt
git commit -q -m "/bao-gia-internet-fpt: dong bo gia"
git -c push.negotiate=true push -q origin HEAD:main
echo "CAN DAN LAI /bao-gia-internet-fpt: mo EditViewLight?url=bao-gia-internet-fpt, nap light-tools theo SHA roi:"
echo "  await __dang(['modules/bao-gia-internet-fpt/tao-bao-gia_copN.html'], '$(git rev-parse HEAD)')"
