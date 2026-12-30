#!/bin/sh
# Real packets from FreeDOS to QEMU's isolated guestfwd pipe.
set -eu
[ "$#" = 3 ] || { echo 'usage: check.sh NET_DIR LIBS_DIR DATA_DIR' >&2; exit 2; }
: "${NE2000_COM:?set NE2000_COM to Crynwr NE2000.COM}"
: "${NOISE_SYS:?set NOISE_SYS to NOISE386.SYS}"
: "${QEMU_I386:?set QEMU_I386 to qemu-system-i386}"
here=$(cd "$(dirname "$0")" && pwd)
threads=$here/../../threads
cc=${DOS_CC:-i586-pc-msdosdjgpp-gcc}
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' INT TERM HUP
"$cc" -std=gnu99 -march=i386 -Os -Werror -I"$threads" $(cat "$1/cflags") \
    "$here/check.c" "$threads/threads.c" -Wl,--start-group \
    $(cat "$1/libs" "$2/libs" "$3/libs") -Wl,--end-group -lemu -o "$tmp/check.exe"
printf '%s\r\n' 'my_ip=10.0.2.15' 'netmask=255.255.255.0' 'gateway=10.0.2.2' > "$tmp/WATTCP.CFG"
cp "$here/responder.py" "$tmp/serve"
# The two ephemeral certificates have distinct keys. Only the server
# gets an accompanying private key. No test root is installed anywhere.
for name in TEST OTHER; do
    openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -days 1 \
        -subj "/CN=10.0.2.100" -addext "subjectAltName=IP:10.0.2.100" \
        -keyout "$tmp/$name.key" -out "$tmp/$name.PEM"
done
rm "$tmp/OTHER.key"
chmod +x "$tmp/serve"
export LMX_NE2000_SERVER=$tmp/serve
TIMEOUT=${TIMEOUT:-155} MEM=${MEM:-32} sh "$threads/boot.sh" check "$tmp/check.exe" "$tmp/WATTCP.CFG" "$tmp/TEST.PEM" "$tmp/OTHER.PEM" >"$tmp/log" || { cat "$tmp/log"; exit 1; }
cat "$tmp/log"
grep -q '^LMX DOS network PASS' "$tmp/log"
