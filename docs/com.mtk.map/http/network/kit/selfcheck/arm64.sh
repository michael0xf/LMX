#!/bin/sh
# Exercise the released ARM binaries on Linux, including on builders where
# QEMU can run a file but the OS cannot dispatch its children through binfmt.
set -eu
[ "$#" = 1 ] || { echo 'Usage: sh selfcheck/arm64.sh UNPACKED_KIT' >&2; exit 2; }
kit=$(cd "$1" && pwd -P)
emu=$(command -v "${QEMU_AARCH64:-qemu-aarch64}") || { echo 'Set QEMU_AARCH64 to qemu-aarch64.' >&2; exit 2; }
emu=$(cd "$(dirname "$emu")" && pwd -P)/$(basename "$emu")
export LC_ALL=C
for program in mix terminal/lmx_commander pair/mix-pair tree/lmx client/lmx check/lmx; do
    readelf -h "$kit/$program" | grep -Eq 'Machine:[[:space:]]+AArch64$' ||
        { echo "Expected AArch64 ELF: $program" >&2; exit 2; }
done
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' INT TERM HUP
work=$(cd "$work" && pwd -P)
mkdir "$work/home"
export HOME="$work/home" TERM=dumb
unset LMX_CHECK_WINDOW LMX_CHECK_KIT LMX_KIT_HOME
if PATH= "$emu" "$kit/mix" check >"$work/result" 2>&1; then
    cat "$work/result"
    exit 0
else
    code=$?
fi
cat "$work/result"
# Never fall back after a failed file check or an application failure.
[ "$code" = 2 ] &&
    grep -Fxq 'OK: program files, graphs and libraries' "$work/result" &&
    grep -Fxq 'Mix: Cannot start application. Check the kit and execute permissions.' "$work/result" ||
    exit "$code"

# The real launcher above checked the unmodified kit. Run each target program
# through the emulator by absolute name, preserving its own directory and
# graph. A private copy of mix dispatches children via these tiny scripts.
echo 'Testing ARM64 children with explicit QEMU dispatch.'
mkdir "$work/terminal" "$work/pair" "$work/tree" "$work/client"
ln -s "$emu" "$work/qemu"
ln -s "$kit" "$work/kit"
cp "$kit/mix" "$work/mix.arm64"
cat > "$work/mix" <<'RUN'
#!/bin/sh
base=${0%/*}
exec "$base/qemu" "$base/mix.arm64" "$@"
RUN
chmod 755 "$work/mix"
for program in terminal/lmx_commander pair/mix-pair tree/lmx client/lmx; do
    cat > "$work/$program" <<'RUN'
#!/bin/sh
base=${0%/*/*}
exec "$base/qemu" "$base/kit/${0#"$base"/}" "$@"
RUN
    chmod 755 "$work/$program"
done
PATH= LMX_CHECK_KIT="$work" "$emu" "$kit/check/lmx"
