/* One connected TCP stream per WASM instance. The embedding process chooses
 * the endpoint. The guest cannot initiate any other network connection. */
#include "network.h"
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <curl/curl.h>

__attribute__((import_module("lmx_transfer"),import_name("io")))
extern int transfer_io(int op, void *data, size_t n, int arg);
enum { PEER, LOCAL, WRITE, READ, WAIT, NODELAY, KEEPALIVE };
enum { STREAM = 17, IPV6_PROBE = 18 };
static int family, connected;
static int failure(int e) { errno=e; return -1; }

static int address(struct sockaddr_storage *slot, int remote) {
    char host[64] = {0};
    int port=transfer_io(remote ? PEER : LOCAL, host, sizeof(host)-1, 0);
    if(port<1 || port>65535)return failure(EIO);
    memset(slot,0,sizeof(*slot));
    struct sockaddr_in *v4=(void*)slot;
    struct sockaddr_in6 *v6=(void*)slot;
    if(inet_pton(AF_INET,host,&v4->sin_addr)==1){
        v4->sin_port=htons(port);
        v4->sin_family=AF_INET;
        return sizeof(*v4);
    }
    if(inet_pton(AF_INET6,host,&v6->sin6_addr)==1){
        v6->sin6_port=htons(port);
        v6->sin6_family=AF_INET6;
        return sizeof(*v6);
    }
    return failure(EAFNOSUPPORT);
}

int wt_socket(int domain,int type,int protocol) {
    type &= ~(SOCK_NONBLOCK|SOCK_CLOEXEC);
    if(domain==AF_INET6 && type==SOCK_DGRAM) {
        struct sockaddr_storage peer;
        return address(&peer,1)>0 && peer.ss_family==AF_INET6 ?
            IPV6_PROBE : failure(EAFNOSUPPORT);
    }
    if(type!=SOCK_STREAM || (domain!=AF_INET && domain!=AF_INET6))
        return failure(EPROTONOSUPPORT);
    if(family)return failure(EMFILE);
    family=domain;
    return STREAM;
}

int closesocket(int fd) {
    if(fd==IPV6_PROBE)return 0;
    if(fd!=STREAM)return failure(EBADF);
    family=0;
    return 0;
}

int wt_flags(int fd,int cmd,int flags) {
    if(fd!=STREAM)return failure(EBADF);
    if(cmd==F_GETFL)return O_NONBLOCK;
    if(cmd==F_SETFL && (flags&O_NONBLOCK))return 0;
    return failure(EINVAL);
}

int wt_lookup(const char *host,const char *service,const struct addrinfo *hints,struct addrinfo **out) {
    /* The hostname was resolved by the trusted caller before entering WASM. */
    if(!host)return EAI_NONAME;
    struct sockaddr_storage storage;
    int size=address(&storage,1);
    if(size<0 || (hints && hints->ai_family && hints->ai_family!=storage.ss_family))
        return EAI_NONAME;
    struct addrinfo *ai=calloc(1,sizeof(*ai)+sizeof(storage)+strlen(host)+1);
    if(!ai)return EAI_MEMORY;
    ai->ai_family=storage.ss_family;
    ai->ai_socktype=SOCK_STREAM;
    ai->ai_protocol=IPPROTO_TCP;
    ai->ai_addrlen=size;
    ai->ai_addr=(struct sockaddr*)(ai+1);
    memcpy(ai->ai_addr,&storage,size);
    ai->ai_canonname=(char*)(ai+1)+sizeof(storage);
    strcpy(ai->ai_canonname,host);
    *out=ai;
    return 0;
}

int wt_bind(int fd,const struct sockaddr *addr,socklen_t size) {
    return failure(EOPNOTSUPP);
}

