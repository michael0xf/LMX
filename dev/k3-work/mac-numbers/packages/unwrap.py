#!/usr/bin/env python3
"""One file a package, the file is the Structure (the author, 25 December): unwrap.py ROOT [--check] over any checkout.
The seven libraries of one file lose the root `name:` round their text; catalogue_store.lm2 becomes catalogue.lm2 and its program
goes to app/; the builds put such a package into src/modules/NAME/ and name it in `packages:`. wwm, of ten files, is left. A second run changes nothing."""
import os, re, sys

ROOT = sys.argv[1]
CHECK = '--check' in sys.argv[2:]
ONE = ('catalogue', 'crypto', 'db', 'door', 'mcp', 'number', 'toy')
changed = []


def path(rel):
    return os.path.join(ROOT, rel)


def read(rel):
    with open(path(rel), encoding='utf-8', newline='') as f:
        return f.read()


def write(rel, text):
    changed.append(rel)
    if CHECK:
        return
    os.makedirs(os.path.dirname(path(rel)), exist_ok=True)
    with open(path(rel), 'w', encoding='utf-8', newline='') as f:
        f.write(text)


def move(old, new):
    if not os.path.exists(path(old)):
        return
    changed.append(old + ' -> ' + new)
    if not CHECK:
        os.makedirs(os.path.dirname(path(new)), exist_ok=True)
        os.rename(path(old), path(new))


def unwrapped(text, name):
    lines = text.split('\n')
    at = [i for i, l in enumerate(lines) if l.rstrip('\r') == name + ':']
    if not at:
        return text
    assert len(at) == 1, name
    i = at[0]
    rest = []
    for l in lines[i + 1:]:
        if l.startswith('    '):
            rest.append(l[4:])
        else:
            assert not l.strip() or l.startswith('#'), (name, l)
            rest.append(l)
    return '\n'.join(lines[:i] + rest)


move('lmx-dev/libraries/catalogue/catalogue_store.lm2', 'lmx-dev/libraries/catalogue/catalogue.lm2')
move('lmx-dev/libraries/catalogue/program.lm2', 'lmx-dev/libraries/catalogue/app/program.lm2')
for name in ONE:
    rel = 'lmx-dev/libraries/%s/%s.lm2' % (name, name)
    if not os.path.exists(path(rel)):
        continue
    text = read(rel)
    new = unwrapped(text, name)
    if new != text:
        write(rel, new)


def edit(rel, pairs):
    if not os.path.exists(path(rel)):
        return
    text = read(rel)
    new = text
    for old, to in pairs:
        if to and to in new:
            continue
        if old in new:
            new = new.replace(old, to)
        else:
            assert not to, (rel, old)
    if new != text:
        write(rel, new)


edit('docs/com.mtk.map/http/app/check/build.sh', [
    # an empty MODULES is no module, an unset one the check's site
    ('for module in ${MODULES:-', 'for module in ${MODULES-'),
    ('''for package in ${EXTRA_PACKAGES:-}; do
    cp "$ROOT/lmx-dev/libraries/$package/"*.lm2 "$OUT/src/modules/" || exit 2
''', '''# a package of one file, named as its folder, is read as the Structure of that name: it keeps a folder of its own under src/
own=
for package in ${EXTRA_PACKAGES:-}; do
    from=$ROOT/lmx-dev/libraries/$package
    if [ "$(echo "$from"/*.lm2)" = "$from/$package.lm2" ]; then
        mkdir -p "$OUT/src/$package" && cp "$from/$package.lm2" "$OUT/src/$package/" || exit 2
        own="$own $package"
        continue
    fi
    cp "$from/"*.lm2 "$OUT/src/modules/" || exit 2
'''),
    ('''if [ "${BUILD_CATALOGUE:-0}" = 1 ]; then
    cp "$program" "$OUT/src/program.lm2" || exit 2
    awk '{print} /^    product:/ {print "    catalogue: \\"lmx.rows\\""}' "$recipe" > "$OUT/src/recipe.lm2" || exit 2''',
     '''if [ -n "$own" ]; then
    sed "s|^    packages: modules|&$own|" "$recipe" > "$OUT/src/recipe.base" || exit 2
    recipe=$OUT/src/recipe.base
fi
if [ "${BUILD_CATALOGUE:-0}" = 1 ]; then
    cp "$program" "$OUT/src/program.lm2" || exit 2
    awk '{print} /^    product:/ {print "    catalogue: \\"lmx.rows\\""}' "$recipe" > "$OUT/src/recipe.lm2" || exit 2''')])
edit('lmx-dev/libraries/catalogue/build.sh', [
    ('MODULES="$M/catalogue_store.lm2" PROGRAM="$M/program.lm2" EXTRA_PACKAGES=db', 'MODULES= PROGRAM="$M/app/program.lm2" EXTRA_PACKAGES="db catalogue"')])
edit('tools/astra_mcp/native/build.sh', [
    ('lmx-dev/libraries/catalogue/catalogue_store.lm2 ', ''), ('EXTRA_PACKAGES="db"', 'EXTRA_PACKAGES="db catalogue"')])
edit('tools/lmx_dev/target_row.sh', [('"$lmx_module/catalogue_store.lm2"', '"$lmx_module/catalogue.lm2"')])
edit('lmx-dev/libraries/catalogue/small/publication.sh', [('lmx-dev/libraries/catalogue/catalogue_store.lm2', 'lmx-dev/libraries/catalogue/catalogue.lm2')])
# THE VIEW OF THE CATALOGUE: a package stands in src/NAME/NAME.lm2 and its methods are shown as a program writes them, the first step the dot (`db.sqlite\open`,
# `door.answered`); a module of the program keeps its `\`
FIRST = "substr(path,1,instr(path,char(92))-1)"
NAMED = "substr(path,5,instr(substr(path,5),'/')-1)"
edit('lmx-dev/libraries/catalogue/catalogue.lm2', [
    # every folder of src/ but tests/ is listed; what may stand in it is said by the gate below
    ('''                if: c.strcmp(@path[0] "src/modules") = 0
                    bad := catalogue\\listed\\tree(db @path[0] statement)
                else:
                    if: c.strcmp(@path[0] "src/tests") != 0
                        bad := 1
                continue''', '''                if: c.strcmp(@path[0] "src/tests") != 0
                    bad := catalogue\\listed\\tree(db @path[0] statement)
                continue'''),
    ("substr(path,13,length(path)-16) not glob '*[^A-Za-z0-9_]*')",
     "substr(path,13,length(path)-16) not glob '*[^A-Za-z0-9_]*') or (path glob 'src/[A-Za-z_]*/*.lm2' and " + NAMED + " not glob '*[^A-Za-z0-9_]*' and path='src/'||" + NAMED + "||'/'||" + NAMED + "||'.lm2')"),
    ("insert into pub.method select number, path from method where",
     "insert into pub.method select number, case when " + FIRST + " in (select c.name from cell c join stood s on s.number=c.file where s.relative='src/'||c.name||'/'||c.name||'.lm2') then "
     + FIRST + "||'.'||substr(path,instr(path,char(92))+1) else path end from method where")])
print('changed: %d' % len(changed))
for c in changed:
    print('  ' + c)
