#!/bin/sh
# Share Commander's curl and mbedTLS build. Apply the catalogue's checked
# security backports to a private copy, never to the vendor checkout.
set -eu
vendor=$1
dest=$2
target=$3
https=$4
cc=${CC:-tcc}
mkdir -p "$dest"
cp -R "$vendor/libssh2/src" "$vendor/libssh2/include" "$dest/"
# Reuse the exact catalogue replacements and both SHA-256 checks without
# requiring a CMake installation when building the stand-alone Commander.
security=$vendor/../extensions/systems/cmake/LibSSH2Security.cmake
. "$(dirname "$0")/../../http/network/kit/digest.sh"
for file in packet.c transport.c sftp.c; do
    src=$dest/src/$file
    expected=$(awk -v f="/src/$file" '
        /file\(SHA256/ { take=index($0,f) }
        take && /STREQUAL/ { split($0,a,"\""); print a[2]; take=0 }
    ' "$security")
    test "$(digest "$src")" = "$(echo "$expected" | head -1)" || { echo "Unexpected libssh2 source: $file" >&2; exit 1; }
    LC_ALL=C awk -v f="/src/$file" '
        NR==FNR {
            if (index($0,"file(READ")) take=index($0,f)
            if (take && index($0,"string(REPLACE")) capture=1
            if (capture) {
                pair=pair $0 "\n"
                if (index($0,"]====] _source")) capture=0
            }
            next
        }
        { data=data $0 "\n" }
        END {
            cut=index(pair,"]====] [====[")
            stop=index(pair,"]====] _source")
            start=index(pair,"[====[")+6
            if (!cut || !stop || cut<=start) exit 1
            old=substr(pair,start,cut-start)
            new=substr(pair,cut+13,stop-cut-13)
            pos=index(data,old)
            if (!pos) exit 1
            printf "%s%s%s",substr(data,1,pos-1),new,substr(data,pos+length(old))
        }
    ' "$security" "$src" > "$src.new"
    test "$(digest "$src.new")" = "$(echo "$expected" | tail -1)" || { echo "Unexpected libssh2 patch: $file" >&2; exit 1; }
    mv "$src.new" "$src"
done
if [ "$target" = win ]; then
    inc=-I
    if "$cc" -dM -E -x c - </dev/null 2>/dev/null | grep -q '^#define __MINGW64__ '; then inc=-idirafter; fi
    set -- -D_WIN32_WINNT=0x0601 -DWIN32_LEAN_AND_MEAN "$inc$https/win" '-DMBEDTLS_USER_CONFIG_FILE="win_mbedtls.h"'
else
    for opt in UNISTD_H NETINET_IN_H SYS_SELECT_H STRTOLL SNPRINTF GETTIMEOFDAY ARPA_INET_H SYS_SOCKET_H SYS_TIME_H SYS_UIO_H SYS_UN_H POLL POLL_H O_NONBLOCK INTTYPES_H SYS_IOCTL_H SELECT STDLIB_H; do
        echo "#define HAVE_$opt 1"
    done > "$dest/src/libssh2_config.h"
    set -- -D_GNU_SOURCE -D_DARWIN_C_SOURCE -DHAVE_CONFIG_H -I"$https" '-DMBEDTLS_USER_CONFIG_FILE="tls.h"'
fi
cd "$dest"
for file in $(awk '/^CSOURCES =/{on=1;next} on && /\.c/{print $1} !/\\$/{on=0}' src/Makefile.inc); do
    # Commander supplies its own keys. Do not link the unused SSH agent backends.
    [ "$file" != agent.c ] || continue
    "$cc" -std=c99 -DNDEBUG -DLIBSSH2_MBEDTLS -DLIBSSH2_STATIC \
        -Iinclude -Isrc -I"$vendor/mbedtls/include" -I"$vendor/mbedtls/library" "$@" \
        -c "src/$file" -o "${file%.c}.o"
done
