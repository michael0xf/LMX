#!/bin/sh
# Run the same tests on Darwin. Only the launcher needs Python and a shell.
set -eu
. "$(dirname "$0")/build_options.sh"
if [ "$#" != 1 ] || [ "$(uname -s)" != Darwin ]; then
    echo 'usage (macOS): sh mac_check.sh [--no-graphics] [--no-audio] /absolute/path/to/lmx' >&2
    exit 2
fi
here=$(cd "$(dirname "$0")" && pwd -P)
export CC=${CC:-clang} LMX_TEST_UTF8=en_US.UTF-8
# Keep test paths short enough for sockaddr_un and avoid symlink ancestors.
export TMPDIR=/private/tmp
work=$(mktemp -d "$TMPDIR/cmd.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
if ! command -v realpath >/dev/null; then
    cat > "$work/realpath" <<'SCRIPT'
#!/bin/sh
exec python3 -B -c 'from pathlib import Path; import sys; print(Path(sys.argv[1]).resolve(strict=True))' "$1"
SCRIPT
    chmod 700 "$work/realpath"
    export PATH="$work:$PATH"
fi
tool=$(realpath "$1")
uname -sm
sw_vers
"$CC" -v -x c -c /dev/null -o "$work/version.o"
cd "$here/../../../.."
sh "$here/check.sh" "$tool"
