#ifndef LMX_TREE_ASYNC_H
#define LMX_TREE_ASYNC_H
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <port_wwm_addr.h>

#ifdef _WIN32
#include <port_tree_client.h>
typedef LONG LmxHopFlag;
static int lmx_hop_load(LmxHopFlag *p) { return InterlockedCompareExchange(p,0,0); }
static int lmx_hop_set(LmxHopFlag *p,int v) { return InterlockedExchange(p,v); }
static uint32_t lmx_hop_ms(void) { return GetTickCount(); }
#else
#include <errno.h>
#include <fcntl.h>
#include <poll.h>
#include <pthread.h>
#include <strings.h>
#include <sys/socket.h>
#include <time.h>
#include <unistd.h>

typedef unsigned int LmxHopFlag;
#ifdef __TINYC__
/* Same libatomic entry points as the generated runtime. */
unsigned int __atomic_load_4(void *,int);
unsigned int __atomic_exchange_4(void *,unsigned int,int);
static int lmx_hop_load(LmxHopFlag *p) { return __atomic_load_4(p,2); }
static int lmx_hop_set(LmxHopFlag *p,int v) { return __atomic_exchange_4(p,v,4); }
#else
static int lmx_hop_load(LmxHopFlag *p) { return __atomic_load_n(p,__ATOMIC_ACQUIRE); }
static int lmx_hop_set(LmxHopFlag *p,int v) { return __atomic_exchange_n(p,v,__ATOMIC_ACQ_REL); }
#endif
static uint32_t lmx_hop_ms(void) {
    struct timespec now;
    clock_gettime(CLOCK_MONOTONIC,&now);
    return (uint32_t)now.tv_sec*1000u + (uint32_t)now.tv_nsec/1000000u;
}
#endif

enum {
    LMX_HOP_SLOTS=16, LMX_HOP_PER_PEER=4, LMX_HOP_MS=4000,
    LMX_HOP_HEADER=16384, LMX_HOP_BODY=224*1024
};

/* Each slot has two users: the event loop and one detached worker. Only
   copied wire data crosses this boundary. Neither user waits for the other.
   A resolver still running after drop keeps its slot until it returns. */
typedef struct {
    LmxHopFlag active, done, released;
    uint32_t started;
    char host[256];
    int port, ipv6;
    char *frame, *answer;
} LmxHop;

static uint32_t lmx_hop_age(LmxHop *job) {
    return lmx_hop_ms()-job->started;
}

static void lmx_hop_release(LmxHop *job) {
    if (lmx_hop_set(&job->released,1)) {
        free(job->frame);
        free(job->answer);
        lmx_hop_set(&job->active,0);
    }
}

#ifndef _WIN32
/* The http.lm2 server closes after one response. Read through EOF so a
   second response or a longer body cannot be mistaken for a valid frame. */
static char *lmx_hop_body(char *text,size_t size) {
    char *end=strstr(text,"\r\n\r\n"), *line=text;
    size_t length=0;
    int media=0, closing=0;
    if (!end || (size_t)(end+4-text)>LMX_HOP_HEADER) return NULL;
    while (line<=end) {
        char *next=strstr(line,"\r\n");
        if (!next || next>end) return NULL;
        for (char *p=line;p<next;++p)
            if ((unsigned char)*p<32 || (unsigned char)*p>126) return NULL;
        *next=0;
        if (line==text) {
            if (strncmp(line,"HTTP/1.1 200 ",13)) return NULL;
        } else {
            char *value=strchr(line,':');
            if (!value || value==line) return NULL;
            *value++=0;
            if (strspn(line,"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-")!=strlen(line))
                return NULL;
            while (*value==' ') ++value;
            if (!strcasecmp(line,"Content-Length")) {
                if (length || !*value) return NULL;
                for (;*value;++value) {
                    if (*value<'0' || *value>'9') return NULL;
                    length=length*10+(*value-'0');
                    if (length>LMX_HOP_BODY) return NULL;
                }
                if (!length) return NULL;
            } else if (!strcasecmp(line,"Content-Type")) {
                if (media++ || strcasecmp(value,"application/lmx")) return NULL;
            } else if (!strcasecmp(line,"Connection")) {
                if (closing++ || strcasecmp(value,"close")) return NULL;
            } else if (!strcasecmp(line,"Transfer-Encoding") || !strcasecmp(line,"Upgrade"))
                return NULL;
        }
        line=next+2;
    }
    if (!media || !length || length!=size-(size_t)(end+4-text)) return NULL;
    char *body=malloc(length+1);
    if (body) memcpy(body,end+4,length+1);
    return body;
}

