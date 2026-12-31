# Sourced by build.sh and terminal.sh. All generated files stay in a private work tree.
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
QEMU_RV=$(command -v "${QEMU_RV:-qemu-riscv64}" || :)
export QEMU_RV
[[ -x $QEMU_RV ]] || { echo 'Install qemu-user' >&2; exit 2; }

if [[ -z ${ZIG_RV:-} ]]; then
    curl -fsSL --retry 3 'https://files.pythonhosted.org/packages/db/81/f9f5c7fd68d80b8edff2a641a1c95ac4125356387d298374227040b8e1e8/ziglang-0.15.2-py3-none-manylinux_2_12_x86_64.manylinux2010_x86_64.musllinux_1_1_x86_64.whl' -o "$work/zig.zip"
    echo "806316453d1ede7174ed3fefb8e5348154629089c3bb5fe812dfd0e172fac130  $work/zig.zip" | sha256sum -c -
    unzip -q "$work/zig.zip" -d "$work/zig"
    ZIG_RV=$work/zig/ziglang/zig
    chmod +x "$ZIG_RV"
fi
export ZIG_RV
[[ $("$ZIG_RV" version) == 0.15.2 ]]
mkdir "$work/root" "$work/tool"
# Keep generated objects out of the source tree.
cd "$here/../../.."
cp -a --parents LICENSE seed/linux tools/lmx_dev lmx-dev/libraries third_party/{lmx_c99_compact,sljit} \
    docs/com.mtk.map html/c-api dev/k3-work/astra-web/port-checks "$work/root"
cd "$work/root"
export TOOL=$work/tool/lmx HOSTCC=gcc
cp seed/linux/lmx.{build,c,lmx} "$work/tool/"
gcc -std=c99 -D_GNU_SOURCE -pthread "$TOOL.c" -o "$TOOL" -latomic -lm
export RV_CC=$PWD/dev/k3-work/astra-web/port-checks/rv64-cc.sh
chmod +x "$RV_CC"
