#!/usr/bin/env bash
# Experimental native SDK + static Compact for riscv64-linux-musl on x86-64 Linux.
set -euo pipefail
export LC_ALL=C
ulimit -s 65536
here=$(cd "$(dirname "$0")" && pwd -P)
out=$(realpath -m "${1:?usage: build.sh OUTPUT_DIRECTORY}")
[[ ! -e "$out/LMX-Embedded" ]] || { echo "Output already exists" >&2; exit 2; }
source "$here/prepare.sh"

# Use a real musl loader for QEMU. Zig provides a link-time stub only.
if [[ -z ${MUSL_RV_APK:-} ]]; then
    MUSL_RV_APK=$work/musl.apk
    curl -fsSL --retry 3 'https://dl-cdn.alpinelinux.org/alpine/v3.22/main/riscv64/musl-1.2.5-r14.apk' -o "$MUSL_RV_APK"
fi
echo "90e2f99a641ceabcd5da7acf47c59071f98df4e6e781df772ba3caa758e42276  $MUSL_RV_APK" | sha256sum -c -
mkdir "$work/lib"
tar xOzf "$MUSL_RV_APK" lib/ld-musl-riscv64.so.1 > "$work/lib/ld-musl-riscv64.so.1"
chmod +x "$work/lib/ld-musl-riscv64.so.1"

cat > "$work/cc" <<'CC'
#!/usr/bin/env bash
# Prevent the checker from depending on the build directory's absolute path.
for flag; do
    if [[ $flag == -shared ]]; then set -- -Wl,-soname,liblmx.so "$@"; break; fi
done
exec "$RV_CC" -O1 "$@"
CC
chmod +x "$work/cc"
TARGET=linux CC="$work/cc" sh lmx-dev/libraries/install/build.sh "$TOOL" "$work/sdk" sdk
bash dev/k3-work/astra-web/port-checks/compact.sh rv64 "$work/compact"
source "$here/package.sh"
