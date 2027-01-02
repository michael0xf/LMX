/* Commander links this before libcurl.a. The generic network.o in the
   archive grants a single preconnected stream. Commander opens its own
   streams, including subsequent downloads and redirects. libcurl and
   OpenSSL still handle HTTP, TLS and certificate checks in the guest. */
#include "../include/host.h"
#include <sys/select.h>
#include <netdb.h>
#include <limits.h>
#include <netinet/tcp.h>
#include <curl/curl.h>
#include "redirect.h"

__attribute__((import_module("lmx_transfer"),import_name("io")))
extern int transfer_io(int op, void *data, size_t n, int arg, int fd);
enum { WRITE = 2, READ = 3, NODELAY = 5, KEEPALIVE = 6 };
__attribute__((import_module("lmx_net"),import_name("wait")))
extern int host_wait(unsigned char *events, size_t count, int ms);
__attribute__((import_module("lmx_net"),import_name("close")))
extern int host_close(int fd);
extern int nc_tcp_name(int fd, int peer, struct sockaddr *sa, socklen_t *size);
extern int nc_tcp_resolve(const char *, const char *, const struct addrinfo *, struct addrinfo **);

static int result(int n) {
    if (n >= 0) return n;
    errno = -n;
    return -1;
}

/* libcurl checks descriptor values against FD_SETSIZE. Use small labels only
   within its wt_* calls. The worker continues to own the TCP descriptors. */
enum { BASE = 17 };
_Static_assert(BASE + NC_TCP_COUNT <= FD_SETSIZE, "curl descriptor range");
static int native(int fd) {
    return (unsigned)fd - BASE < NC_TCP_COUNT ? NC_TCP_FIRST + fd - BASE : -1;
}

int wt_socket(int family, int type, int protocol) {
    if (family != AF_INET && family != AF_INET6) return result(-EAFNOSUPPORT);
    int fd = socket(family, type, protocol);
    return fd < 0 ? -1 : BASE + fd - NC_TCP_FIRST;
}
int closesocket(int fd) { return result(host_close(native(fd))); }
int wt_flags(int fd, int cmd, int flags) {
    if (native(fd) < 0) return result(-EBADF);
    if (cmd == F_GETFL) return O_NONBLOCK;
    if (cmd == F_SETFL && (flags & O_NONBLOCK)) return 0;
    return result(-EINVAL);
}
int wt_lookup(const char *host, const char *service, const struct addrinfo *hints, struct addrinfo **out) {
    if (!host) return EAI_NONAME;
    return nc_tcp_resolve(host, service, hints, out);
}
int wt_bind(int fd, const struct sockaddr *addr, socklen_t size) {
    return bind(native(fd), addr, size);
}
int wt_connect(int fd, const struct sockaddr *addr, socklen_t size) {
    return connect(native(fd), addr, size);
}
int wt_getname(int fd, struct sockaddr *addr, socklen_t *size, int remote) {
    return nc_tcp_name(native(fd), remote, addr, size);
}
int wt_getsockopt(int fd, int level, int key, void *value, socklen_t *size) {
    return nc_net_getsockopt(native(fd), level, key, value, size);
}
int wt_setsockopt(int fd, int level, int key, const void *value, socklen_t size) {
    if (!value || size < sizeof(int)) return result(-EINVAL);
    int op;
    if (level == IPPROTO_TCP && key == TCP_NODELAY) op = NODELAY;
    else if (level == SOL_SOCKET && key == 9 /* SO_KEEPALIVE */) op = KEEPALIVE;
    else return result(-ENOPROTOOPT);
    return result(transfer_io(op, NULL, 0, *(const int *)value, native(fd)));
}
ssize_t wt_send(int fd, const void *data, size_t n, int flags) {
    if (flags & ~MSG_NOSIGNAL) return result(-ENOTSUP);
    return result(transfer_io(WRITE, (void *)data, n, 0, native(fd)));
}
ssize_t wt_recv(int fd, void *data, size_t n, int flags) {
    if (flags & ~MSG_PEEK) return result(-ENOTSUP);
    return result(transfer_io(READ, data, n, flags & MSG_PEEK, native(fd)));
}
int wt_select(int n, fd_set *r, fd_set *w, fd_set *x, struct timeval *tv) {
    fd_set *sets[] = {r, w, x};
    unsigned char mask[NC_TCP_COUNT] = {0};
    if (n < 0 || n > FD_SETSIZE) return result(-EINVAL);
    int count = n > BASE ? n - BASE : 0;
    if (count > NC_TCP_COUNT) return result(-EBADF);
    for (int k = 0; k < 3; k++) {
        if (!sets[k]) continue;
        for (int i = 0; i < count; i++) {
            if (FD_ISSET(BASE + i, sets[k])) mask[i] |= 1 << k;
        }
        FD_ZERO(sets[k]);
    }
    long long ms = tv ? tv->tv_sec * 1000LL + (tv->tv_usec + 999) / 1000 : INT_MAX;
    if (result(host_wait(mask, count, ms > INT_MAX ? INT_MAX : (int)ms)) < 0) return -1;
    int ready = 0;
    for (int i = 0; i < count; i++) {
        for (int k = 0; k < 3; k++) {
            if (sets[k] && (mask[i] & (1 << k))) {
                FD_SET(BASE + i, sets[k]);
                ready++;
            }
        }
    }
    return ready;
}

static struct curl_blob trust;
void wt_set_ca(char *pem, unsigned size) {
    trust = (struct curl_blob){pem, size, CURL_BLOB_COPY};
}
CURLcode wt_configure(CURL *curl) {
    CURLcode status = curl_easy_setopt(curl, CURLOPT_FAILONERROR, 1L);
    if (status == CURLE_OK) status = curl_easy_setopt(curl, CURLOPT_TIMEOUT_MS, 10000L);
    if (status == CURLE_OK && trust.len) status = curl_easy_setopt(curl, CURLOPT_CAINFO_BLOB, &trust);
    return status;
}
