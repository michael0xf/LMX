/* Private socket boundary for the shared actor-aware Dyad. wasi-libc
   preview 1 has no socket creation, DNS or inet listeners. The parent
   owns the AF_UNIX descriptors and verifies peer credentials. */
#include "../include/host.h"
#include <sys/un.h>
#include <sys/time.h>
#include <sys/select.h>
#include <netdb.h>
#include <netinet/in.h>
#include <netinet/tcp.h>
#include <arpa/inet.h>
#include <stdarg.h>
#include <stddef.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define SO_REUSEADDR 2
#include "redirect.h"
#define NET(name) __attribute__((import_module("lmx_net"),import_name(#name)))
NET(socket) int host_socket(int family, int flags);
NET(address) int host_address(int fd, int outgoing, int family, const char *addr, size_t n, int port);
NET(listen) int host_listen(int fd, int backlog);
NET(accept) int host_accept(int fd, int flags);
NET(error) int host_error(int fd);
NET(peercred) int host_peercred(int fd, int32_t *ids);
NET(close) int host_close(int fd);
NET(send) int host_send(int fd, const void *buf, size_t n);
NET(recv) int host_recv(int fd, void *buf, size_t n);
NET(name) int host_name(int fd, int remote, char *buf, int *port);
NET(lookup) int host_lookup(const char *name, size_t n, char *buf);
NET(wait) int host_wait(unsigned char *events, size_t count, int ms);
NET(noDelay) int host_nodelay(int fd, int on);

static int result(int n) {
    if (n >= 0) return n;
    errno = -n;
    return -1;
}
static int fail(int error) {
    errno = error;
    return -1;
}

int socket(int domain, int type, int protocol) {
    if ((type & ~(SOCK_NONBLOCK|SOCK_CLOEXEC)) != SOCK_STREAM) return fail(EPROTOTYPE);
    if (domain != AF_INET && domain != AF_INET6 && domain != AF_UNIX) return fail(EAFNOSUPPORT);
    if (protocol && (domain == AF_UNIX || protocol != IPPROTO_TCP)) return fail(EPROTONOSUPPORT);
    return result(host_socket(domain, type & (SOCK_NONBLOCK|SOCK_CLOEXEC)));
}

static int address(int fd, int outgoing, const struct sockaddr *sa, socklen_t len) {
    char text[INET6_ADDRSTRLEN];
    const void *ip;
    int port;
    if (!sa || len < sizeof(sa->sa_family)) return fail(EINVAL);
    if (sa->sa_family == AF_UNIX) {
        const struct sockaddr_un *un = (const void *)sa;
        if (len <= offsetof(struct sockaddr_un, sun_path) || len > sizeof(*un)) return fail(EINVAL);
        size_t bound = len - offsetof(struct sockaddr_un, sun_path);
        size_t size = strnlen(un->sun_path, bound);
        if (size == 0 || size == bound) return fail(EINVAL);
        return result(host_address(fd, outgoing, AF_UNIX, un->sun_path, size, 0));
    }
    if (sa->sa_family == AF_INET) {
        const struct sockaddr_in *in = (const void *)sa;
        if (len < sizeof(*in)) return fail(EINVAL);
        ip = &in->sin_addr;
        port = ntohs(in->sin_port);
    } else if (sa->sa_family == AF_INET6) {
        const struct sockaddr_in6 *in = (const void *)sa;
        if (len < sizeof(*in) || in->sin6_scope_id) return fail(EINVAL);
        ip = &in->sin6_addr;
        port = ntohs(in->sin6_port);
    } else return fail(EAFNOSUPPORT);
    if (!inet_ntop(sa->sa_family, ip, text, sizeof text)) return -1;
    return result(host_address(fd, outgoing, sa->sa_family, text, strlen(text), port));
}

int bind(int fd, const struct sockaddr *sa, socklen_t len) { return address(fd, 0, sa, len); }
int connect(int fd, const struct sockaddr *sa, socklen_t len) { return address(fd, 1, sa, len); }
int listen(int fd, int backlog) { return result(host_listen(fd, backlog)); }

