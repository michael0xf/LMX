#ifndef LMX_TREE_ASYNC_H
#define LMX_TREE_ASYNC_H
#include <port_wwm_http.h>
#ifndef _WIN32
#include <pthread.h>
#endif

enum {
    LMX_HOP_SLOTS=16, LMX_HOP_PER_PEER=4, LMX_HOP_MS=4000, LMX_HOP_BODY=224*1024
};

/* Each slot has two users: the event loop and one detached worker. Only
   copied wire data crosses this boundary. Neither user waits for the other.
   A resolver still running after drop keeps its slot until it returns. */
typedef struct {
    LmxWwmFlag active, done;
    LmxWwmTransfer op;
    char host[256];
    int port, ipv6;
    char *frame, *answer;
} LmxHop;

static int lmx_hop_expired(LmxHop *job) {
    if (lmx_wwm_load(&job->op.sending))
        return lmx_wwm_ms()-job->op.connected>=LMX_HOP_MS;
    return lmx_wwm_ms()-job->op.start>=LMX_WWM_DIAL_MS;
}

static void lmx_hop_release(LmxHop *job) {
    if (lmx_wwm_set(&job->op.released,1)) {
        free(job->frame);
        free(job->answer);
        lmx_wwm_set(&job->active,0);
    }
}

#ifdef _WIN32
static DWORD WINAPI lmx_hop_worker(void *data) {
#else
static void *lmx_hop_worker(void *data) {
#endif
    LmxHop *job=data;
    char *answer=NULL;
    if (!lmx_wwm_load(&job->op.released) && !lmx_hop_expired(job))
        answer=lmx_wwm_http(&job->op,job->host,job->ipv6,job->port,"v1",job->frame,
                            LMX_HOP_MS,LMX_HOP_BODY);
    if (answer && lmx_hop_expired(job)) {
        free(answer);
        answer=NULL;
    }
    job->answer=answer;
    lmx_wwm_set(&job->done,1);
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
    static LmxWwmFlag reserving;
    LmxHop *job=NULL;
    int count=0;
    char host[256];
    int kind=lmx_wwm_host(ip,host);
    if (!kind || port<1 || port>65535 || !frame || !*frame) return NULL;
    size_t n=strlen(frame);
    if (n>131072 || lmx_wwm_set(&reserving,1)) return NULL;
    for (int i=0;i<LMX_HOP_SLOTS;++i) {
        LmxHop *p=&slots[i];
        if (!lmx_wwm_load(&p->active)) job=p;
        else if (p->port==port && !strcmp(p->host,host)) ++count;
    }
    if (count>=LMX_HOP_PER_PEER) job=NULL;
    if (job) {
        strcpy(job->host,host);
        job->port=port;
        job->ipv6=kind==6;
        lmx_wwm_set(&job->active,1);
    }
    lmx_wwm_set(&reserving,0);
    if (!job) return NULL;
    job->op.start=lmx_wwm_ms();
    lmx_wwm_set(&job->op.sending,0);
    job->answer=NULL;
    job->frame=malloc(n+1);
    if (job->frame) {
        memcpy(job->frame,frame,n+1);
        lmx_wwm_set(&job->done,0);
        lmx_wwm_set(&job->op.released,0);
        if (lmx_hop_spawn(job)) return job;
        free(job->frame);
    }
    lmx_wwm_set(&job->active,0);
    return NULL;
}

/* One caller owns the handle. Take transfers a malloc buffer at most
   once. Drop is mandatory even after take and invalidates the handle. */
static int lmx_hop_poll(void *task) {
    LmxHop *job=task;
    if (!job) return -1;
    if (lmx_wwm_load(&job->done)) return job->answer ? 1 : -1;
    return lmx_hop_expired(job) ? -1 : 0;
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
