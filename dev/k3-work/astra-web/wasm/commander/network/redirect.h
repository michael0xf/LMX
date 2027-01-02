#ifndef LMX_WASI_NETWORK_REDIRECT_H
#define LMX_WASI_NETWORK_REDIRECT_H
/* Include after the POSIX descriptor redirects. UNIX endpoints keep the
   same fd owner for read/write, poll, fcntl, close and descriptor rights. */
#include <sys/socket.h>
#include <unistd.h>
#include <errno.h>
#define NC_TCP_FIRST 4096
#define NC_TCP_COUNT 256
#ifdef LMX_NAV_SERVERS
#include "client.h"
#endif

int nc_net_accept(int, struct sockaddr *, socklen_t *);
int nc_net_getsockopt(int, int, int, void *, socklen_t *);
ssize_t nc_tcp_send(int, const void *, size_t, int);
ssize_t nc_tcp_recv(int, void *, size_t, int);

static inline int nc_is_tcp(int fd) {
    return (unsigned)fd - NC_TCP_FIRST < NC_TCP_COUNT;
}
static inline ssize_t nc_net_send(int fd, const void *buf, size_t n, int flags) {
    if (nc_is_tcp(fd)) return nc_tcp_send(fd, buf, n, flags);
    if (flags & ~MSG_NOSIGNAL) { errno = ENOTSUP; return -1; }
    return write(fd, buf, n);
}
static inline ssize_t nc_net_recv(int fd, void *buf, size_t n, int flags) {
    if (nc_is_tcp(fd)) return nc_tcp_recv(fd, buf, n, flags);
    if (flags) { errno = ENOTSUP; return -1; }
    return read(fd, buf, n);
}
#define accept(fd,sa,len) nc_net_accept((fd),(sa),(len))
#define getsockopt(fd,level,key,value,len) nc_net_getsockopt((fd),(level),(key),(value),(len))
#define send(fd,data,n,flags) nc_net_send((fd),(data),(n),(flags))
#define recv(fd,data,n,flags) nc_net_recv((fd),(data),(n),(flags))
#endif
