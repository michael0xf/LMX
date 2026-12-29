/* Private transport for Trilogy's socket.c, included after struct trilogy_sock. */
#include <winsock2.h>
#include <ws2tcpip.h>
#include <afunix.h>
#include <limits.h>

/* Windows SDK ws2ipdef.h. MinGW-w64 predating v12 omits these names.
 * Keep the same Winsock option numbers as the bundled curl transport. */
#ifndef TCP_KEEPIDLE
#define TCP_KEEPIDLE 3
#endif
#ifndef TCP_KEEPCNT
#define TCP_KEEPCNT 16
#endif
#ifndef TCP_KEEPINTVL
#define TCP_KEEPINTVL 17
#endif

static int win_error(int error)
{
    switch (error) {
    case WSAEWOULDBLOCK: errno = EAGAIN; break;
    case WSAEINTR: errno = EINTR; break;
    case WSAECONNRESET:
    case WSAECONNABORTED:
    case WSAESHUTDOWN: errno = EPIPE; break;
    case WSAECONNREFUSED: errno = ECONNREFUSED; break;
    case WSAETIMEDOUT: errno = ETIMEDOUT; break;
    case WSAENETUNREACH: errno = ENETUNREACH; break;
    default: errno = EIO; break;
    }
    return -1;
}

static int win_receive(int fd, void *buf, size_t size, int flags)
{
    int n = recv(fd, buf, size > INT_MAX ? INT_MAX : (int)size, flags);
    return n == SOCKET_ERROR ? win_error(WSAGetLastError()) : n;
}

static int win_send(int fd, const void *buf, size_t size)
{
    int n = send(fd, buf, size > INT_MAX ? INT_MAX : (int)size, 0);
    return n == SOCKET_ERROR ? win_error(WSAGetLastError()) : n;
}

static int _cb_wait(trilogy_sock_t *base, trilogy_wait_t wait)
{
    struct trilogy_sock *sock = (struct trilogy_sock *)base;
    const struct timeval *timeout;
    int writing = wait == TRILOGY_WAIT_CONNECT || wait == TRILOGY_WAIT_WRITE;
    /* SSL_read may need to write and SSL_write may need to read. */
    if (sock->ssl && SSL_want_read(sock->ssl)) writing = 0;
    if (sock->ssl && SSL_want_write(sock->ssl)) writing = 1;
    if (wait == TRILOGY_WAIT_CONNECT || wait == TRILOGY_WAIT_HANDSHAKE)
        timeout = &base->opts.connect_timeout;
    else
        timeout = writing ? &base->opts.write_timeout : &base->opts.read_timeout;
    if (!timeout->tv_sec && !timeout->tv_usec) timeout = NULL;
    for (;;) {
        fd_set ready = {0}, failed;
        FD_SET((SOCKET)sock->fd, &ready);
        /* Winsock signals failed nonblocking connect in exceptfds. The
           caller reads SO_ERROR for both success and failure. */
        failed = ready;
        int rc = select(0, writing ? NULL : &ready, writing ? &ready : NULL,
                        wait == TRILOGY_WAIT_CONNECT ? &failed : NULL, timeout);
        if (rc > 0) return TRILOGY_OK;
        if (!rc) return TRILOGY_TIMEOUT;
        win_error(WSAGetLastError());
        if (errno != EINTR) return TRILOGY_SYSERR;
    }
}

static int win_tcp_option(SOCKET fd, int name, int value)
{
    if (!value) return 0;
    return setsockopt(fd, IPPROTO_TCP, name, (const char *)&value, sizeof value);
}

static int raw_connect_internal(struct trilogy_sock *sock, const struct addrinfo *ai)
{
    SOCKET fd = socket(ai->ai_family, SOCK_STREAM, ai->ai_protocol);
    const trilogy_sockopt_t *opts = &sock->base.opts;
    int error, length = sizeof error;
    int rc = TRILOGY_SYSERR;
    u_long nonblocking = 1;
    const int enabled = 1;
    if (fd == INVALID_SOCKET) {
        win_error(WSAGetLastError());
        return rc;
    }
    /* Trilogy's fd callback and OpenSSL's SSL_set_fd both require int. */
    if (fd > INT_MAX) {
        errno = EMFILE;
        goto close_fd;
    }
    sock->fd = (int)fd;
    if (ai->ai_family != AF_UNIX && win_tcp_option(fd, TCP_NODELAY, enabled)) goto failed;
    if (opts->keepalive_enabled) {
        if (setsockopt(fd, SOL_SOCKET, SO_KEEPALIVE, (const char *)&enabled, sizeof enabled) ||
            win_tcp_option(fd, TCP_KEEPIDLE, opts->keepalive_idle) ||
            win_tcp_option(fd, TCP_KEEPINTVL, opts->keepalive_interval) ||
            win_tcp_option(fd, TCP_KEEPCNT, opts->keepalive_count)) goto failed;
    }
    if (ioctlsocket(fd, FIONBIO, &nonblocking)) goto failed;
    if (!connect(fd, ai->ai_addr, (int)ai->ai_addrlen)) return TRILOGY_OK;
    error = WSAGetLastError();
    if (error != WSAEWOULDBLOCK && error != WSAEINPROGRESS) {
        win_error(error);
        goto close_fd;
    }
    rc = trilogy_sock_wait(&sock->base, TRILOGY_WAIT_CONNECT);
    if (rc != TRILOGY_OK) goto close_fd;
    if (getsockopt(fd, SOL_SOCKET, SO_ERROR, (char *)&error, &length)) goto failed;
    if (!error) return TRILOGY_OK;
    win_error(error);
    rc = TRILOGY_SYSERR;
    goto close_fd;

failed:
    win_error(WSAGetLastError());
    rc = TRILOGY_SYSERR;
close_fd:
    closesocket(fd);
    sock->fd = -1;
    return rc;
}