static int pack_address(struct sockaddr *sa, socklen_t *len, const char *text, int port) {
    struct sockaddr_storage out = {0};
    int n;
    if (strchr(text, ':')) {
        struct sockaddr_in6 *a = (void *)&out;
        a->sin6_family = AF_INET6;
        a->sin6_port = htons(port);
        if (inet_pton(AF_INET6, text, &a->sin6_addr) != 1) return fail(EINVAL);
        n = sizeof *a;
    } else {
        struct sockaddr_in *a = (void *)&out;
        a->sin_family = AF_INET;
        a->sin_port = htons(port);
        if (inet_pton(AF_INET, text, &a->sin_addr) != 1) return fail(EINVAL);
        n = sizeof *a;
    }
    memcpy(sa, &out, *len < n ? *len : n);
    *len = n;
    return 0;
}
int nc_tcp_name(int fd, int peer, struct sockaddr *sa, socklen_t *len) {
    char text[INET6_ADDRSTRLEN];
    int port;
    if (!sa || !len) return fail(EINVAL);
    if (result(host_name(fd, peer, text, &port)) < 0) return -1;
    return pack_address(sa, len, text, port);
}
int nc_net_accept(int fd, struct sockaddr *sa, socklen_t *len) {
    if (sa && (!len || !nc_is_tcp(fd))) return fail(EINVAL);
    int child = result(host_accept(fd, SOCK_NONBLOCK|SOCK_CLOEXEC));
    if (child >= 0 && sa && nc_tcp_name(child, 1, sa, len)) {
        host_close(child);
        return -1;
    }
    return child;
}
int nc_net_getsockopt(int fd, int level, int key, void *out, socklen_t *len) {
    if (!out || !len) return fail(EINVAL);
    if (level == SOL_SOCKET && key == SO_ERROR && *len >= sizeof(int)) {
        int error = result(host_error(fd));
        if (error < 0) return -1;
        memcpy(out, &error, sizeof error);
        *len = sizeof error;
        return 0;
    }
    if (level == SOL_SOCKET && key == SO_PEERCRED && *len >= sizeof(struct ucred)) {
        int32_t ids[3];
        if (result(host_peercred(fd, ids)) < 0) return -1;
        struct ucred peer = { .pid = ids[0], .uid = ids[1], .gid = ids[2] };
        memcpy(out, &peer, sizeof peer);
        *len = sizeof peer;
        return 0;
    }
    return fail(ENOPROTOOPT);
}
ssize_t nc_tcp_send(int fd, const void *buf, size_t n, int flags) {
    if (flags & ~MSG_NOSIGNAL) return fail(ENOTSUP);
    return result(host_send(fd, buf, n));
}
ssize_t nc_tcp_recv(int fd, void *buf, size_t n, int flags) {
    if (flags) return fail(ENOTSUP);
    return result(host_recv(fd, buf, n));
}
static int tcp_option(int fd, int level, int key, const void *value, socklen_t len) {
    if (!value || len != sizeof(int)) return fail(EINVAL);
    int enabled = *(const int *)value;
    /* libuv TCP listeners enable SO_REUSEADDR at creation. */
    if (level == SOL_SOCKET && key == SO_REUSEADDR && enabled && nc_is_tcp(fd)) return 0;
    if (level == IPPROTO_TCP && key == TCP_NODELAY) return result(host_nodelay(fd, enabled));
    return fail(ENOPROTOOPT);
}
static int tcp_flags(int fd, int cmd, ...) {
    if (!nc_is_tcp(fd)) return fail(EBADF);
    /* Every Dyad socket runs in nonblocking mode. */
    if (cmd == F_GETFL) return O_RDWR|O_NONBLOCK;
    if (cmd == F_SETFL) {
        va_list ap;
        va_start(ap, cmd);
        int flags = va_arg(ap, int);
        va_end(ap);
        if (flags & O_NONBLOCK) return 0;
    }
    return fail(EINVAL);
}

