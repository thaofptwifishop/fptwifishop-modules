#!/usr/bin/env bash
# Old name, kept because notes mention it: everything is in dong-bo-trang.py now.
cd "$(dirname "$0")/.." && exec python3 tools/dong-bo-trang.py "$@"
