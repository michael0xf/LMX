#!/bin/sh
# unpack-ndk.sh (haiku, 28 Dec 2026; opus: the trial build of the kernel for Android arm64, step 1. The author allows installing what the work needs).
# The NDK r30 LTS for Linux x86_64 from Google's repository (dl.google.com, file android-ndk-r30-linux.zip, 738633529 bytes). Its SHA-1 is compared with
# the one on developer.android.com/ndk/downloads (5107f898313790e449e87eee2183d9a20602dee9) before anything is unpacked.
# Unpacked to /home/mtk/.local/opt/android-ndk. Heavy: it runs through the WSL room (tools/lmx_dev/room_wsl_q.sh) only.
Z=/home/mtk/.local/opt/android-ndk-dl/android-ndk-r30-linux.zip
WANT=5107f898313790e449e87eee2183d9a20602dee9
test -f "$Z" || { echo "no archive $Z"; exit 2; }
GOT=$(sha1sum "$Z" | cut -d' ' -f1)
[ "$GOT" = "$WANT" ] || { echo "SHA-1 differs from the page: got $GOT"; exit 2; }
echo "sha1 ok: $GOT"
cd /home/mtk/.local/opt || exit 2
test -e android-ndk && { echo "android-ndk already exists; not touched"; exit 2; }
test -e android-ndk-r30 && { echo "android-ndk-r30 already exists; not touched"; exit 2; }
unzip -q "$Z" || { echo "unzip failed"; exit 2; }
mv android-ndk-r30 android-ndk || { echo "rename failed"; exit 2; }
echo "unpacked: $(du -sh android-ndk | cut -f1) in /home/mtk/.local/opt/android-ndk"
ls android-ndk | head -n 20
ls android-ndk/toolchains/llvm/prebuilt/linux-x86_64/bin 2>/dev/null | grep -c 'aarch64-linux-android21-clang$'
echo "unpack done $(date '+%H:%M:%S')"