/* All limits are measured from start, including resolution and connect. */
static int lmx_hop_ready(LmxHop *job,int fd,short events,uint32_t limit) {
    struct pollfd p={fd,events,0};
    for (;;) {
        uint32_t age=lmx_hop_age(job);
        if (age>=limit || lmx_hop_load(&job->released)) return 0;
        int n=poll(&p,1,(int)(limit-age));
        if (n<0 && errno==EINTR) continue;
        return n>0 && !(p.revents&POLLNVAL) && lmx_hop_age(job)<limit &&
               !lmx_hop_load(&job->released);
    }
}

static int lmx_hop_connect(LmxHop *job,const LmxWwmAddress *a) {
    int fd=socket(a->ai_family,SOCK_STREAM,0);
    if (fd<0) return -1;
    if (fcntl(fd,F_SETFD,FD_CLOEXEC)<0 || fcntl(fd,F_SETFL,O_NONBLOCK)<0) goto fail;
#ifdef SO_NOSIGPIPE
    int yes=1;
    if (setsockopt(fd,SOL_SOCKET,SO_NOSIGPIPE,&yes,sizeof yes)) goto fail;
#endif
    if (connect(fd,a->ai_addr,a->ai_addrlen)) {
        if (errno!=EINPROGRESS) goto fail;
        int error=0;
        socklen_t n=sizeof error;
        uint32_t limit=lmx_hop_age(job)+1000;
        if (!a->ai_next || limit>LMX_HOP_MS) limit=LMX_HOP_MS;
        if (!lmx_hop_ready(job,fd,POLLOUT,limit) ||
            getsockopt(fd,SOL_SOCKET,SO_ERROR,&error,&n) || error) goto fail;
    }
    return fd;
fail:
    close(fd);
    return -1;
}

static int lmx_hop_write(LmxHop *job,int fd,const char *text,int *sent) {
    size_t left=strlen(text);
    int flags=0;
#ifdef MSG_NOSIGNAL
    flags=MSG_NOSIGNAL;
#endif
    while (left && lmx_hop_ready(job,fd,POLLOUT,LMX_HOP_MS)) {
        ssize_t n=send(fd,text,left,flags);
        if (n<0 && (errno==EINTR || errno==EAGAIN || errno==EWOULDBLOCK)) continue;
        if (n<=0) return 0;
        *sent=1;
        text+=n;
        left-=n;
    }
    return left==0;
}

static char *lmx_hop_read(LmxHop *job,int fd) {
    const size_t cap=LMX_HOP_HEADER+LMX_HOP_BODY+1;
    size_t used=0;
    char *text=malloc(cap), *answer=NULL;
    if (!text) return NULL;
    while (used<cap && lmx_hop_ready(job,fd,POLLIN,LMX_HOP_MS)) {
        ssize_t n=recv(fd,text+used,cap-used,0);
        if (n<0 && (errno==EINTR || errno==EAGAIN || errno==EWOULDBLOCK)) continue;
        if (n<0 || memchr(text+used,0,n)) break;
        if (!n) {
            text[used]=0;
            answer=lmx_hop_body(text,used);
            break;
        }
        used+=n;
    }
    free(text);
    return answer;
}

static char *lmx_hop_http(LmxHop *job) {
    char header[512], *answer=NULL;
    int sent=0;
    int n=snprintf(header,sizeof header,
        "POST /wwm HTTP/1.1\r\nHost: %s%s%s:%d\r\nAuthorization: Bearer v1\r\n"
        "Content-Type: application/lmx\r\nContent-Length: %zu\r\nConnection: close\r\n\r\n",
        job->ipv6?"[":"",job->host,job->ipv6?"]":"",job->port,strlen(job->frame));
    if (n<0 || (size_t)n>=sizeof header) return NULL;
    LmxWwmAddress *list=lmx_wwm_resolve(job->host,job->port);
    if (!list) return NULL;
    /* Once any byte has left this process, never repeat this operation. */
    for (LmxWwmAddress *a=list;a && !sent;a=a->ai_next) {
        if (lmx_hop_age(job)>=LMX_HOP_MS || lmx_hop_load(&job->released)) break;
        if (!lmx_wwm_destination(a)) continue;
        int fd=lmx_hop_connect(job,a);
        if (fd<0) continue;
        if (lmx_hop_write(job,fd,header,&sent) && lmx_hop_write(job,fd,job->frame,&sent))
            answer=lmx_hop_read(job,fd);
        close(fd);
    }
    freeaddrinfo(list);
    return answer;
}
#endif

