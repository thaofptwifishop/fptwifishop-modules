#!/usr/bin/env bash
# Buoc bat buoc sau MOI lan doi gia / doi nhom phuong bat ky tinh nao:
# lam lai data/geo-vn.json (gia theo vi tri khach Ads ngoai TP.HCM) + module cop1098 /lap-mang-fpt, commit, push, in lenh dan.
#   bash tools/dong-bo-geo.sh
set -e
cd "$(dirname "$0")/.."
git config user.name >/dev/null || export GIT_AUTHOR_NAME=Claude GIT_AUTHOR_EMAIL=noreply@anthropic.com GIT_COMMITTER_NAME=Claude GIT_COMMITTER_EMAIL=noreply@anthropic.com
TRAILER=$(printf "\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>")
bash tools/gia-chung.sh
bash tools/dang-ky-online.sh
bash tools/bao-gia.sh
python3 tools/build-geo-vn.py
python3 templates/tinh/build_wifi7.py data/tinh-ho-chi-minh.json --lmf >/dev/null
W7=$(git status --porcelain modules/lap-mang-fpt/wifi7_copN.html)
if git diff --quiet -- data/geo-vn.json && [ -z "$(git status --porcelain data/geo-vn.json)" ]; then
  python3 tools/build-lmf-geo.py >/dev/null
  if [ -z "$W7" ] && git diff --quiet -- modules/lap-mang-fpt/gia-theo-phuong_copN.html; then
    echo "OK: geo-vn.json va cop1098 khong doi -> khong can dan lai /lap-mang-fpt"
    exit 0
  fi
else
  git add data/geo-vn.json
  git commit -q -m "geo-vn.json: cap nhat theo gia moi$TRAILER"
  python3 tools/build-lmf-geo.py
fi
git add modules/lap-mang-fpt/gia-theo-phuong_copN.html modules/lap-mang-fpt/wifi7_copN.html
git commit -q -m "/lap-mang-fpt cop1098: dong bo gia theo vi tri$TRAILER"
git -c push.negotiate=true push origin HEAD:main
SHA=$(git rev-parse HEAD)
echo "CAN DAN LAI /lap-mang-fpt: mo EditViewLight?url=lap-mang-fpt, nap light-tools theo SHA roi:"
echo "  await __dang([['modules/lap-mang-fpt/gia-theo-phuong_copN.html','cop1098']], '$SHA')"
if [ -n "$W7" ]; then echo "  tai lai trinh sua roi: await __dang([['modules/lap-mang-fpt/wifi7_copN.html','cop1161']], '$SHA')"; fi
