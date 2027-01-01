#!/usr/bin/env bash
# Builds Bonk Scan for a phone and, with a device name, installs it there.
#
#   TEAM=ABC ./build.sh                 build only
#   TEAM=ABC ./build.sh "My iPhone"     build and install; recordings on the phone stay
#
# The twin that the app shows after a scan (web/) comes from the archived Bonk repository, at a fixed commit.
# TEAM is the Apple developer team that signs the app. BONK=folder uses a checkout that you have.
set -euo pipefail
cd "$(dirname "$0")"
COMMIT=526bcfdfc7e70bf532f5834e24866acfcfbc0f93
BONK=${BONK:-build/bonk}
if [ ! -d "$BONK" ]; then
  git clone -q https://github.com/amiriteorg/bonk "$BONK"
  git -C "$BONK" checkout -q "$COMMIT"
fi
[ -f "$BONK/web/pkg/bonk_web_bg.wasm" ] || "$BONK/scripts/build-web.sh"
rsync -a --delete --exclude install --exclude local "$BONK/web/" web/
xcodegen --quiet
xcodebuild -quiet -project BonkScan.xcodeproj -scheme BonkScan -configuration Release \
  -destination 'generic/platform=iOS' -derivedDataPath build/xcode -allowProvisioningUpdates \
  DEVELOPMENT_TEAM="${TEAM:?set TEAM to your Apple developer team}" build
APP=build/xcode/Build/Products/Release-iphoneos/BonkScan.app
echo "built $APP"
[ $# -eq 0 ] || xcrun devicectl device install app --device "$1" "$APP"
