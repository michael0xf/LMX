#!/usr/bin/env python3
# the two builds of this side that put wwm into the joined folder `modules`: wwm goes into its own folder src/wwm/, a package read by its includes
#   python3 -B apps.py ROOT   (every line it replaces must stand there, else it stops)
import pathlib, sys

ROOT = pathlib.Path(sys.argv[1])


def edit(path, pairs):
    with open(ROOT / path, encoding="utf-8", newline="") as f:
        text = f.read()
    for old, new in pairs:
        assert text.count(old) == 1, (path, old)
        text = text.replace(old, new)
    with open(ROOT / path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print("edited", path)


edit("docs/com.mtk.map/http/app/check/build.sh", [(
    '''    if [ "$(echo "$from"/*.lm2)" = "$from/$package.lm2" ]; then
        mkdir -p "$OUT/src/$package" && cp "$from/$package.lm2" "$OUT/src/$package/" || exit 2
        own="$own $package"
        continue
    fi
''', '''    if [ "$(echo "$from"/*.lm2)" = "$from/$package.lm2" ]; then
        mkdir -p "$OUT/src/$package" && cp "$from/$package.lm2" "$OUT/src/$package/" || exit 2
        own="$own $package"
        continue
    fi
    # wwm is a package of several files: each is a root by its name, taken by `include:` from wwm.lm2; its C modules of bind.sh stand in modules
    if [ "$package" = wwm ]; then
        mkdir -p "$OUT/src/wwm" && cp "$from/"*.lm2 "$OUT/src/wwm/" || exit 2
        sh "$ROOT/docs/com.mtk.map/src/native/bind.sh" "$OUT/src/modules" || exit 2
        own="$own wwm"
        continue
    fi
'''), (
    '''    cp "$from/"*.lm2 "$OUT/src/modules/" || exit 2
    if [ "$package" = wwm ]; then
        sh "$ROOT/docs/com.mtk.map/src/native/bind.sh" "$OUT/src/modules" || exit 2
    fi
''', '''    cp "$from/"*.lm2 "$OUT/src/modules/" || exit 2
''')])

edit("docs/com.mtk.map/http/shared/secure/build.sh", [(
    '''    "$lib/wwm/"*.lm2 "$here/../../../rights/"*.lm2 "$modules/"
''', '''    "$here/../../../rights/"*.lm2 "$modules/"
# wwm is a package of several files, in its own folder
mkdir "$out/src/wwm" && cp "$lib/wwm/"*.lm2 "$out/src/wwm/"
'''), (
    '''sed 's/^    packages: modules$/& door crypto/' "$app/check/recipe.lm2" > "$out/recipe.lm2"
''', '''sed 's/^    packages: modules$/& door crypto wwm/' "$app/check/recipe.lm2" > "$out/recipe.lm2"
''')])
