#!/usr/bin/env bash
# Downloads every photo/video listed in assets.txt into the repo (skips files already present).
set -euo pipefail
cd "$(dirname "$0")/.."
grep -v '^#' assets.txt | while read -r dest url; do
  [ -z "${dest:-}" ] && continue
  if [ -s "$dest" ]; then echo "keep  $dest"; continue; fi
  mkdir -p "$(dirname "$dest")"
  enc=$(python3 -c 'import sys,urllib.parse as u;p=u.urlsplit(sys.argv[1]);print(u.urlunsplit((p.scheme,p.netloc,u.quote(p.path),p.query,"")))' "$url")
  curl -fsSL --retry 3 -A "Mozilla/5.0 (asset fetch)" -o "$dest" "$enc" && echo "got   $dest" || echo "FAIL  $dest <- $url"
done
