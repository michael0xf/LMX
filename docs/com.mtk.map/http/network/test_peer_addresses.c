/* Build from the repository root, e.g.
   cc -std=c99 -D_GNU_SOURCE -I lmx-dev/libraries/wwm \
      docs/com.mtk.map/http/network/test_peer_addresses.c -o test-peer
   With Windows TinyCC add -lws2_32, with Linux TinyCC link libatomic.
   Only loopback sockets are used. */
#include <port_wwm_addr.h>
#include <stdlib.h>
#ifdef _WIN32
#include <windows.h>
typedef SOCKET TestSocket;
#else
#include <errno.h>
#include <poll.h>
typedef int TestSocket;
#endif

#define CHECK(e) do { if (!(e)) { fprintf(stderr,"failed at %d: %s\n",__LINE__,#e); exit(1); } } while (0)

static struct sockaddr_in6 v6;
static LmxWwmAddress first;
static int only6, resolutions, attempts, silent, waiting, waited;

/* Supply ::1 first even on machines whose resolver sorts IPv4 first.
   The second result still uses the system resolver on a numeric literal. */
static LmxWwmAddress *resolve_pair(const char *host,int port) {
    CHECK(!strcmp(host,"localhost") && port==ntohs(v6.sin6_port));
    ++resolutions;
    first.ai_family=AF_INET6;
    first.ai_addr=(struct sockaddr *)&v6;
    first.ai_addrlen=sizeof v6;
    first.ai_next=only6?NULL:lmx_wwm_resolve("127.0.0.1",port);
    CHECK(only6 || first.ai_next);
    return &first;
}

static void release_pair(LmxWwmAddress *a) {
    CHECK(a==&first);
    if (a->ai_next) freeaddrinfo(a->ai_next);
}

static int try_address(TestSocket fd,const struct sockaddr *ip,int size) {
    int ipv6=ip->sa_family==AF_INET6;
    attempts=attempts*10+(ipv6?6:4);
    if (!silent || !ipv6) return connect(fd,ip,size);
    /* Simulate a SYN with no answer, without sending to an outside host. */
    waiting=1;
#ifdef _WIN32
    WSASetLastError(WSAEWOULDBLOCK);
#else
    errno=EINPROGRESS;
#endif
    return -1;
}

#ifdef _WIN32
static int wait_socket(int n,fd_set *r,fd_set *w,fd_set *e,struct timeval *span) {
    if (!waiting) return select(n,r,w,e,span);
    waiting=0;
    waited=span->tv_sec*1000+span->tv_usec/1000;
    CHECK(waited>0 && waited<=300);
    Sleep(waited);
    return 0;
}
#define select wait_socket
#else
static int wait_socket(struct pollfd *p,nfds_t n,int ms) {
    if (!waiting) return poll(p,n,ms);
    waiting=0;
    waited=ms;
    CHECK(waited>0 && waited<=300);
    return poll(NULL,0,ms);
}
#define poll wait_socket
#endif
#define lmx_wwm_resolve resolve_pair
#define freeaddrinfo release_pair
#define connect try_address
#include <port_wwm_connect.h>
#undef connect
#undef freeaddrinfo
#undef lmx_wwm_resolve
#ifdef _WIN32
#undef select
#else
#undef poll
#endif

static void exchange(TestSocket listener,int order) {
    uint32_t start=lmx_wwm_ms();
    int before=resolutions;
    attempts=0;
    TestSocket fd=lmx_wwm_connect("localhost",ntohs(v6.sin6_port),start,NULL);
    CHECK(fd!=LMX_WWM_INVALID && lmx_wwm_ms()-start<1500);
    CHECK(resolutions==before+1 && attempts==order);
    /* No extra probe: the first connection contains our byte. */
    CHECK(send(fd,"X",1,0)==1);
    CHECK(lmx_wwm_wait(listener,0,start,2000,NULL));
    TestSocket incoming=accept(listener,NULL,NULL);
    CHECK(incoming!=LMX_WWM_INVALID && lmx_wwm_wait(incoming,0,start,2000,NULL));
    char c=0;
    CHECK(recv(incoming,&c,1,0)==1 && c=='X');
    lmx_wwm_close(incoming);
    lmx_wwm_close(fd);
}

int main(void) {
#ifdef _WIN32
    WSADATA data;
    CHECK(!WSAStartup(MAKEWORD(2,2),&data));
    int size;
#else
    socklen_t size;
#endif
    TestSocket a=socket(AF_INET,SOCK_STREAM,0), b=socket(AF_INET6,SOCK_STREAM,0);
    CHECK(a!=LMX_WWM_INVALID && b!=LMX_WWM_INVALID);
    struct sockaddr_in v4={0};
    v4.sin_family=AF_INET;
    v6.sin6_family=AF_INET6;
#ifdef __APPLE__
    v4.sin_len=sizeof v4;
    v6.sin6_len=sizeof v6;
#endif
    CHECK(lmx_wwm_host("localhost",NULL)==1);
    CHECK(inet_pton(AF_INET,"127.0.0.1",&v4.sin_addr)==1);
    CHECK(inet_pton(AF_INET6,"::1",&v6.sin6_addr)==1);
    CHECK(!bind(a,(struct sockaddr *)&v4,sizeof v4));
    size=sizeof v4;
    CHECK(!getsockname(a,(struct sockaddr *)&v4,&size));
    v6.sin6_port=v4.sin_port;
    CHECK(!bind(b,(struct sockaddr *)&v6,sizeof v6));
    CHECK(!listen(a,4));
    exchange(a,64);  /* ::1 closed, IPv4 listening */
    exchange(a,4);   /* prefer the previous success */
    CHECK(!listen(b,4));
    only6=1;
    exchange(b,6);   /* no IPv4 in the fresh answer */
    only6=0;
    silent=1;
    exchange(a,64);  /* preferred IPv6 goes silent */
    CHECK(waited>0 && !waiting);
    exchange(a,4);
    lmx_wwm_close(b);
    lmx_wwm_close(a);
#ifdef _WIN32
    WSACleanup();
#endif
    puts("PASS closed and silent first address, fresh list, preference and one connection");
    return 0;
}
