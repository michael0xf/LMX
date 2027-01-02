/* The WASI Preview 1 network adapters use lwIP's NO_SYS loopback interface.
 * Descriptor numbers belong to this module and never reach the host. */
#pragma once
#include <arpa/inet.h>
#include <errno.h>
#include <fcntl.h>
#include <netdb.h>
#include <netinet/tcp.h>
#include <sys/select.h>
#include <sys/socket.h>
#include <sys/uio.h>
#include <unistd.h>

#define SO_REUSEADDR 2
#define SO_ERROR 4
#define SO_BROADCAST 6
#define SO_SNDBUF 7
#define SO_RCVBUF 8
#define SO_RCVTIMEO 20
#define SO_SNDTIMEO 21
#define SOMAXCONN 8

int lmx_net_socket(int domain, int type, int protocol);
int lmx_net_bind(int fd, const struct sockaddr *address, socklen_t len);
int lmx_net_name(int fd, struct sockaddr *address, socklen_t *len, int remote);
int lmx_net_close(int fd);
int lmx_net_option(int fd, int level, int key, const void *value, socklen_t size);
int lmx_net_status(int fd, int level, int key, void *value, socklen_t *len);
int lmx_net_shutdown(int fd, int how);
int lmx_net_connect(int fd, const struct sockaddr *addr, socklen_t len);
int lmx_net_listen(int fd, int backlog);
int lmx_net_accept(int fd, struct sockaddr *addr, socklen_t *len);
int lmx_net_lookup(const char *name, const char *service, const struct addrinfo *hints, struct addrinfo **out);
int lmx_net_poll(int nfds, fd_set *readers, fd_set *writers, fd_set *errors, struct timeval *tv);
int lmx_net_write(int fd, const struct msghdr *msg, int flags);
int lmx_net_read(int fd, struct msghdr *msg, int flags);

#ifndef LMX_NET_CORE
static inline int lmx_net_send(int fd, const void *data, size_t size, int flags, const struct sockaddr *addr, socklen_t len) {
    struct iovec iov = {(void *) data, size};
    struct msghdr msg = {.msg_name = (void *)addr, .msg_namelen = len, .msg_iov = &iov, .msg_iovlen = 1};
    return lmx_net_write(fd, &msg, flags);
}
static inline int lmx_net_recv(int fd, void *data, size_t size, int flags, struct sockaddr *addr, socklen_t *len) {
    struct iovec iov = {data, size};
    struct msghdr msg = {.msg_name = addr, .msg_namelen = len ? *len : 0, .msg_iov = &iov, .msg_iovlen = 1};
    int result = lmx_net_read(fd, &msg, flags);
    if (len) *len = msg.msg_namelen;
    return result;
}
/* All sockets are nonblocking. These libraries request only O_NONBLOCK. */
static inline int lmx_net_flags(int cmd) {
    if (cmd == F_GETFL) return O_NONBLOCK;
    if (cmd == F_SETFL) return 0;
    errno = EINVAL;
    return -1;
}
#define fcntl(fd, cmd, ...) lmx_net_flags(cmd)
#define socket(...) lmx_net_socket(__VA_ARGS__)
#define close(...) lmx_net_close(__VA_ARGS__)
#define shutdown(...) lmx_net_shutdown(__VA_ARGS__)
#define bind(...) lmx_net_bind(__VA_ARGS__)
#define listen(...) lmx_net_listen(__VA_ARGS__)
#define connect(...) lmx_net_connect(__VA_ARGS__)
#define accept(...) lmx_net_accept(__VA_ARGS__)
#define getsockname(...) lmx_net_name(__VA_ARGS__, 0)
#define getpeername(...) lmx_net_name(__VA_ARGS__, 1)
#define setsockopt(...) lmx_net_option(__VA_ARGS__)
#define getsockopt(...) lmx_net_status(__VA_ARGS__)
#define sendto(...) lmx_net_send(__VA_ARGS__)
#define recvfrom(...) lmx_net_recv(__VA_ARGS__)
#define sendmsg(...) lmx_net_write(__VA_ARGS__)
#define recvmsg(...) lmx_net_read(__VA_ARGS__)
#define send(...) lmx_net_send(__VA_ARGS__, NULL, 0)
#define recv(...) lmx_net_recv(__VA_ARGS__, NULL, NULL)
#define select(...) lmx_net_poll(__VA_ARGS__)
#define getaddrinfo(...) lmx_net_lookup(__VA_ARGS__)
#define freeaddrinfo(p) free(p)
#define getnameinfo(...) EAI_NONAME
#endif
