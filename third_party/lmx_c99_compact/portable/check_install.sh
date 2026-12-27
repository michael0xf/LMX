#!/bin/sh
# From repository root. Drive the real LMX installer in an isolated profile.
set -eu
[ "$#" = 2 ] || { echo "Usage: sh $0 TOOL PACKAGES" >&2; exit 2; }
tool=$1
packages=$(cd "$2" && pwd -P)
test -s "$packages/modules.rows"
umask 077
work=$(mktemp -d "${TMPDIR:-/tmp}/lmx-c99.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
trap 'exit 1' INT HUP TERM
work=$(cd "$work" && pwd -P)
mkdir "$work/home" "$work/bad" "$work/bad/c99"
hex() { od -An -v -tx1 | tr -d ' \n'; }
# Single-use test key and catalogue. No publisher keys or built-in list edits.
openssl genpkey -algorithm ED25519 -out "$work/test.pem"
openssl pkey -in "$work/test.pem" -pubout -outform DER -out "$work/pub.der"
tail -c 32 "$work/pub.der" | hex >"$work/test.pub"
{
    printf 'catalogue:\n    format: 1\n    serial: 1\n    date: "2026-12-27"\n'
    cat "$packages/modules.rows"
} >"$work/body"
openssl pkeyutl -sign -inkey "$work/test.pem" -rawin -in "$work/body" -out "$work/sig"
{ printf '# ed25519 '; hex <"$work/sig"; printf '\n'; cat "$work/body"; } >"$work/modules.lmx"
rm "$work/test.pem"
LMX_INSTALL_TEST_START=compact INSTALL_LIST="$work/modules.lmx" INSTALL_PUB="$work/test.pub" \
    sh lmx-dev/libraries/install/build.sh "$tool" "$work/loader"
loader="$work/loader/product/lmx"
case $(uname -s) in
    MSYS*|CYGWIN*|MINGW*)
        loader=$loader.exe
        USERPROFILE=$(cygpath -w "$work/home")
        export USERPROFILE ;;
esac
run_loader() { HOME="$work/home" PATH='' "$loader" install "$@"; }
run_loader list
awk -F '\t' 'NR>1 {print $1, $2, $8}' "$packages/sizes.tsv" >"$work/rows"
test -s "$work/rows"
while read -r name version entry; do
    path="$work/home/.lmx-modules/$name@$version"
    arc=c99/$name-$version.tar.gz
    # The wrong archive must be rejected even at the declared length.
    cp "$packages/$arc" "$work/bad/$arc"
    printf x | dd of="$work/bad/$arc" conv=notrunc 2>/dev/null
    if run_loader add "$name" "$version" --from "$work/bad" --yes >"$work/refusal" 2>&1; then
        echo "Modified archive accepted: $arc" >&2
        exit 1
    fi
    test ! -e "$path"
    run_loader add "$name" "$version" --from "$packages" --yes
    test -s "$path/$entry"
    test -s "$path/UPSTREAM.url"
done <"$work/rows"
# Dependants are removed first.
awk '{ row[NR]=$0 } END { for(i=NR;i;i--)print row[i] }' "$work/rows" >"$work/reverse"
while read -r name version entry; do
    run_loader remove "$name" "$version" --yes
    test ! -e "$work/home/.lmx-modules/$name@$version"
done <"$work/reverse"
echo "C99 source installation, damaged archives and removal passed."
