#!/usr/bin/env bash
set -euo pipefail
export JAVA_HOME="$JAVA_HOME_17_X64"
export PATH="$JAVA_HOME/bin:$ANDROID_HOME/platform-tools:$ANDROID_HOME/cmdline-tools/latest/bin:$PATH"
image='system-images;android-34;default;x86_64'
test -c /dev/kvm
if [[ ! -w /dev/kvm ]]; then sudo chown "$(id -u)" /dev/kvm; fi
sdkmanager 'platform-tools' emulator "$image"
name=lmx_abi_$GITHUB_RUN_ID
export ANDROID_AVD_HOME="$RUNNER_TEMP/avd"
mkdir -p "$ANDROID_AVD_HOME"
echo no | avdmanager create avd --name "$name" --package "$image" --device pixel_2
if [[ ! -s "$ANDROID_AVD_HOME/$name.ini" ]]; then
  ini=$(find "$HOME" "$RUNNER_TEMP" -name "$name.ini" -print -quit)
  test -s "$ini"
  export ANDROID_AVD_HOME="$(dirname "$ini")"
fi
"$ANDROID_HOME/emulator/emulator" -list-avds | grep -Fx "$name"
adb start-server
"$ANDROID_HOME/emulator/emulator" -avd "$name" -port 5582 -accel on -gpu swiftshader \
  -no-window -no-snapshot -no-audio -no-boot-anim -no-metrics -camera-back none \
  -camera-front none -cores 2 -memory 2048 > "$RUNNER_TEMP/emulator.log" 2>&1 &
pid=$!
trap 'kill "$pid" || true' EXIT
for _ in {1..90}; do
  kill -0 "$pid" || break
  if timeout 5 adb -s emulator-5582 shell getprop sys.boot_completed | tr -d '\r' | grep -Fx 1; then
    if (( $# > 0 )); then
      ANDROID_SERIAL=emulator-5582 "$@"
      exit 0
    fi
    work=/data/local/tmp/lmx-abi
    adb -s emulator-5582 shell mkdir -p "$work"
    adb -s emulator-5582 push ./pnetcdf-check ./lmx ./lmx.lmx ./*.so ./sample.zip ./invalid.zip "$work/"
    timeout 90 adb -s emulator-5582 shell "cd $work && chmod +x lmx && LD_LIBRARY_PATH=$work ./lmx"
    echo 'Five Android L2 checks passed.'
    timeout 90 adb -s emulator-5582 shell "cd $work && chmod +x pnetcdf-check && LD_LIBRARY_PATH=$work ./pnetcdf-check"
    exit 0
  fi
  sleep 3
done
tail -50 "$RUNNER_TEMP/emulator.log"
exit 1
