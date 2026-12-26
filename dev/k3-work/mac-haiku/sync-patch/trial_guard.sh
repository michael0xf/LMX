#!/bin/sh
# Trial of sync_case_guard.py in build/mac-haiku/sync-trial2 only (no remote, no push). From the repository root.
set -u
G=dev/k3-work/mac-haiku/sync-patch/sync_case_guard.py
W=build/mac-haiku/sync-trial2
E=docs/core_catalog/bindings/extensions
rm -rf "$W"; mkdir -p "$W"
mk() {
    d=$W/$1
    mkdir -p "$d/$E" "$d/html" "$W/export-$1/$E" "$W/export-$1/html"
    git -C "$d" init -q -b main
    git -C "$d" config user.name trial; git -C "$d" config user.email trial@example.invalid
    printf 'include: "../audio.lm2"\n' > "$d/$E/media_TinySoundFont.lm2"
    printf 'old page\n' > "$d/html/page.md"
    git -C "$d" add -A; git -C "$d" commit -q -m base
    printf 'include: "../audio.lm2"\n' > "$W/export-$1/$E/media_tinysoundfont.lm2"
    printf 'new page\n' > "$W/export-$1/html/page.md"
    printf '%s\0%s\0' "./$E/media_tinysoundfont.lm2" "./html/page.md" > "$W/list-$1.bin"
}
copy() { rsync -dltpc -0 --files-from="$W/list-$1.bin" -- "$W/export-$1/" "$W/$1/"; }
show() { git -C "$W/$1" show --name-status --format= HEAD | tr '\n' ' ' | cut -c1-200; echo; }
echo "python $(python3 --version 2>&1), git $(git --version | cut -d' ' -f3)"
mk t1; printf 'x\n' > "$W/t1/stray.md"; git -C "$W/t1" add stray.md
python3 -B "$G" start "$W/t1" 2>"$W/t1.err"; echo "T1 start with a staged path: exit $? | $(tr '\n' ' ' < "$W/t1.err" | cut -c1-160)"
mk t2; python3 -B "$G" start "$W/t2"; echo "T2 start on a clean mirror: exit $?"
mk t3; python3 -B "$G" start "$W/t3"; python3 -B "$G" rename "$W/t3" "$W/list-t3.bin"; copy t3
git -C "$W/t3" add -u -- .; python3 -B "$G" check "$W/t3" .; echo "T3 check scope '.': exit $?"
git -C "$W/t3" commit -q -m t3; echo "T3 commit: $(show t3)"; echo "T3 disk: $(ls "$W/t3/$E" | tr '\n' ' ')"
mk t4; python3 -B "$G" rename "$W/t4" "$W/list-t4.bin"; copy t4; git -C "$W/t4" add -u -- html
printf 'x\n' > "$W/t4/stray.md"; git -C "$W/t4" add stray.md
python3 -B "$G" check "$W/t4" html 2>"$W/t4.err"; echo "T4 check scope html with a stray path: exit $? | $(tr '\n' ' ' < "$W/t4.err" | cut -c1-160)"
mk t5; python3 -B "$G" rename "$W/t5" "$W/list-t5.bin"; copy t5; git -C "$W/t5" add -u -- html
python3 -B "$G" check "$W/t5" html; echo "T5 check scope html, only the case rename outside it: exit $?"
git -C "$W/t5" commit -q -m t5; echo "T5 commit: $(show t5)"
