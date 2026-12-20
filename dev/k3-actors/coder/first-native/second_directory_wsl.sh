#!/bin/sh
# The second condition of gate 2: "Generations 2 and 3 are equal byte for byte on WSL Ubuntu, in two different build directories"
# (docs/spec/CORE.md:249-251; dev/k3-actors/fable/GENERATIONS-20261219.md, section 1: "with different absolute paths, so that a path
# that leaks into the output shows as a difference").
# The C of generation 2 of the FIRST build folder is copied into a SECOND folder of the VM, built there, and started there on a COPY of the
# sources that stands at another absolute path; its product — the C of generation 3 — is compared with the C of generation 2 and with the
# C of generation 3 of the first folder. generations_wsl.sh does the steps of the second folder.
# Usage: sh second_directory_wsl.sh <the first build folder in the VM (its product/lmx.c is the C of generation 2)>
#            <the folder of the sources of the first build in the VM (recipe.lm2, tool-program.lm2, kernel/)> <the second folder in the VM, under /tmp/>
#            <the folder of generations_wsl.sh in the VM>
set -u
FIRST="$1"
TREE="$2"
SECOND="$3"
SCRIPTS="$4"
case "$SECOND" in
    /tmp/k3-coder-*) ;;
    *) echo "the second folder is to stand under /tmp/k3-coder-*: $SECOND" >&2; exit 2 ;;
esac
if [ -e "$SECOND" ]; then
    echo "the second folder is there already: $SECOND (look at it and take it away by hand)" >&2
    exit 2
fi
[ -f "$FIRST/product/lmx.c" ] || { echo "no C of generation 2 in $FIRST/product" >&2; exit 2; }
[ -f "$FIRST/gen3/3/lmx.c" ] || { echo "no C of generation 3 in $FIRST/gen3/3" >&2; exit 2; }
mkdir -p "$SECOND/product" "$SECOND/sources" || exit 2
cp "$FIRST/product/lmx.c" "$SECOND/product/lmx.c" || exit 2
cp -r "$TREE/kernel" "$SECOND/sources/kernel" && cp "$TREE/recipe.lm2" "$TREE/tool-program.lm2" "$SECOND/sources/" || exit 2
echo "--- the two build folders: $FIRST and $SECOND; the sources of the second: $SECOND/sources ($(ls "$SECOND/sources/kernel" | wc -l) files of the kernel)"
echo "--- the copy of the sources is the same as the first: $(diff -r "$TREE/kernel" "$SECOND/sources/kernel" > /dev/null && cmp -s "$TREE/recipe.lm2" "$SECOND/sources/recipe.lm2" && cmp -s "$TREE/tool-program.lm2" "$SECOND/sources/tool-program.lm2" && echo yes || echo NO)"
sh "$SCRIPTS/generations_wsl.sh" "$SECOND" "$SECOND/sources" 900
code=$?
if [ -f "$SECOND/gen3/3/lmx.c" ]
then
    echo "--- THE SECOND CONDITION: the C of generation 3 of the second folder against the C of generation 3 of the first folder"
    if cmp -s "$FIRST/gen3/3/lmx.c" "$SECOND/gen3/3/lmx.c"; then echo "EQUAL IN TWO BUILD DIRECTORIES"; else echo "THE TWO FOLDERS DIFFER"; cmp "$FIRST/gen3/3/lmx.c" "$SECOND/gen3/3/lmx.c" | head -2; fi
    echo "--- what the C says of paths: $(grep -c "/tmp\|/mnt\|k3-coder\|Nyasha" "$SECOND/gen3/3/lmx.c") lines with a name of a folder"
    sha256sum "$SECOND/gen2/lmx" "$SECOND/gen3/3/lmx"
fi
exit $code
