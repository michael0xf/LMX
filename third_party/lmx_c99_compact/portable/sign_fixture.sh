#!/bin/sh
# Test fixture only. Expects a private work directory with an unsigned body.
# No key from the publisher is read or written.
set -eu
[ "$#" = 2 ] || exit 2
tool=$(cd "$(dirname "$1")" && pwd -P)/$(basename "$1")
work=$(cd "$2" && pwd -P)
[ ! -e "$work/test.pub" ] && [ ! -e "$work/modules.lmx" ] || exit 2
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
