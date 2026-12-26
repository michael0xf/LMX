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

# the Windows builds join parts of wwm into one folder (and take transport.lm2 as peer): their copies go back to the joined form, `file.N\\x` -> `N.x`, no includes
JOIN = r'''# the copies of wwm's files and of the programs that name it, in the joined form of this build: no include of a source, `MixWire.x` as one root package
joined() {
    for file in "$@"; do
        sed -E -e '/^include: "[A-Za-z_]*\.lm2"$/d' \
            -e 's/(@?)([a-z_]+)\.(Mix[A-Za-z]*|MapDocumentMessage)\\/\1\3./g' \
            -e 's/@([a-z_]+)\.(Mix[A-Za-z]*|MapDocumentMessage)/@\2/g' \
            "$file" >"$file.joined" && mv "$file.joined" "$file" || exit 2
    done
}
'''
# the panel and agent clients of both hosts join parts of wwm into one folder (kernel 222: client.sh holds what win/build.sh had)
edit("docs/com.mtk.map/http/network/client.sh", [(
    '''cp "$lib/crypto/crypto.lm2" "$out/src/crypto/"
''', '''cp "$lib/crypto/crypto.lm2" "$out/src/crypto/"
''' + JOIN + '''joined "$modules/"*.lm2
''')])
edit("docs/com.mtk.map/http/network/win/owners.sh", [(
    '''    modules=$(cd "$src" && for file in *.lm2; do [ "$file" = program.lm2 ] || echo "$file"; done)
''', JOIN + r'''    # in this flat form wwm.lm2 is one module: its roots but MapDocumentMessage stand under the root `wwm` again, the post paths with them
    awk 'done != 1 && seen && /^(import|post|remote|start):/ { print "wwm:"; done = 1 } /^MapDocumentMessage:$/ { seen = 1 } done { print (length($0) ? "    " $0 : $0); next } { print }' "$src/wwm.lm2" |
        sed -e 's/me\\wwm\\MapDocumentMessage/me\\MapDocumentMessage/' -e 's/ wwm\\MapDocumentMessage\\answer/ MapDocumentMessage\\answer/' >"$src/wwm.joined" && mv "$src/wwm.joined" "$src/wwm.lm2" || exit 2
    joined "$src/"*.lm2
    modules=$(cd "$src" && for file in *.lm2; do [ "$file" = program.lm2 ] || echo "$file"; done)
''')])

# the kernel's test of the catalogue reads wwm.lm2 as it stands: without its wrapper the roots are the file's own
edit("lmx-dev/kernel-3/tests/package_rows.lm2", [(
    'PackageRows\\found\\row(sink\\bytes 0U "wwm") = 0U',
    'PackageRows\\found\\row(sink\\bytes 0U "start") = 0U')])
