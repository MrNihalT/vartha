#!/bin/bash
# Bootstrap only after an explicit click in Vartha Preview.
set -euo pipefail
umask 077
export PATH=/usr/bin:/bin
here="$(cd "$(dirname "$0")" && pwd)"
root="${1:?Missing installation directory}"
manifest="$here/downloads.json"
mkdir -p "$root"
stage="$(mktemp -d "$root/.setup.XXXXXXXX")"
trap 'rm -rf -- "$stage"' EXIT
echo "Preparing the Mac runtime…"
url="$(plutil -extract runtime.url raw -o - "$manifest")"
sha="$(plutil -extract runtime.sha256 raw -o - "$manifest")"
curl -q --fail --silent --location --proto '=https' --proto-redir '=https' --retry 3 \
     --connect-timeout 25 --speed-limit 1024 --speed-time 90 -o "$stage/runtime.tar.gz" "$url"
cd "$stage"
printf '%s  runtime.tar.gz\n' "$sha" | shasum -a 256 -c - >/dev/null
tar -xzf runtime.tar.gz
exec_python="$stage/python/bin/python3.12"
"$exec_python" -IBu "$here/setup_models.py" "$root" "$stage"
