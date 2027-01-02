/* Bounded adapters over the raw lwIP API already present in libraries.wasm.
 * One WASI instance has one event loop. Only its own loopback is reachable. */
#define LMX_NET_CORE
#include "loop.h"
#include <string.h>
#include <stdlib.h>
#include "lwip/init.h"
#include "lwip/netif.h"
#include "lwip/tcp.h"
#include "lwip/udp.h"
#include "lwip/timeouts.h"

struct datagram {
    struct pbuf *bytes;
    ip_addr_t ip;
    u16_t port;
};
struct endpoint {
    struct udp_pcb *udp;
    struct tcp_pcb *tcp;
    int type, family, error, ready, listening, pending, eof;
    struct pbuf *input;
    struct datagram packets[8];
    int count;
    size_t capacity, queued, limit;
};
static struct endpoint slots[24];
#define N ((int)(sizeof slots / sizeof slots[0]))
static int failure(int code) { errno = code; return -1; }
static struct endpoint *lookup(int fd) {
    return fd > 0 && fd < N && slots[fd].type ? slots + fd : NULL;
}
static int claim(int type, int family) {
    for (int fd = 1; fd < N; ++fd) {
        if (slots[fd].type) continue;
        slots[fd] = (struct endpoint){.type=type, .family=family, .capacity=65536, .limit=65536};
        return fd;
    }
    return failure(EMFILE);
}
static void pump(void) {
    if (!netif_list) return;
    netif_poll_all();
    sys_check_timeouts();
}
static int parse(const struct sockaddr *addr, socklen_t len, ip_addr_t *ip, u16_t *port) {
    if (!addr || len < sizeof(addr->sa_family)) return failure(EINVAL);
    if (addr->sa_family == AF_INET && len >= sizeof(struct sockaddr_in)) {
        const struct sockaddr_in *a = (const void *)addr;
        ip_addr_set_ip4_u32(ip, a->sin_addr.s_addr);
        *port = ntohs(a->sin_port);
    } else if (addr->sa_family == AF_INET6 && len >= sizeof(struct sockaddr_in6)) {
        const struct sockaddr_in6 *a = (const void *)addr;
        ip_addr_set_zero_ip6(ip);
        memcpy(ip_2_ip6(ip)->addr, &a->sin6_addr, 16);
        *port = ntohs(a->sin6_port);
    } else return failure(EAFNOSUPPORT);
    return ip_addr_isany(ip) || ip_addr_isloopback(ip) ? 0 : failure(ENETUNREACH);
}
static int encode(struct sockaddr *addr, socklen_t *len, const ip_addr_t *ip, u16_t port) {
    if (!addr) return 0;
    socklen_t n = IP_IS_V4(ip) ? sizeof(struct sockaddr_in) : sizeof(struct sockaddr_in6);
    if (!len || *len < n) return failure(EINVAL);
    memset(addr, 0, n);
    *len = n;
    if (IP_IS_V4(ip)) {
        struct sockaddr_in *a = (void *)addr;
        a->sin_family = AF_INET;
        a->sin_addr.s_addr = ip_2_ip4(ip)->addr;
        a->sin_port = htons(port);
    } else {
        struct sockaddr_in6 *a = (void *)addr;
        a->sin6_family = AF_INET6;
        memcpy(&a->sin6_addr, ip_2_ip6(ip)->addr, 16);
        a->sin6_port = htons(port);
    }
    return 0;
}
static void arrived(void *data, struct udp_pcb *pcb, struct pbuf *p, const ip_addr_t *ip, u16_t port) {
    struct endpoint *e = data;
    if (e->count == 8 || p->tot_len + e->queued > e->capacity) {
        pbuf_free(p);
        return;
    }
    e->packets[e->count++] = (struct datagram){p, *ip, port};
    e->queued += p->tot_len;
}
static void tcp_failure(void *data, err_t err) {
    struct endpoint *e = data;
    e->tcp = NULL;
    e->error = ECONNRESET;
}
static err_t received(void *data, struct tcp_pcb *pcb, struct pbuf *p, err_t err) {
    struct endpoint *e = data;
    if (!p) e->eof = 1;
    else if (e->input) pbuf_cat(e->input, p);
    else e->input = p;
    return ERR_OK;
}
static err_t connected(void *data, struct tcp_pcb *pcb, err_t err) {
    struct endpoint *e = data;
    e->ready = 1;
    tcp_arg(pcb, e);
    tcp_recv(pcb, received);
    tcp_err(pcb, tcp_failure);
    return ERR_OK;
}
static err_t incoming(void *data, struct tcp_pcb *pcb, err_t err) {
    struct endpoint *listener = data;
    if (err || !pcb || listener->pending) return ERR_MEM;
    int fd = claim(SOCK_STREAM, listener->family);
    if (fd < 0) return ERR_MEM;
    listener->pending = fd;
    slots[fd].tcp = pcb;
    return connected(slots + fd, pcb, ERR_OK);
}
int lmx_net_socket(int family, int type, int protocol) {
    if (family != AF_INET && family != AF_INET6) return failure(EAFNOSUPPORT);
    if (type != SOCK_DGRAM && type != SOCK_STREAM) return failure(EPROTOTYPE);
    if (!netif_list) lwip_init();
    int fd = claim(type, family);
    if (fd < 0) return -1;
    struct endpoint *e = slots + fd;
    int iptype = family == AF_INET ? IPADDR_TYPE_V4 : IPADDR_TYPE_V6;
    if (type == SOCK_DGRAM) {
        if ((e->udp = udp_new_ip_type(iptype))) {
            udp_recv(e->udp, arrived, e);
            return fd;
        }
    } else if ((e->tcp = tcp_new_ip_type(iptype))) {
        tcp_arg(e->tcp, e);
        tcp_err(e->tcp, tcp_failure);
        return fd;
    }
    e->type = 0;
    return failure(ENOBUFS);
}
int lmx_net_bind(int fd, const struct sockaddr *addr, socklen_t len) {
    struct endpoint *e = lookup(fd);
    if (!e || (!e->udp && !e->tcp) || e->listening) return failure(EBADF);
    ip_addr_t ip;
    u16_t port;
    if (parse(addr, len, &ip, &port)) return -1;
    if (addr->sa_family != e->family) return failure(EAFNOSUPPORT);
    err_t r = e->udp ? udp_bind(e->udp, &ip, port) : tcp_bind(e->tcp, &ip, port);
    return r ? failure(EADDRINUSE) : 0;
}
int lmx_net_name(int fd, struct sockaddr *addr, socklen_t *len, int remote) {
    struct endpoint *e = lookup(fd);
    if (!e) return failure(EBADF);
    if (remote && (!e->ready || !e->tcp)) return failure(ENOTCONN);
    if (remote) return encode(addr, len, &e->tcp->remote_ip, e->tcp->remote_port);
    if (e->udp) return encode(addr, len, &e->udp->local_ip, e->udp->local_port);
    if (!e->tcp) return failure(ENOTCONN);
    return encode(addr, len, &e->tcp->local_ip, e->tcp->local_port);
}
int lmx_net_listen(int fd, int backlog) {
    struct endpoint *e = lookup(fd);
    if (!e || !e->tcp || e->listening) return failure(EINVAL);
    struct tcp_pcb *pcb = tcp_listen_with_backlog(e->tcp, 1);
    if (!pcb) return failure(ENOBUFS);
    e->tcp = pcb;
    e->listening = 1;
    tcp_arg(pcb, e);
    tcp_accept(pcb, incoming);
    return 0;
}
int lmx_net_accept(int fd, struct sockaddr *addr, socklen_t *len) {
    struct endpoint *e = lookup(fd);
    if (!e || !e->listening) return failure(EINVAL);
    pump();
    int child = e->pending;
    if (!child) return failure(EAGAIN);
    if (addr && lmx_net_name(child, addr, len, 1)) return -1;
    e->pending = 0;
    return child;
}
int lmx_net_connect(int fd, const struct sockaddr *addr, socklen_t len) {
    struct endpoint *e = lookup(fd);
    if (!e || !e->tcp || e->listening) return failure(EBADF);
    ip_addr_t ip;
    u16_t port;
    // Dyad completes nonblocking connects via select + SO_ERROR. Report
    // immediate failures there as well, without leaving it polling forever.
    if (parse(addr, len, &ip, &port)) e->error = errno;
    else if (addr->sa_family != e->family) e->error = EAFNOSUPPORT;
    else if (tcp_connect(e->tcp, &ip, port, connected)) e->error = ECONNREFUSED;
    if (e->error) return failure(e->error);
    return failure(EINPROGRESS);
}
int lmx_net_close(int fd) {
    struct endpoint *e = lookup(fd);
    if (!e) return failure(EBADF);
    if (e->pending) lmx_net_close(e->pending);
    if (e->udp) udp_remove(e->udp);
    for (int i = 0; i < e->count; i++) pbuf_free(e->packets[i].bytes);
    if (e->input) pbuf_free(e->input);
    if (e->tcp) {
        tcp_arg(e->tcp, NULL);
        if (e->listening) tcp_accept(e->tcp, NULL);
        else {
            tcp_recv(e->tcp, NULL);
            tcp_err(e->tcp, NULL);
        }
        if (tcp_close(e->tcp) != ERR_OK && !e->listening) tcp_abort(e->tcp);
    }
    *e = (struct endpoint){0};
    pump();
    return 0;
}
int lmx_net_lookup(const char *name, const char *service, const struct addrinfo *hints, struct addrinfo **out) {
    int family = hints ? hints->ai_family : AF_UNSPEC;
    if (family == AF_UNSPEC) family = name && strchr(name, ':') ? AF_INET6 : AF_INET;
    if (family != AF_INET && family != AF_INET6) return EAI_FAMILY;
    if (!name || !strcmp(name, "localhost")) name = family == AF_INET ? "127.0.0.1" : "::1";
    char *end;
    unsigned long port = service ? strtoul(service, &end, 10) : 0;
    if (service && (*end || port > 65535)) return EAI_SERVICE;
    ip_addr_t ip;
    if (!ipaddr_aton(name, &ip) || IP_IS_V4(&ip) != (family == AF_INET)) return EAI_NONAME;
    struct addrinfo *result = calloc(1, sizeof(*result) + sizeof(struct sockaddr_storage));
    if (!result) return EAI_MEMORY;
    result->ai_family = family;
    result->ai_socktype = hints ? hints->ai_socktype : 0;
    result->ai_protocol = hints ? hints->ai_protocol : 0;
    result->ai_addr = (void *)(result + 1);
    result->ai_addrlen = sizeof(struct sockaddr_storage);
    encode(result->ai_addr, &result->ai_addrlen, &ip, (u16_t)port);
    *out = result;
    return 0;
}
int lmx_net_option(int fd, int level, int key, const void *value, socklen_t size) {
    struct endpoint *e = lookup(fd);
    if (!e) return failure(EBADF);
    if (!value || size != sizeof(int)) return failure(EINVAL);
    int n = *(const int *)value;
    if (level == SOL_SOCKET && (key == SO_SNDBUF || key == SO_RCVBUF)) {
        if (n <= 0) return failure(EINVAL);
        if (key == SO_RCVBUF) e->capacity = n;
        else e->limit = n;
        return 0;
    }
    // The raw controls are V4-only or V6-only from their creation.
    if (level == IPPROTO_IPV6 && key == IPV6_V6ONLY && e->family == AF_INET6 && n) return 0;
    if (level == IPPROTO_TCP && key == TCP_NODELAY && e->tcp && !e->listening) {
        if (n) tcp_nagle_disable(e->tcp);
        else tcp_nagle_enable(e->tcp);
        return 0;
    }
    return failure(ENOPROTOOPT);
}
int lmx_net_status(int fd, int level, int key, void *value, socklen_t *len) {
    struct endpoint *e = lookup(fd);
    if (!e) return failure(EBADF);
    if (!len || *len < sizeof(int) || !value) return failure(EINVAL);
    if (level != SOL_SOCKET || key != SO_ERROR) return failure(ENOPROTOOPT);
    *len = sizeof(int);
    *(int *)value = e->error;
    e->error = 0;
    return 0;
}
int lmx_net_shutdown(int fd, int how) {
    struct endpoint *e = lookup(fd);
    if (!e || !e->tcp || !e->ready) return failure(ENOTCONN);
    if (how < 0 || how > 2) return failure(EINVAL);
    if (how == 2) {
        // tcp_shutdown(..., 1, 1) destroys the PCB, but the descriptor
        // remains reserved until its caller separately requests close().
        int family = e->family;
        if (lmx_net_close(fd)) return -1;
        *e = (struct endpoint){.type=SOCK_STREAM, .family=family, .eof=1};
        return 0;
    }
    return tcp_shutdown(e->tcp, how == 0, how == 1) == ERR_OK ? 0 : failure(EIO);
}
int lmx_net_write(int fd, const struct msghdr *msg, int flags) {
    struct endpoint *e = lookup(fd);
    if (!e) return failure(EBADF);
    if (e->error) return failure(e->error);
    if (!msg || (unsigned)msg->msg_iovlen > 256) return failure(EINVAL);
    size_t total = 0;
    for (int i = 0; i < msg->msg_iovlen; i++) {
        if (msg->msg_iov[i].iov_len > 65507 - total) return failure(EMSGSIZE);
        total += msg->msg_iov[i].iov_len;
    }
    if (e->udp) {
        if (total > e->limit) return failure(EMSGSIZE);
        ip_addr_t ip;
        u16_t port;
        if (parse(msg->msg_name, msg->msg_namelen, &ip, &port)) return -1;
        const struct sockaddr *addr = msg->msg_name;
        if (addr->sa_family != e->family) return failure(EAFNOSUPPORT);
        struct pbuf *p = pbuf_alloc(PBUF_TRANSPORT, total, PBUF_RAM);
        if (!p) return failure(ENOBUFS);
        size_t pos = 0;
        for (int i = 0; i < msg->msg_iovlen; i++) {
            const struct iovec *v = msg->msg_iov + i;
            memcpy((char *)p->payload + pos, v->iov_base, v->iov_len);
            pos += v->iov_len;
        }
        err_t r = udp_sendto(e->udp, p, &ip, port);
        pbuf_free(p);
        if (r) return failure(EHOSTUNREACH);
    } else {
        if (!e->tcp || !e->ready) return failure(ENOTCONN);
        size_t limit = tcp_sndbuf(e->tcp);
        if (limit > e->limit) limit = e->limit;
        if (!limit && total) return failure(EAGAIN);
        total = 0;
        for (int i = 0; i < msg->msg_iovlen && total < limit; i++) {
            const struct iovec *v = msg->msg_iov + i;
            size_t n = v->iov_len < limit-total ? v->iov_len : limit-total;
            if (tcp_write(e->tcp, v->iov_base, n, TCP_WRITE_FLAG_COPY)) {
                if (!total) return failure(EAGAIN);
                break;
            }
            total += n;
        }
        tcp_output(e->tcp);
    }
    pump();
    return total;
}
int lmx_net_read(int fd, struct msghdr *msg, int flags) {
    struct endpoint *e = lookup(fd);
    if (!e) return failure(EBADF);
    if (!msg || (unsigned)msg->msg_iovlen > 256) return failure(EINVAL);
    pump();
    struct pbuf *p = e->count ? e->packets[0].bytes : e->input;
    if (!p) return e->eof ? 0 : failure(e->error ? e->error : EAGAIN);
    if (e->udp && encode(msg->msg_name, &msg->msg_namelen, &e->packets[0].ip, e->packets[0].port)) return -1;
    size_t total = 0;
    msg->msg_flags = 0;
    for (int i = 0; i < msg->msg_iovlen && total < p->tot_len; ++i) {
        const struct iovec *v = msg->msg_iov + i;
        size_t n = v->iov_len < p->tot_len-total ? v->iov_len : p->tot_len-total;
        total += pbuf_copy_partial(p, v->iov_base, n, total);
    }
    if (e->udp) {
        if (total < p->tot_len) msg->msg_flags |= MSG_TRUNC;
        e->queued -= p->tot_len;
        pbuf_free(p);
        memmove(e->packets, e->packets+1, --e->count * sizeof *e->packets);
    } else if (total) {
        e->input = pbuf_free_header(p, total);
        if (e->tcp) tcp_recved(e->tcp, total);
    }
    return total;
}
int lmx_net_poll(int nfds, fd_set *readers, fd_set *writers, fd_set *errors, struct timeval *tv) {
    if (nfds < 0 || nfds > N) return failure(EINVAL);
    pump();
    int count = 0;
    for (int fd = 0; fd < nfds; ++fd) {
        struct endpoint *e = slots + fd;
        if (readers && FD_ISSET(fd, readers)) {
            if (e->count || e->input || e->pending || e->eof || e->error) count++;
            else FD_CLR(fd, readers);
        }
        if (writers && FD_ISSET(fd, writers)) {
            if (e->udp || e->error || (e->ready && e->tcp && tcp_sndbuf(e->tcp))) count++;
            else FD_CLR(fd, writers);
        }
        if (errors && FD_ISSET(fd, errors)) {
            if (e->error) count++;
            else FD_CLR(fd, errors);
        }
    }
    return count;
}
