#!/bin/sh
# Offline publisher step. OpenSSL 3 is used only here, never by an application.
# LMX_VERSION=226 LMX_SERIAL=3 sh sign-site.sh KEY.pem NEW_DIRECTORY ZIP...
set -eu
umask 077
export LC_ALL=C
fail() { echo "$*" >&2; exit 2; }
[ "$#" -ge 3 ] || fail 'Usage: sign-site.sh PRIVATE_KEY NEW_DIRECTORY ZIP...'
here=$(cd "$(dirname "$0")" && pwd -P)
root=$(cd "$here/../../.." && pwd -P)
key=$(cd "$(dirname "$1")" && pwd -P)/$(basename "$1")
case "$key" in "$root"/*) fail 'Keep the signing key outside the repository.' ;; esac
[ -f "$key" ] && [ ! -L "$key" ] || fail 'Expected a private key file.'
parent=$(cd "$(dirname "$2")" && pwd -P)
dest=$parent/$(basename "$2")
shift 2
[ ! -e "$dest" ] && [ ! -L "$dest" ] || fail 'Choose a new output directory.'
work=$(mktemp -d "$parent/.site.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
trap 'exit 1' INT TERM HUP
unset LMX_TEST_RELEASE
LMX_SITE_APPS=1 sh "$here/prepare.sh" "$work/media" "$@"
out=$work/out
mkdir "$out"
pub=$out/LMX-Ed25519.pem
openssl pkey -in "$key" -pubout -out "$pub"
openssl pkey -pubin -in "$pub" -outform DER -out "$work/public.der"
hex() { od -An -v -tx1 | tr -d ' \n'; }
# RFC 8410 SubjectPublicKeyInfo for Ed25519, with a 32-byte public key.
case "$(hex < "$work/public.der")" in 302a300506032b6570032100*) ;; *) fail 'Expected Ed25519.' ;; esac
tail -c 32 "$work/public.der" | hex > "$out/modules.pub"
printf '\n' >> "$out/modules.pub"
cmp "$out/modules.pub" "${INSTALL_PUB:-$here/modules.v2.pub}" || fail 'Signing key does not match the public key used for this build.'
sign() {
    openssl pkeyutl -sign -rawin -inkey "$key" -in "$1" -out "$2"
    [ "$(wc -c < "$2")" -eq 64 ] || fail 'Unexpected signature length.'
    openssl pkeyutl -verify -pubin -inkey "$pub" -rawin -in "$1" -sigfile "$2" >/dev/null
}
sign "$work/media/modules.unsigned" "$work/signature"
{
    printf '# ed25519 '
    hex < "$work/signature"
    printf '\n'
    cat "$work/media/modules.unsigned"
} > "$out/modules.lmx"
. "$root/docs/com.mtk.map/http/network/kit/digest.sh"
mv "$work"/media/apps/* "$out/"
cd "$out"
for f in *.zip *.apk *.tar.gz; do
    [ -f "$f" ] || continue
    sign "$f" "$f.sig"
done
for f in *.zip *.apk *.tar.gz *.sig modules.lmx modules.pub LMX-Ed25519.pem; do
    [ -f "$f" ] || continue
    hash=$(digest "$f")
    [ "${#hash}" -eq 64 ] || fail 'Expected SHA-256.'
    printf '%s  %s\n' "$hash" "$f"
done > SHA256SUMS
sign SHA256SUMS SHA256SUMS.sig
chmod 644 ./*
chmod 755 "$out"
cd "$parent"
[ ! -e "$dest" ] && [ ! -L "$dest" ] || fail 'Output directory appeared during signing.'
mv "$out" "$dest"
printf 'Verified public files in %s\n' "$dest"
