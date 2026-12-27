#!/bin/sh
# Optional public roots for a self-contained installer. Never copy private
# PEM blocks or neighbouring metadata into the generated C or the program.
set -eu
[ "$#" = 1 ] && [ -d "$1" ] || exit 2
out=$1/install_ca.h
if [ -z "${INSTALL_CA_FILE:-}" ]; then
    printf '%s\n' '#define LI_EMBED_CERTS 0' >"$out"
    exit 0
fi
[ -s "$INSTALL_CA_FILE" ] && [ "$(wc -c <"$INSTALL_CA_FILE")" -le 4194304 ] ||
    { echo 'INSTALL_CA_FILE must be a PEM CA bundle of at most 4 MiB.' >&2; exit 2; }
certs=$(mktemp "$1/.public.XXXXXXXX")
trap 'rm -f "$certs"' EXIT
LC_ALL=C awk '
    { sub(/\r$/, "") }
    /^-----BEGIN CERTIFICATE-----$/ { if (active) exit 2; active=1; lines=0; print; next }
    /^-----END CERTIFICATE-----$/ { if (!active || !lines) exit 2; active=0; n++; print; next }
    /^-----BEGIN / || /^-----END / { exit 2 }
    active { if ($0 !~ /^[a-zA-Z0-9+\/=]+$/) exit 2; lines++; print }
    END { if (active || !n) exit 2 }
' "$INSTALL_CA_FILE" >"$certs" ||
    { echo 'Expected public PEM certificates only in INSTALL_CA_FILE.' >&2; exit 2; }
{
    echo '#define LI_EMBED_CERTS 1'
    echo 'static const unsigned char li_public_roots[] = {'
    od -An -v -tu1 "$certs" | awk '{ for (i=1; i<=NF; ++i) printf "%s,", $i; print "" }'
    echo '0};'
} >"$out"
