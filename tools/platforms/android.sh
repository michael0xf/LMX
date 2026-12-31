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
app=docs/com.mtk.map/lmx_commander/native/android
git archive HEAD LICENSE seed/linux tools/lmx_dev tools/embedded tools/platforms html/c-api third_party/sljit docs/com.mtk.map lmx-dev/libraries third_party/lmx_c99_compact | tar -x -C "$work"
cd "$work"
for abi in arm64-v8a x86_64; do
    mkdir "$work/$abi"
    RUNNER_TEMP="$work/$abi" bash "$app/ci-native.sh" "$abi"
    cp "$work/$abi/cli/dist/"*.zip "$out/"
done
cd "$app"
sh gradlew --no-daemon -PunsignedForCI :app:assembleFullRelease :app:assembleCompactRelease
for flavor in full compact; do
    apk="app-$flavor-release-unsigned.apk"
    cp "app/build/outputs/apk/$flavor/release/$apk" "$out/"
    unzip -tqq "$out/$apk"
done
cd "$out"
for zip in LMX-Compact-Terminal-*.zip; do
    unzip -tqq "$zip"
    case $zip in
        *-arm64.zip) abi=arm64-v8a ;;
        *-x86_64.zip) abi=x86_64 ;;
        *) exit 2 ;;
    esac
    unzip -p app-compact-release-unsigned.apk "lib/$abi/liblmx.so" > "$work/packaged.so"
    unzip -p "$zip" LMX/liblmx.so | cmp - "$work/packaged.so"
done
sha256sum *.apk *.zip > SHA256SUMS
