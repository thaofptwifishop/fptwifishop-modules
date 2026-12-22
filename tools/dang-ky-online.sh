#!/usr/bin/env bash
# Rebuild /dang-ky-online calculator after a price change. Called by dong-bo-geo.sh (after gia-chung.sh pins data/phuong.sha).
set -e
cd "$(dirname "$0")/.."
python3 tools/build-dang-ky-online.py >/dev/null
if [ -z "$(git status --porcelain modules/dang-ky-online)" ]; then echo "OK: /dang-ky-online khong doi"; exit 0; fi
git add modules/dang-ky-online
git commit -q -m "/dang-ky-online: dong bo gia"
git -c push.negotiate=true push -q origin HEAD:main
echo "CAN DAN LAI /dang-ky-online: mo EditViewLight?url=dang-ky-online, nap light-tools theo SHA roi:"
echo "  await __dang(['modules/dang-ky-online/tinh-chi-phi_copN.html'], '$(git rev-parse HEAD)')"
