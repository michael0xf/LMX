#ifndef LMX_WWM_CONNECT_H
#define LMX_WWM_CONNECT_H
#include <port_wwm_addr.h>
#include <stdint.h>

#ifdef _WIN32
#include <windows.h>
typedef SOCKET LmxWwmSocket;
#define LMX_WWM_INVALID INVALID_SOCKET
#define lmx_wwm_close closesocket
typedef LONG LmxWwmFlag;
static int lmx_wwm_load(LmxWwmFlag *p) { return InterlockedCompareExchange(p,0,0); }
static int lmx_wwm_set(LmxWwmFlag *p,int v) { return InterlockedExchange(p,v); }
static uint32_t lmx_wwm_ms(void) { return GetTickCount(); }
#else
#include <errno.h>
#include <fcntl.h>
#include <poll.h>
#include <sys/socket.h>
#include <time.h>
#include <unistd.h>
typedef int LmxWwmSocket;
#define LMX_WWM_INVALID (-1)
#define lmx_wwm_close close
typedef unsigned int LmxWwmFlag;
#ifdef __TINYC__
/* Same libatomic entry points as the generated runtime. */
unsigned int __atomic_load_4(void *,int);
unsigned int __atomic_exchange_4(void *,unsigned int,int);
static int lmx_wwm_load(LmxWwmFlag *p) { return __atomic_load_4(p,2); }
static int lmx_wwm_set(LmxWwmFlag *p,int v) { return __atomic_exchange_4(p,v,4); }
#else
static int lmx_wwm_load(LmxWwmFlag *p) { return __atomic_load_n(p,__ATOMIC_ACQUIRE); }
static int lmx_wwm_set(LmxWwmFlag *p,int v) { return __atomic_exchange_n(p,v,__ATOMIC_ACQ_REL); }
#endif
static uint32_t lmx_wwm_ms(void) {
    struct timespec now;
    clock_gettime(CLOCK_MONOTONIC,&now);
    return (uint32_t)now.tv_sec*1000u + (uint32_t)now.tv_nsec/1000000u;
}
#endif

enum { LMX_WWM_DIAL_MS=4000, LMX_WWM_TRY_MS=300 };

/* A hint only changes the order of this resolution. It is neither a
   substitute for DNS nor a statement about the owner's identity. */
typedef struct {
    char host[256];
    int port, family;
    uint32_t scope;
    unsigned char ip[16];
} LmxWwmHint;

static int lmx_wwm_match(const LmxWwmHint *hint,const LmxWwmAddress *a) {
    if (a->ai_family!=hint->family) return 0;
    if (a->ai_family==AF_INET)
        return !memcmp(hint->ip,&((struct sockaddr_in *)a->ai_addr)->sin_addr,4);
    const struct sockaddr_in6 *ip=(const struct sockaddr_in6 *)a->ai_addr;
    return hint->scope==ip->sin6_scope_id && !memcmp(hint->ip,&ip->sin6_addr,16);
}

/* Normalised host and port are the cache key. Never hold the guard over
   a resolver or socket call. Contention just skips this optimisation. */
static LmxWwmAddress *lmx_wwm_hint(const char *host,int port,LmxWwmAddress *list,
                                   const LmxWwmAddress *success) {
    static LmxWwmHint entries[32];
    static unsigned next;
    static LmxWwmFlag busy;
    LmxWwmHint *slot=NULL, copy;
    if (lmx_wwm_set(&busy,1)) return NULL;
    for (int i=0;i<32;++i) {
        if (entries[i].port==port && !strcmp(entries[i].host,host)) {
            slot=&entries[i];
            break;
        }
    }
    if (success) {
        if (!slot) slot=&entries[next++%32];
        strcpy(slot->host,host);
        slot->port=port;
        slot->family=success->ai_family;
        if (slot->family==AF_INET)
            memcpy(slot->ip,&((struct sockaddr_in *)success->ai_addr)->sin_addr,4);
        else {
            const struct sockaddr_in6 *ip=(const struct sockaddr_in6 *)success->ai_addr;
            slot->scope=ip->sin6_scope_id;
            memcpy(slot->ip,&ip->sin6_addr,16);
        }
    } else if (slot) copy=*slot;
    lmx_wwm_set(&busy,0);
    if (!success && slot)
        for (;list;list=list->ai_next)
            if (lmx_wwm_match(&copy,list)) return list;
    return NULL;
}

