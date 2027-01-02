/* A bounded two-lane pthread subset for the three kernels in kernels.c.
 * Node starts two workers with the same WebAssembly.Memory and a separate
 * stack pointer per instance. No caller-supplied function pointers. */
#include <errno.h>
#include <stdint.h>
#include <pthread.h>
#include <stdlib.h>
#include <stdatomic.h>

typedef _Atomic(int) word;
enum { IDLE, RUNNING, DONE, STOP };
struct task {
    word state;
    void *(*start)(void *);
    void *arg, *result;
};
static struct task lanes[2];
static _Alignas(16) unsigned char stacks[2][1024*1024];
static word executed;
static word heap;
static void sleep_on(word *p, int value) {
    __builtin_wasm_memory_atomic_wait32((int *)p, value, -1LL);
}
static void wake(word *p, int count) {
    __builtin_wasm_memory_atomic_notify((int *)p, count);
}
uintptr_t stack_top(int lane) {
    return (uintptr_t)(stacks[lane] + sizeof(stacks[lane]));
}
void serve(int lane) {
    struct task *job = lanes+lane;
    for (;;) {
        int state = atomic_load(&job->state);
        if (state == STOP) return;
        if (state != RUNNING) { sleep_on(&job->state, state); continue; }
        job->result = job->start(job->arg);
        atomic_fetch_or(&executed, 1 << lane);
        atomic_store(&job->state, DONE);
        wake(&job->state,1);
    }
}
int stop_pool(void) {
    for (int i=0;i<2;++i) {
        atomic_store(&lanes[i].state, STOP);
        wake(&lanes[i].state,1);
    }
    return atomic_load(&executed);
}
// Only the coordinator creates/joins jobs. Both calls are synchronous.
int pool_create(pthread_t *id,const pthread_attr_t *attr, void *(*f)(void*),void *arg) {
    if (attr) return ENOTSUP;
    for (int i=0;i<2;++i) {
        struct task *job=lanes+i;
        if (atomic_load(&job->state)!=IDLE) continue;
        job->start=f; job->arg=arg;
        *id=(pthread_t)job;
        atomic_store(&job->state,RUNNING);
        wake(&job->state,1);
        return 0;
    }
    return EAGAIN;
}
int pool_join(pthread_t id, void **out) {
    struct task *job=(struct task*)id;
    while (atomic_load(&job->state)==RUNNING) sleep_on(&job->state,RUNNING);
    if (atomic_load(&job->state)!=DONE) return EINVAL;
    if (out) *out=job->result;
    atomic_store(&job->state,IDLE);
    return 0;
}

static void lock(word *p) { while (atomic_exchange(p,1)) sleep_on(p,1); }
static void unlock(word *p) { atomic_store(p,0); wake(p,1); }
int pool_lock(pthread_mutex_t *p) { lock((word*)p); return 0; }
int pool_unlock(pthread_mutex_t *p) { unlock((word*)p); return 0; }
int pool_wait(pthread_cond_t *c,pthread_mutex_t *m) {
    int seq=atomic_load((word*)c);
    pool_unlock(m);
    sleep_on((word*)c,seq);
    return pool_lock(m);
}
int pool_broadcast(pthread_cond_t *c) {
    atomic_fetch_add((word*)c,1);
    wake((word*)c,2);
    return 0;
}
// WASI libc is single-threaded. Serialize allocations made by the kernels.
void *pool_malloc(size_t n) { lock(&heap); void *v=malloc(n); unlock(&heap); return v; }
void *pool_calloc(size_t n,size_t m) { lock(&heap); void *v=calloc(n,m); unlock(&heap); return v; }
void *pool_realloc(void *p,size_t n) { lock(&heap); void *v=realloc(p,n); unlock(&heap); return v; }
void pool_free(void *p) { lock(&heap); free(p); unlock(&heap); }
