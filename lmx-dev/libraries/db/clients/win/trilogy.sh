#!/bin/sh
# Cross-build the vendored MySQL client for Windows x64.
# Usage: sh trilogy.sh OUT OPENSSL_PREFIX
# Use -IOUT/include and link OUT/libtrilogy.a before OpenSSL and -lws2_32.
set -eu
out=${1:?supply output directory}
ssl=${2:?supply OpenSSL prefix with include/openssl}
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
src="$here/../../../../../third_party/lmx_c99_compact/vendor/trilogy"
cc=${CC:-x86_64-w64-mingw32-gcc}
ar=${AR:-x86_64-w64-mingw32-ar}
test -f "$ssl/include/openssl/ssl.h"
mkdir -p "$out/include/trilogy" "$out/obj"

# Stage the public headers for the client and the library alike. Keep the
# original protocol implementation, TLS, ownership and handshake code.
# Each new socket acquires a Winsock reference before DNS lookup. The
# final close releases it, even for a connection shut down earlier.
cp "$src/inc/trilogy.h" "$out/include/"
cp "$src"/inc/trilogy/*.h "$out/include/trilogy/"
sed 's|<sys/socket.h>|<winsock2.h>|' "$src/inc/trilogy/client.h" > "$out/include/trilogy/client.h"
sed '/^#include <poll.h>/d' "$src/src/blocking.c" > "$out/obj/blocking.c"
sed '
    /^#include <netdb.h>/,/^#include <sys\/un.h>/d
    /^static int _cb_wait(/,/^}/c\
#include "trilogy_winsock.h"
    /^static int set_nonblocking_fd(/,/^}/d
    /^static int raw_connect_internal(/,/^}/d
    s/ = read(sock->fd, buf, nread);/ = win_receive(sock->fd, buf, nread, 0);/
    s/ = recv(sock->fd, buf, 1, MSG_PEEK);/ = win_receive(sock->fd, buf, 1, MSG_PEEK);/
    s/ = write(sock->fd, buf, nwrite);/ = win_send(sock->fd, buf, nwrite);/
    s/close(sock->fd);/closesocket(sock->fd);/
    /^    struct trilogy_sock \*sock = xmalloc/i\
    WSADATA data;\
    if (WSAStartup(MAKEWORD(2, 2), &data)) return NULL;
    /^    struct trilogy_sock \*sock = xmalloc/a\
    if (!sock) { WSACleanup(); return NULL; }
    /^    xfree(sock);/a\
    WSACleanup();
' "$src/src/socket.c" > "$out/obj/socket.c"

set --
for name in blocking buffer builder charset client error packet_parser protocol reader socket; do
    case $name in
        blocking|socket) file="$out/obj/$name.c" ;;
        *) file="$src/src/$name.c" ;;
    esac
    "$cc" -std=c99 -pedantic-errors -Os -ffunction-sections -fdata-sections \
        -D_WIN32_WINNT=0x0601 -DWIN32_LEAN_AND_MEAN -DNOMINMAX \
        -I"$here" -I"$out/include" -I"$ssl/include" \
        -c "$file" -o "$out/obj/$name.o"
    set -- "$@" "$out/obj/$name.o"
done
"$ar" rcs "$out/libtrilogy.a" "$@"
