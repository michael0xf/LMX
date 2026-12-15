#!/bin/bash
# translate, compile and run draft cases from the working tree: HEAD exported, then the changed and new files over it
S=C:/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/8270bbe9-b963-4602-8e14-d1b0ec0459f2/scratchpad
PY=C:/Nyasha_Planet/LMX/build2/lmx_dev/venv/Scripts/python.exe
WT=C:/Nyasha_Planet/LMX_wt_sonnet_p7
out=$1; shift
tree=$out/tree
rm -rf "$out"; mkdir -p "$tree"
git -C $WT archive HEAD lmx-dev tests tools src | tar -x -C "$tree" || exit 1
git -C $WT status --porcelain --untracked-files=all | while read -r st f; do case "$st" in D|AD|*D) rm -f "$tree/$f";; *) mkdir -p "$tree/$(dirname "$f")"; cp "$WT/$f" "$tree/$f";; esac; done
[ -n "$MUTATE" ] && (cd "$tree" && eval "$MUTATE")
cd "$tree" || exit 1
"$PY" -I "$S/s6/cases.py" lmx-dev/bootstrap/check_kernel_draft.py | tr -d '\r' > "$out/cases.txt"
for case in "$@"; do
    entry=$(grep "^$case:" "$out/cases.txt" | cut -d: -f2-)
    if ! timeout 900 "$PY" -B lmx-dev/bootstrap/bootstrap.py lmx-dev/kernel-draft/kernel lmx-dev/kernel-draft/tests --entry "$entry" --data-model llp64 --target-os win -o "$out/$case.c" > "$out/$case.translate.log" 2>&1; then
        echo "$case: translation failed"; tail -3 "$out/$case.translate.log"; continue
    fi
    for attempt in $(seq 1 90); do
        "$PY" -I "$S/s1/locked.py" C:/Nyasha_Planet/LMX "$(cygpath -w /usr/bin/bash)" "$S/s6/verify_run.sh" "$tree" "$out" "$case" < /dev/null
        [ $? -ne 75 ] && break
        sleep 10
    done
done