static int lmx_wwm_wait(LmxWwmSocket fd,int writing,uint32_t start,uint32_t limit,
                         LmxWwmFlag *cancel) {
    for (;;) {
        uint32_t age=lmx_wwm_ms()-start;
        if (age>=limit || (cancel && lmx_wwm_load(cancel))) return 0;
#ifdef _WIN32
        fd_set ready,failed;
        struct timeval span;
        FD_ZERO(&ready);
        FD_ZERO(&failed);
        FD_SET(fd,&ready);
        FD_SET(fd,&failed);
        span.tv_sec=(limit-age)/1000;
        span.tv_usec=((limit-age)%1000)*1000;
        int n=select(0,writing?NULL:&ready,writing?&ready:NULL,&failed,&span);
        if (n<0 && WSAGetLastError()==WSAEINTR) continue;
        if (n<=0 || FD_ISSET(fd,&failed)) return 0;
#else
        struct pollfd p={fd,writing?POLLOUT:POLLIN,0};
        int n=poll(&p,1,(int)(limit-age));
        if (n<0 && errno==EINTR) continue;
        if (n<=0 || (p.revents&POLLNVAL)) return 0;
#endif
        return lmx_wwm_ms()-start<limit && (!cancel || !lmx_wwm_load(cancel));
    }
}

static LmxWwmSocket lmx_wwm_try(const LmxWwmAddress *a,uint32_t start,
                                 uint32_t limit,LmxWwmFlag *cancel) {
#ifdef _WIN32
    /* WSA_FLAG_NO_HANDLE_INHERIT (0x80) is missing in TinyCC's SDK. */
    SOCKET fd=WSASocketW(a->ai_family,SOCK_STREAM,IPPROTO_TCP,NULL,0,0x80);
    u_long nonblocking=1;
    if (fd==INVALID_SOCKET) return INVALID_SOCKET;
    if (ioctlsocket(fd,FIONBIO,&nonblocking)) goto fail;
#else
    int fd=socket(a->ai_family,SOCK_STREAM,IPPROTO_TCP);
    if (fd<0) return -1;
    if (fcntl(fd,F_SETFD,FD_CLOEXEC)<0 || fcntl(fd,F_SETFL,O_NONBLOCK)<0) goto fail;
#ifdef SO_NOSIGPIPE
    int yes=1;
    if (setsockopt(fd,SOL_SOCKET,SO_NOSIGPIPE,&yes,sizeof yes)) goto fail;
#endif
#endif
    if (connect(fd,a->ai_addr,(int)a->ai_addrlen)) {
#ifdef _WIN32
        if (WSAGetLastError()!=WSAEWOULDBLOCK) goto fail;
        int size=sizeof(int);
#else
        if (errno!=EINPROGRESS) goto fail;
        socklen_t size=sizeof(int);
#endif
        int error=0;
        if (!lmx_wwm_wait(fd,1,start,limit,cancel) ||
            getsockopt(fd,SOL_SOCKET,SO_ERROR,(char *)&error,&size) || error) goto fail;
    }
    if (lmx_wwm_ms()-start<limit && (!cancel || !lmx_wwm_load(cancel))) return fd;
fail:
    lmx_wwm_close(fd);
    return LMX_WWM_INVALID;
}

/* Visit the hint once, then the remaining addresses in resolver order.
   A lone or last candidate can use the entire remaining dial budget. */
static LmxWwmAddress *lmx_wwm_next(LmxWwmAddress *list,LmxWwmAddress *hint,
                                    LmxWwmAddress *previous) {
    if (!previous && hint) return hint;
    LmxWwmAddress *a=previous==hint?list:previous->ai_next;
    while (a && (a==hint || !lmx_wwm_destination(a))) a=a->ai_next;
    return a;
}

/* This function does not transmit HTTP bytes. The returned socket is
   the one used for the request. No reconnect after a send or bad reply. */
static LmxWwmSocket lmx_wwm_connect(const char *host,int port,uint32_t start,
                                     LmxWwmFlag *cancel) {
    LmxWwmSocket fd=LMX_WWM_INVALID;
    LmxWwmAddress *list=lmx_wwm_resolve(host,port);
    if (!list) return fd;
    LmxWwmAddress *hint=lmx_wwm_hint(host,port,list,NULL);
    LmxWwmAddress *a=lmx_wwm_next(list,hint,NULL);
    while (a) {
        uint32_t age=lmx_wwm_ms()-start;
        if (age>=LMX_WWM_DIAL_MS || (cancel && lmx_wwm_load(cancel))) break;
        LmxWwmAddress *next=lmx_wwm_next(list,hint,a);
        uint32_t limit=LMX_WWM_DIAL_MS;
        if (next && limit-age>LMX_WWM_TRY_MS) limit=age+LMX_WWM_TRY_MS;
        fd=lmx_wwm_try(a,start,limit,cancel);
        if (fd!=LMX_WWM_INVALID) {
            lmx_wwm_hint(host,port,NULL,a);
            break;
        }
        a=next;
    }
    freeaddrinfo(list);
    return fd;
}
#endif
