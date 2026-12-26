# the book programs of dev/k3-work/astra-web/books by a tool, on macOS: check.py of the folder as it is, with TinyCC of this machine behind CC and the two
# commands that prepare_case.sh wants from Linux. sh run.sh <tool: .../lmx> <out.tsv> [--operators] [names...]; JOBS programs at once
cd /Users/mtk0xf/nyahska_planet/git/LMX || exit 2
tool=$1; out=$2; shift 2
shims=$(mktemp -d) || exit 2
T=$HOME/.local/opt/lmx-tcc-mac
# tcc of this machine: its own library folder, the one define the headers of macOS need, and without the libraries of Linux
cat > "$shims/cc" <<CC
#!/bin/bash
args=()
for a in "\$@"; do case "\$a" in -latomic|*libatomic*|-ldl|-lrt) ;; *) args+=("\$a") ;; esac; done
exec $T/bin/tcc -B$T/lib/tcc -DMAC_OS_X_VERSION_MIN_REQUIRED=110000 "\${args[@]}"
CC
printf '#!/bin/sh\nexec perl -e '"'"'alarm shift; exec @ARGV or exit 127'"'"' "$@"\n' > "$shims/timeout"
printf '#!/bin/sh\nexec shasum -a 256 "$@"\n' > "$shims/sha256sum"
chmod +x "$shims/cc" "$shims/timeout" "$shims/sha256sum"
PATH="$shims:$PATH" CC="$shims/cc" TCC="$shims/cc" TOOL="$tool" JOBS="${JOBS:-4}" python3 -B dev/k3-work/astra-web/books/check.py "$@" > "$out"
rc=$?
rm -f "$shims/cc" "$shims/timeout" "$shims/sha256sum"; rmdir "$shims"
exit $rc
