#!/bin/sh
# From the repository root. All commands run in the test's disposable directory.
set -eu
[ "$#" = 1 ] || { echo "usage: sessions.sh TOOL" >&2; exit 2; }
here=$(cd "$(dirname "$0")/.." && pwd)
root=$(cd "$here/../../../.." && pwd)
tool=$(realpath "$1")
vt=$root/third_party/lmx_c99_compact/vendor/libvterm
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' INT HUP TERM
mkdir -p "$tmp/src/modules" "$tmp/product" "$tmp/home"
cp "$here/sessions.lm2" "$here/../ports/vterm.lm2" "$here/tests/sessions_check.lm2" "$tmp/src/modules/"
printf '%s\n' 'SessionCheck.start\run()' > "$tmp/program.lm2"
"$tool" "$here/../../validation/native/recipe.lm2" "$tmp/src" "$tmp/program.lm2" "$tmp/product"
. "$root/tools/lmx_dev/target_row.sh"
if [ -z "${ATOMIC:-}" ] && [ -f /usr/lib/x86_64-linux-gnu/libatomic.so.1 ]; then
    ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1
fi
lmx_target "$(dirname "$tool")/lmx.build" "${ATOMIC:-}"
${CC:-tcc} $CFLAGS -std=c99 "-DNC_SSH_CLIENT=\"$tmp/fake-ssh\"" -I"$here" -I"$vt/include" -o "$tmp/product/lmx" "$tmp/product/lmx.c" "$vt/src/"*.c $LIBS
# Never consult a real SSH client, account, network, key or known_hosts file.
cat > "$tmp/fake-ssh" <<'EOF'
#!/bin/sh
set -eu
[ -t 0 ] && [ -t 1 ] && [ "$#" = 7 ] || exit 99
[ "$1" = -t ] && [ "$2" = -o ] && [ "$3" = StrictHostKeyChecking=ask ] || exit 98
[ "$4" = -p ] && [ "$5" = 2222 ] && [ "$6" = -- ] && [ "$7" = 'guest@::1' ] || exit 97
echo "Client on PTY"
IFS= read -r line
[ "$line" = ping ] || exit 96
echo "Reply in $(stty size)"
exit 17
EOF
chmod +x "$tmp/fake-ssh"
cd "$tmp/home"
printf '%s\n' 'include: fixture' > example.txt
export HOME=$PWD LC_ALL=${LMX_TEST_UTF8:-C.UTF-8} LESS= LESSHISTFILE=- LESSSECURE=1
python3 -B -c 'import subprocess, sys; sys.exit(subprocess.run(["../product/lmx"], timeout=90).returncode)'
