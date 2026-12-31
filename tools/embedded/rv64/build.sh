#!/usr/bin/env bash
# Experimental native SDK + static Compact for riscv64-linux-musl on x86-64 Linux.
set -euo pipefail
export LC_ALL=C
ulimit -s 65536
here=$(cd "$(dirname "$0")" && pwd -P)
out=$(realpath -m "${1:?usage: build.sh OUTPUT_DIRECTORY}")
[[ ! -e "$out/LMX-Embedded" ]] || { echo "Output already exists" >&2; exit 2; }
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export QEMU_RV=$(command -v "${QEMU_RV:-qemu-riscv64}")
[[ -x $QEMU_RV ]] || { echo 'Install qemu-user' >&2; exit 2; }

# Zig's cross libc is for linking. Use a real musl loader for the QEMU tests only.
if [[ -z ${ZIG_RV:-} ]]; then
    curl -fsSL --retry 3 'https://files.pythonhosted.org/packages/db/81/f9f5c7fd68d80b8edff2a641a1c95ac4125356387d298374227040b8e1e8/ziglang-0.15.2-py3-none-manylinux_2_12_x86_64.manylinux2010_x86_64.musllinux_1_1_x86_64.whl' -o "$work/zig.zip"
    echo "806316453d1ede7174ed3fefb8e5348154629089c3bb5fe812dfd0e172fac130  $work/zig.zip" | sha256sum -c -
    unzip -q "$work/zig.zip" -d "$work/zig"
    ZIG_RV=$work/zig/ziglang/zig
    chmod +x "$ZIG_RV"
fi
export ZIG_RV
[[ $("$ZIG_RV" version) == 0.15.2 ]]
if [[ -z ${MUSL_RV_APK:-} ]]; then
    MUSL_RV_APK=$work/musl.apk
    curl -fsSL --retry 3 'https://dl-cdn.alpinelinux.org/alpine/v3.22/main/riscv64/musl-1.2.5-r14.apk' -o "$MUSL_RV_APK"
fi
echo "90e2f99a641ceabcd5da7acf47c59071f98df4e6e781df772ba3caa758e42276  $MUSL_RV_APK" | sha256sum -c -
mkdir "$work/lib" "$work/root" "$work/tool"
tar xOzf "$MUSL_RV_APK" lib/ld-musl-riscv64.so.1 > "$work/lib/ld-musl-riscv64.so.1"
chmod +x "$work/lib/ld-musl-riscv64.so.1"

# Isolate the target override from production builds and from the working tree.
cd "$here/../../.."
cp -a --parents LICENSE seed/linux tools/lmx_dev lmx-dev/libraries third_party/{lmx_c99_compact,sljit} \
    docs/com.mtk.map html/c-api dev/k3-work/astra-web/port-checks "$work/root"
cd "$work/root"
header=lmx-dev/libraries/install/port_install_files.h
if ! grep -q '^#define LI_CPU "riscv64"$' "$header"; then
    sed -i '/^#define LI_CPU "x86_64"$/a #elif defined(__riscv) \&\& __riscv_xlen == 64\n#define LI_CPU "riscv64"' "$header"
fi
export TOOL=$work/tool/lmx HOSTCC=gcc
cp seed/linux/lmx.{build,c,lmx} "$work/tool/"
gcc -std=c99 -D_GNU_SOURCE -pthread "$TOOL.c" -o "$TOOL" -latomic -lm
export RV_CC=$PWD/dev/k3-work/astra-web/port-checks/rv64-cc.sh
cat > "$work/cc" <<'CC'
#!/usr/bin/env bash
# Prevent the checker from depending on the build directory's absolute path.
for flag; do
    if [[ $flag == -shared ]]; then set -- -Wl,-soname,liblmx.so "$@"; break; fi
done
exec "$RV_CC" -O1 "$@"
CC
chmod +x "$work/cc" "$RV_CC"
TARGET=linux CC="$work/cc" sh lmx-dev/libraries/install/build.sh "$TOOL" "$work/sdk" sdk
bash dev/k3-work/astra-web/port-checks/compact.sh rv64 "$work/compact"
source "$here/package.sh"