int nc_tcp_resolve(const char *host, const char *service, const struct addrinfo *hints, struct addrinfo **answer) {
    char text[INET6_ADDRSTRLEN], *end = NULL;
    if (!service) service = "0";
    unsigned long port = strtoul(service, &end, 10);
    if (!*service || *end || port > 65535) return EAI_SERVICE;
    if (!host) host = (hints && (hints->ai_flags & AI_PASSIVE)) ? "0.0.0.0" : "127.0.0.1";
    if (result(host_lookup(host, strlen(host), text)) < 0) return EAI_SYSTEM;
    struct resolution { struct addrinfo info; struct sockaddr_storage sa; };
    struct resolution *found = calloc(1, sizeof(*found));
    if (!found) return EAI_MEMORY;
    struct addrinfo *ai = &found->info;
    ai->ai_addr = (struct sockaddr *)&found->sa;
    ai->ai_addrlen = sizeof(found->sa);
    if (pack_address(ai->ai_addr, &ai->ai_addrlen, text, port)) {
        free(found);
        return EAI_NONAME;
    }
    ai->ai_family = ai->ai_addr->sa_family;
    if (hints && hints->ai_family && hints->ai_family != ai->ai_family) {
        free(found);
        return EAI_NONAME;
    }
    ai->ai_socktype = SOCK_STREAM;
    ai->ai_protocol = IPPROTO_TCP;
    *answer = ai;
    return 0;
}

/* Dyad builds its own POSIX bitsets. WASI libc's fd_set uses a different
   layout. Exchange only our bounded slice of descriptor readiness bits. */
typedef struct { unsigned words[FD_SETSIZE / 32]; } NetSet;
static int tcp_select(int n, NetSet *readSet, NetSet *writeSet, NetSet *exceptSet, struct timeval *tv) {
    NetSet *sets[] = {readSet, writeSet, exceptSet};
    unsigned char events[NC_TCP_COUNT] = {0};
    int count = n > NC_TCP_FIRST ? n - NC_TCP_FIRST : 0;
    if (count > NC_TCP_COUNT) return fail(EBADF);
    for (int k = 0; k < 3; ++k) {
        unsigned *words = (unsigned *)sets[k];
        if (!words) continue;
        for (int i = 0; i < count; ++i) {
            unsigned fd = NC_TCP_FIRST + i;
            if (words[fd/32] & (1u << (fd%32))) {
                events[i] |= 1u << k;
                words[fd/32] &= ~(1u << (fd%32));
            }
        }
    }
    long long timeout = tv->tv_sec * 1000LL + (tv->tv_usec+999)/1000;
    int rc = result(host_wait(events, count, timeout > INT_MAX ? INT_MAX : (int)timeout));
    if (rc < 0) return -1;
    int ready = 0;
    for (int i = 0; i < count; ++i) {
        unsigned fd = NC_TCP_FIRST+i;
        for (int k = 0; k < 3; ++k) {
            if ((events[i] & (1u << k)) && sets[k]) {
                ((unsigned *)sets[k])[fd/32] |= 1u << (fd%32);
                ++ready;
            }
        }
    }
    return ready;
}

#define getpeername(fd,sa,len) nc_tcp_name((fd),1,(sa),(len))
#define getsockname(fd,sa,len) nc_tcp_name((fd),0,(sa),(len))
#define setsockopt(fd,level,key,p,n) tcp_option((fd),(level),(key),(p),(n))
#define getaddrinfo(host,port,hints,ai) nc_tcp_resolve((host),(port),(hints),(ai))
#define freeaddrinfo(ai) free(ai)
#define fd_set NetSet
#define select(n,r,w,x,t) tcp_select((n),(r),(w),(x),(t))
#define fcntl(...) tcp_flags(__VA_ARGS__)
#define close(fd) result(host_close(fd))
#include <dyad.c>