int wt_connect(int fd,const struct sockaddr *addr,socklen_t size) {
    struct sockaddr_storage peer;
    int n=address(&peer,1);
    if(connected || fd!=STREAM || n<0 || size<n || family!=peer.ss_family ||
       addr->sa_family!=peer.ss_family)return failure(ECONNREFUSED);
    if(family==AF_INET){
        const struct sockaddr_in *a=(const void*)addr, *b=(const void*)&peer;
        if(a->sin_port!=b->sin_port || a->sin_addr.s_addr!=b->sin_addr.s_addr)
            return failure(ECONNREFUSED);
    }else{
        const struct sockaddr_in6 *a=(const void*)addr, *b=(const void*)&peer;
        if(a->sin6_port!=b->sin6_port || memcmp(&a->sin6_addr,&b->sin6_addr,16))
            return failure(ECONNREFUSED);
    }
    connected=1;
    return 0;
}

int wt_getname(int fd,struct sockaddr *addr,socklen_t *size,int remote) {
    if(fd!=STREAM || !connected)return failure(ENOTCONN);
    struct sockaddr_storage storage;
    int n=address(&storage,remote);
    if(n<0)return -1;
    memcpy(addr,&storage,*size<(socklen_t)n ? *size : (socklen_t)n);
    *size=n;
    return 0;
}

int wt_getsockopt(int fd,int level,int key,void *value,socklen_t *size) {
    if(fd!=STREAM || level!=SOL_SOCKET || key!=SO_ERROR || *size<sizeof(int))
        return failure(ENOPROTOOPT);
    *(int*)value=connected ? 0 : ENOTCONN;
    *size=sizeof(int);
    return 0;
}

int wt_setsockopt(int fd,int level,int key,const void *value,socklen_t size) {
    if(fd!=STREAM || size<sizeof(int))return failure(EINVAL);
    if(level==IPPROTO_TCP && key==TCP_NODELAY)
        return transfer_io(NODELAY,NULL,0,*(const int*)value);
    if(level==SOL_SOCKET && key==SO_KEEPALIVE)
        return transfer_io(KEEPALIVE,NULL,0,*(const int*)value);
    return failure(ENOPROTOOPT);
}

ssize_t wt_send(int fd,const void *data,size_t n,int flags) {
    if(fd!=STREAM || !connected)return failure(ENOTCONN);
    int r=transfer_io(WRITE,(void*)data,n,0);
    return r<0 ? failure(EIO) : r;
}

ssize_t wt_recv(int fd,void *data,size_t n,int flags) {
    if(fd!=STREAM || !connected)return failure(ENOTCONN);
    int r=transfer_io(READ,data,n,!!(flags & MSG_PEEK));
    return r<0 ? failure(r==-2 ? EAGAIN : EIO) : r;
}

int wt_select(int nfds,fd_set *rd,fd_set *wr,fd_set *ex,struct timeval *tv) {
    int read=rd && FD_ISSET(STREAM,rd), write=wr && FD_ISSET(STREAM,wr);
    int ms=tv && tv->tv_sec<10 ? (int)(tv->tv_sec*1000+tv->tv_usec/1000) : 10000;
    if(rd)FD_ZERO(rd);
    if(wr)FD_ZERO(wr);
    if(ex)FD_ZERO(ex);
    if(!read && !write) {
        struct timespec t={ms/1000,(ms%1000)*1000000};
        if(ms>0)nanosleep(&t,0);
        return 0;
    }
    int r=read ? transfer_io(WAIT,NULL,0,write ? 0 : ms) : 0;
    if(r<0)return failure(EIO);
    if(r>0)FD_SET(STREAM,rd);
    if(write)FD_SET(STREAM,wr);
    return (r>0)+write;
}

static struct curl_blob trust;
void wt_set_ca(char *pem,unsigned size) { trust=(struct curl_blob){pem,size,CURL_BLOB_COPY}; }

CURLcode wt_configure(CURL *curl) {
    CURLcode status=curl_easy_setopt(curl,CURLOPT_FAILONERROR,1L);
    if(status==CURLE_OK)status=curl_easy_setopt(curl,CURLOPT_TIMEOUT_MS,10000L);
    if(status==CURLE_OK && trust.len)status=curl_easy_setopt(curl,CURLOPT_CAINFO_BLOB,&trust);
    return status;
}
