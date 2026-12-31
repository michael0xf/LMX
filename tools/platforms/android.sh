#!/usr/bin/env bash
# Build both unsigned packages from a clean snapshot without a keystore.
set -euo pipefail
cd "$(dirname "$0")/../.."
out=$(realpath -m "${1:?expected a new output directory}")
export ANDROID_HOME=${ANDROID_HOME:?set ANDROID_HOME to the Android SDK}
export ANDROID_NDK="$ANDROID_HOME/ndk/28.2.13676358"
sdkmanager="$ANDROID_HOME/cmdline-tools/latest/bin/sdkmanager"
"$sdkmanager" "ndk;28.2.13676358" "platforms;android-34" "build-tools;34.0.0"
mkdir "$out"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export RUNNER_TEMP="$work"
app=docs/com.mtk.map/lmx_commander/native/android
git archive HEAD LICENSE seed/linux tools/lmx_dev docs/com.mtk.map lmx-dev/libraries third_party/lmx_c99_compact | tar -x -C "$work"
cd "$work"
for abi in arm64-v8a x86_64; do
    bash "$app/ci-native.sh" "$abi"
done
cd "$app"
sh gradlew --no-daemon -PunsignedForCI :app:assembleFullRelease :app:assembleCompactRelease
for flavor in full compact; do
    apk="app-$flavor-release-unsigned.apk"
    cp "app/build/outputs/apk/$flavor/release/$apk" "$out/"
    unzip -tqq "$out/$apk"
done
cd "$out"
sha256sum *.apk > SHA256SUMS
