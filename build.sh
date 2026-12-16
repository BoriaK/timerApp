#!/usr/bin/env bash
# Run from WSL: tests -> APK build -> install on a connected phone (if any).
set -e
cd "$(dirname "$0")"

.venv/bin/python -m pytest -q
buildozer android debug

ADB="$HOME/.buildozer/android/platform/android-sdk/platform-tools/adb"
APK=$(ls -t bin/*.apk | head -1)
echo "Built: $APK"

if "$ADB" devices | awk 'NR>1 && $2=="device"' | grep -q .; then
    "$ADB" install -r "$APK"
else
    echo "No phone connected to adb; copy the APK manually or connect with: adb connect <ip>:<port>"
fi
