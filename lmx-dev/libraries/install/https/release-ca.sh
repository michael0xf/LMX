#!/bin/sh
# Release roots are public data. Never pick up a local corporate/personal CA
# while building a redistributable. Pass a cached copy for offline builds.
set -eu
[ "$#" = 1 ] || exit 2
out=$1
mkdir -p "$out"
url=https://curl.se/ca/cacert-2026-12-03.pem
hash=e356a5219f234da64b8589947e3a6f1ed9fc0906358c8d354d804bf3c0ff2f12
tmp=$(mktemp "$out/.ca.XXXXXXXX")
trap 'rm -f "$tmp"' EXIT
if [ -n "${LMX_CA_ARCHIVE:-}" ]; then
    cp "$LMX_CA_ARCHIVE" "$tmp"
else
    curl -fsSL --proto '=https' --proto-redir '=https' --retry 3 "$url" -o "$tmp"
fi
if command -v sha256sum >/dev/null; then
    sum=$(sha256sum < "$tmp")
else
    sum=$(shasum -a 256 < "$tmp")
fi
[ "${sum%% *}" = "$hash" ] || { echo "Unexpected Mozilla CA bundle" >&2; exit 1; }
mv "$tmp" "$out/mozilla.pem"
cat > "$out/ca-roots.txt" <<END
Mozilla CA Certificate Program. Mozilla Public License 2.0
https://www.mozilla.org/MPL/2.0/
Public certificates from the cURL Mozilla CA extract of 2026-12-03.
Source in PEM format (labels and comments omitted in the executable):
$url
SHA-256 $hash
Conversion details: https://curl.se/docs/caextract.html
END
