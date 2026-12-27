#!/bin/bash
# Create a release only from a fresh model-free preview build.
set -euo pipefail
cd "$(dirname "$0")/../.."
image=Vartha-macOS-arm64.dmg
test ! -e "dist/$image" || { echo "Move the existing preview DMG before rebuilding." >&2; exit 1; }
mkdir -p .cache
python3 tools/mac/build.py --preview
app="dist/Vartha Preview.app"
stage="$(mktemp -d "$PWD/.cache/preview-volume.XXXXXXXX")"
trap 'rm -rf -- "$stage"' EXIT
ditto --noextattr --noqtn "$app" "$stage/Vartha Preview.app"
codesign --verify --strict "$stage/Vartha Preview.app"
ln -s /Applications "$stage/Applications"
cp tools/mac/install-preview.txt "$stage/Install Vartha.txt"
cp LICENSE "$stage/LICENSE.txt"
# A preview contains only the app, Vartha source, setup manifest and instructions.
if find "$stage" -type f ! \( -name Vartha -o -name '*.plist' -o -name '*.icns' \
    -o -name CodeResources -o -name '*.py' -o -name setup.sh -o -name downloads.json \
    -o -name LICENSE.txt -o -name 'Install Vartha.txt' \) -print | grep -q .; then
    echo "Unexpected release contents" >&2
    exit 1
fi
hdiutil create -volname "Vartha Preview" -srcfolder "$stage" -fs HFS+ -format ULFO "dist/$image"
cd dist
hdiutil verify "$image"
shasum -a 256 "$image" > "$image.sha256"
shasum -a 256 -c "$image.sha256"
