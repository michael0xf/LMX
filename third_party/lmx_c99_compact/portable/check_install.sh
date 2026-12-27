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
{
    printf 'catalogue:\n    format: 1\n    serial: 1\n    date: "2026-12-27"\n'
    cat "$packages/modules.rows"
} >"$work/body"
# Reuse the installer's libsodium build rows. Only this host fixture needs keypair.c.
(
    mkdir -p "$work/src/modules" "$work/sign"
    cp third_party/lmx_c99_compact/portable/sign_fixture.lm2 "$work/src/modules/"
    printf '%s\n' 'SignFixture.start\run()' >"$work/program.lm2"
    printf '%s\n' 'recipe:' '    start: compact' '    packages: modules' \
        '    product: "lmx.c"' '    checks:' >"$work/recipe.lm2"
    "$tool" "$work/recipe.lm2" "$work/src" "$work/program.lm2" "$work/sign"
    . tools/lmx_dev/target_row.sh
    . tools/lmx_dev/packages.sh
    LMX_LIBRARIES=$PWD/third_party/lmx_c99_compact/vendor
    lmx_target "$tool.build" "${ATOMIC:-}"
    for pkg in crypto install; do
        packages_write "$PWD/lmx-dev/libraries/$pkg" "$pkg" "$work/sign.rows" || exit 2
    done
    packages_apply "$work/sign.rows"
    cc=tcc
    signer=sign/lmx
    case $(uname -s) in
        Darwin) cc=clang; CFLAGS="$CFLAGS -D_DARWIN_C_SOURCE" ;;
        MSYS*|CYGWIN*|MINGW*) signer=$signer.exe ;;
    esac
    "${CC:-$cc}" $CFLAGS -std=c99 "$work/sign/lmx.c" $LMX_CSOURCES \
        "$LMX_LIBRARIES/libsodium/src/libsodium/crypto_sign/ed25519/ref10/keypair.c" \
        -o "$work/$signer" $LIBS
    cd "$work"
    "./$signer" >proof
    test "$(wc -c <proof)" -eq 192
    head -c 64 proof >test.pub
    { printf '# ed25519 '; tail -c 128 proof; printf '\n'; cat body; } >modules.lmx
)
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
