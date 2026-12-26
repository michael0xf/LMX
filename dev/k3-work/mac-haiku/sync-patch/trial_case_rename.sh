#!/bin/sh
# Trial of a case-only rename in a mirror-like repository: how commit --only and a plain commit treat the staged rename,
# and what the copy does on this case-insensitive disk with and without the two-step rename. Only in build/mac-haiku/sync-trial: no remote, no push. From the repository root.
set -u
W=build/mac-haiku/sync-trial
rm -rf "$W"; mkdir -p "$W"
E=docs/core_catalog/bindings/extensions
base() {
    d=$W/$1; mkdir -p "$d/$E" "$d/html"
    git -C "$d" init -q -b main
    git -C "$d" config user.name trial
    git -C "$d" config user.email trial@example.invalid
    printf 'include: "../audio.lm2"\n' > "$d/$E/media_TinySoundFont.lm2"
    printf 'old page\n' > "$d/html/page.md"
    git -C "$d" add -A
    git -C "$d" commit -q -m base
}
stage_rename() {
    git -C "$1" mv "$E/media_TinySoundFont.lm2" "$E/tmp_tinysoundfont.lm2" && git -C "$1" mv "$E/tmp_tinysoundfont.lm2" "$E/media_tinysoundfont.lm2"
}
show() { git -C "$1" show --name-status --format= HEAD | tr '\n' ' ' | cut -c1-170; echo; }
page() { printf 'new page\n' > "$1/html/page.md"; }
echo "git $(git --version | cut -d' ' -f3), rsync: $(rsync --version 2>/dev/null | head -n 1 | cut -c1-60)"
base a; stage_rename "$W/a"; page "$W/a"; git -C "$W/a" add -u -- .
git -C "$W/a" commit -q --only -m t -- .
echo "A commit --only -- . : $(show "$W/a")"
base b; stage_rename "$W/b"; page "$W/b"; git -C "$W/b" add -u -- .
git -C "$W/b" commit -q -m t
echo "B plain commit       : $(show "$W/b")"
base c; stage_rename "$W/c"; page "$W/c"; git -C "$W/c" add -u -- html
git -C "$W/c" commit -q --only -m t -- html
echo "C --only -- html     : $(show "$W/c")"
base d; stage_rename "$W/d"; page "$W/d"; git -C "$W/d" add -u -- html
git -C "$W/d" commit -q --only -m t -- html "$E/media_TinySoundFont.lm2" "$E/media_tinysoundfont.lm2" 2>"$W/d.err" || echo "D error: $(head -n 1 "$W/d.err")"
echo "D --only html + both : $(show "$W/d")"
mkdir -p "$W/export/$E"; printf 'include: "../audio.lm2"\n' > "$W/export/$E/media_tinysoundfont.lm2"
printf '%s\0' "$E/media_tinysoundfont.lm2" > "$W/list.bin"
base e
rsync -dltpc -0 --files-from="$W/list.bin" -- "$W/export/" "$W/e/"
echo "E copy, no rename first: disk [$(ls "$W/e/$E" | tr '\n' ' ')] index [$(git -C "$W/e" ls-files "$E" | tr '\n' ' ')] status [$(git -C "$W/e" status --short | tr '\n' ' ')]"
base f; stage_rename "$W/f"
rsync -dltpc -0 --files-from="$W/list.bin" -- "$W/export/" "$W/f/"
echo "F two steps, then copy: disk [$(ls "$W/f/$E" | tr '\n' ' ')] index [$(git -C "$W/f" ls-files "$E" | tr '\n' ' ')] status [$(git -C "$W/f" status --short | tr '\n' ' ')]"
git -C "$W/f" commit -q -m t
echo "F plain commit: $(show "$W/f")"
