#!/bin/sh
# Private build step for terminal-desktop.py. Run at the checkout root.
# Rebuild only the launcher, using the release target's package definitions
# and the same manifest generator as the corresponding graphical build.
set -eu
stage=$1
case $2 in
    windows-x64)  TARGET=win; triple=x86_64-windows-gnu ;;
    macos-arm64)  TARGET=mac; triple=aarch64-macos.11.0 ;;
    macos-x86_64) TARGET=mac; triple=x86_64-macos.11.0 ;;
    *) exit 2 ;;
esac
here=$PWD/docs/com.mtk.map/http/network/kit
export TARGET triple LMX_KIT_TARGET="$TARGET" LMX_KIT_VERSION="$3"
export LC_ALL=C TZ=UTC SOURCE_DATE_EPOCH=946684800
export CC="$here/release-cc.sh" LMX_KIT_CC="$stage/cc"
unset LMX_NO_AUDIO LMX_APP_DIR LMX_KIT_HOME LMX_CHECK_WINDOW
mkdir -p "$stage/client/objects"
cat > "$LMX_KIT_CC" <<'CC'
#!/bin/sh
exec zig cc -target "$triple" -Os -g0 -fno-ident "$@"
CC
chmod +x "$LMX_KIT_CC"

. tools/lmx_dev/packages.sh
packages_machine() { echo "$TARGET"; }
LMX_LIBRARIES=third_party/lmx_c99_compact/vendor
CFLAGS= LIBS= LMX_CSOURCES=
packages_write lmx-dev/libraries/crypto crypto "$stage/rows" || exit 2
packages_apply "$stage/rows" || exit 2
i=0
for file in $LMX_CSOURCES; do
    i=$((i+1))
    "$CC" -std=c99 $CFLAGS -c "$file" -o "$stage/client/objects/$i.o"
done
# No window/ in this fresh tree, so finish.sh never defines KIT_WINDOW.
sh "$here/finish.sh" "$stage/LMX" "$stage/client"