#ifdef _WIN32
static DWORD WINAPI lmx_hop_worker(void *data) {
#else
static void *lmx_hop_worker(void *data) {
#endif
    LmxHop *job=data;
    char *answer=NULL;
    if (!lmx_hop_load(&job->released) && lmx_hop_age(job)<LMX_HOP_MS) {
#ifdef _WIN32
        answer=lmx_tree_http(job->host,job->port,"v1",job->frame);
#else
        answer=lmx_hop_http(job);
#endif
    }
    if (answer && (lmx_hop_age(job)>=LMX_HOP_MS || strlen(answer)>LMX_HOP_BODY)) {
        free(answer);
        answer=NULL;
    }
    job->answer=answer;
    lmx_hop_set(&job->done,1);
    lmx_hop_release(job);
    return 0;
}

static int lmx_hop_spawn(LmxHop *job) {
#ifdef _WIN32
    HANDLE thread=CreateThread(NULL,0,lmx_hop_worker,job,0,NULL);
    if (!thread) return 0;
    CloseHandle(thread);
    return 1;
#else
    pthread_t thread;
    pthread_attr_t attr;
    if (pthread_attr_init(&attr)) return 0;
    int ok=!pthread_attr_setdetachstate(&attr,PTHREAD_CREATE_DETACHED) &&
           !pthread_create(&thread,&attr,lmx_hop_worker,job);
    pthread_attr_destroy(&attr);
    return ok;
#endif
}

static void *lmx_hop_start(const char *ip,int port,const char *frame) {
    static LmxHop slots[LMX_HOP_SLOTS];
    static LmxHopFlag reserving;
    LmxHop *job=NULL;
    int count=0;
    char host[256];
    int kind=lmx_wwm_host(ip,host);
    if (!kind || port<1 || port>65535 || !frame || !*frame) return NULL;
    size_t n=strlen(frame);
    if (n>131072 || lmx_hop_set(&reserving,1)) return NULL;
    for (int i=0;i<LMX_HOP_SLOTS;++i) {
        LmxHop *p=&slots[i];
        if (!lmx_hop_load(&p->active)) job=p;
        else if (p->port==port && !strcmp(p->host,host)) ++count;
    }
    if (count>=LMX_HOP_PER_PEER) job=NULL;
    if (job) {
        strcpy(job->host,host);
        job->port=port;
        job->ipv6=kind==6;
        lmx_hop_set(&job->active,1);
    }
    lmx_hop_set(&reserving,0);
    if (!job) return NULL;
    job->started=lmx_hop_ms();
    job->answer=NULL;
    job->frame=malloc(n+1);
    if (job->frame) {
        memcpy(job->frame,frame,n+1);
        lmx_hop_set(&job->done,0);
        lmx_hop_set(&job->released,0);
        if (lmx_hop_spawn(job)) return job;
        free(job->frame);
    }
    lmx_hop_set(&job->active,0);
    return NULL;
}

/* One caller owns the handle. Take transfers a malloc buffer at most
   once. Drop is mandatory even after take and invalidates the handle. */
static int lmx_hop_poll(void *task) {
    LmxHop *job=task;
    if (!job) return -1;
    if (lmx_hop_load(&job->done)) return job->answer ? 1 : -1;
    return lmx_hop_age(job)>=LMX_HOP_MS ? -1 : 0;
}
static char *lmx_hop_take(void *task) {
    LmxHop *job=task;
    if (lmx_hop_poll(job)!=1) return NULL;
    char *answer=job->answer;
    job->answer=NULL;
    return answer;
}
static void lmx_hop_drop(void *task) {
    if (task) lmx_hop_release(task);
}
#endif
