#!/usr/bin/env bash
# Only a fresh GitHub-hosted AVD is allowed. No release key or APK is published.
set -euo pipefail
[[ ${GITHUB_ACTIONS:-} == true && ${RUNNER_ENVIRONMENT:-} == github-hosted &&
   ${GITHUB_RUN_ID:-} =~ ^[0-9]+$ && ${RUNNER_OS:-} == Linux ]] || exit 2
cd "$(dirname "$0")"
export JAVA_HOME="$JAVA_HOME_17_X64"
tools=$ANDROID_HOME/build-tools/35.0.0
jar=$ANDROID_HOME/platforms/android-34/android.jar
image='system-images;android-34;default;x86_64'
export PATH="$JAVA_HOME/bin:$ANDROID_HOME/platform-tools:$ANDROID_HOME/cmdline-tools/latest/bin:$PATH"
full=$RUNNER_TEMP/unsigned/full.apk
compact=$RUNNER_TEMP/unsigned/compact.apk
private=$(mktemp -d "$RUNNER_TEMP/touch.XXXXXXXX")
cleanup() {
    if [[ -n ${pid:-} ]]; then
        kill "$pid" 2>/dev/null || true
        wait "$pid" 2>/dev/null || true
    fi
    rm -rf -- "$private"
}
trap cleanup EXIT
[[ -c /dev/kvm ]] || { echo 'The Android touch test requires KVM.' >&2; exit 1; }
if [[ ! -w /dev/kvm ]]; then sudo chown "$(id -u)" /dev/kvm; fi
sdkmanager 'platform-tools' 'platforms;android-34' 'build-tools;35.0.0' emulator "$image"
check_commander() {
    "$tools/aapt" dump badging "$1" > "$private/badging"
    grep -F "package: name='$2'" "$private/badging" >> "$EVIDENCE/package.txt"
    grep -F "launchable-activity: name='com.mtk.lmx.commander.LmxCommanderActivity'" "$private/badging"
    for entry in assets/lmx.lmx lib/x86_64/{libmain,libSDL3,libnc_image,libc++_shared}.so; do
        unzip -Z1 "$1" | grep -Fx "$entry"
    done
}
check_commander "$full" com.mtk.lmx.commander
"$tools/aapt" dump badging "$compact" > "$private/compact.info"
if grep -Eq "^package: name='com.mtk.lmx.compact' versionCode='([1-9]|1[0-7])'" "$private/compact.info"; then
    # Older manual reruns include the module loader in this slot.
    grep -F "launchable-activity: name='com.mtk.lmx.compact.LmxCompactActivity'" "$private/compact.info"
    echo "Legacy Compact loader, skipping Commander panels" | tee -a "$EVIDENCE/package.txt"
    compact=
else
    check_commander "$compact" com.mtk.lmx.commander.compact
fi

# A small test-only instrumentation can populate files/data in a release
# build without run-as, changing the program, or accessing shared storage.
mkdir "$private/classes" "$private/dex"
javac -source 8 -target 8 -classpath "$jar" -d "$private/classes" Seed.java
"$tools/d8" --min-api 30 --lib "$jar" --output "$private/dex" "$private/classes/lmx/touch/Seed.class"
"$tools/aapt2" link --manifest AndroidManifest.xml -I "$jar" -o "$private/seed-raw.apk"
zip -qj "$private/seed-raw.apk" "$private/dex/classes.dex"
"$tools/zipalign" -f 4 "$private/seed-raw.apk" "$private/seed.apk"

# One disposable signer for the local installations.
keytool -genkeypair -keystore "$private/test.p12" -alias touch -dname CN=Emulator \
    -keyalg RSA -keysize 2048 -validity 1 -storepass android -keypass android
sign() {
    "$tools/apksigner" sign --ks "$private/test.p12" --ks-pass pass:android \
        --v4-signing-enabled false --out "$2" "$1"
    "$tools/apksigner" verify "$2"
}
sign "$full" "$private/commander.apk"
if [[ -n "$compact" ]]; then sign "$compact" "$private/compact.apk"; fi
sign "$private/seed.apk" "$private/fixture.apk"
rm "$private/test.p12"

export ANDROID_AVD_HOME=$private/avd
mkdir "$ANDROID_AVD_HOME"
name=lmx_touch_$GITHUB_RUN_ID
serial=emulator-5582
adb start-server
if adb devices | grep -F "$serial"; then echo 'Emulator port in use' >&2; exit 1; fi
echo no | avdmanager create avd --name "$name" --package "$image" --device pixel_2
"$ANDROID_HOME/emulator/emulator" -avd "$name" -port 5582 -accel on -gpu swiftshader \
    -no-window -no-snapshot -no-audio -no-boot-anim -no-metrics -camera-back none \
    -camera-front none -cores 2 -memory 2048 > "$private/emulator.log" 2>&1 &
pid=$!
ready=0
for _ in {1..90}; do
    kill -0 "$pid" 2>/dev/null || break
    if timeout 5 adb -s "$serial" shell getprop sys.boot_completed 2>/dev/null | tr -d '\r' | grep -Fx 1; then
        ready=1
        break
    fi
    sleep 3
done
if [[ $ready != 1 ]]; then tail -50 "$private/emulator.log" >&2; exit 1; fi
python3 touch.py "$private"
