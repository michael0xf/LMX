# sh both.sh <tool: .../lmx> <programs...>: both roads on macOS
cd /Users/mtk0xf/nyahska_planet/git/LMX || exit 2
tool=$1; shift
shims=$(mktemp -d) || exit 2
T=$HOME/.local/opt/lmx-tcc-mac
printf '#!/bin/bash\nargs=()\nfor a in "$@"; do case "$a" in -latomic|-ldl|-lrt) ;; *) args+=("$a") ;; esac; done\nexec %s -B%s -DMAC_OS_X_VERSION_MIN_REQUIRED=110000 "${args[@]}"\n' "$T/bin/tcc" "$T/lib/tcc" > "$shims/cc"
chmod +x "$shims/cc"
TOOL=$tool CC=$shims/cc python3 -B dev/k3-work/mac/quoted/both.py "$@"
rc=$?
rm -f "$shims/cc"; rmdir "$shims"
exit $rc
