/* FreeDOS / DJGPP, one 386 CPU. Compile this file without coverage.
   GCC inserts trace_pc edges only in generated LMX code. Thus time slicing
   cannot interrupt DOS, libc, the allocator or this scheduler. */
#include "pthread.h"
#include "sched.h"
#include <dos.h>
#include <dpmi.h>
#include <setjmp.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#ifdef LMX_DOS_FULL_THREADS
#include "semaphore.h"
#endif

/* DJGPP's stackavail() and exception handler consult these crt0 symbols. */
extern uintptr_t __djgpp_stack_limit, __djgpp_stack_top;

enum state { RUNNING, SLEEPING, CONDITION, LOCK, FINISHED, JOIN };
struct lmx_carrier {
    pthread_t next, prev;
    pthread_attr_t stack;
    jmp_buf cpu;
    union {
        unsigned char regs[108];
        unsigned short control;
    } x87;
    int saved_errno, saved_doserrno;
    void *(*entry)(void *);
    void *arg;
    void **tls;
    unsigned keys;
    enum state state;
    int detached;
#ifdef LMX_DOS_FULL_THREADS
    pthread_t joiner;
    void *result;
    char name[16];
#endif
    pthread_mutex_t *mutex;
    pthread_cond_t *cond;
    uclock_t wake;
    int reason;
};

static struct lmx_carrier first = { .next = &first, .prev = &first };
static pthread_t current = &first;
static pthread_t retired;
static unsigned keys;
#ifdef LMX_DOS_FULL_THREADS
static struct key_entry { int valid; void (*destroy)(void *); } *slots;
#endif
static uclock_t quantum_end;
static unsigned sample;

/* uclock() has a finite midnight rollover counter. Continue counting
   from the previous high water mark on a backward jump, so old deadlines
   are not stalled for the next day. */
static uclock_t monotonic(void)
{
    static uclock_t base, last;
    uclock_t t = uclock() + base;
    if (t < last) {
        base += last - t;
        t = last;
    }
    return last = t;
}

/* Round a deadline up so a positive wait never becomes a zero-tick wait. */
static uclock_t ticks(const struct timespec *t)
{
    return (uclock_t)t->tv_sec * UCLOCKS_PER_SEC +
           ((uclock_t)t->tv_nsec * UCLOCKS_PER_SEC + 999999999) / 1000000000;
}

int clock_gettime(int clock_id, struct timespec *out)
{
#ifdef LMX_DOS_FULL_THREADS
    if (clock_id == CLOCK_REALTIME && out) {
        struct timeval now;
        if (gettimeofday(&now, NULL)) return -1;
        out->tv_sec = now.tv_sec;
        out->tv_nsec = now.tv_usec * 1000L;
        return 0;
    }
#endif
    if (clock_id != CLOCK_MONOTONIC || !out) { errno = EINVAL; return -1; }
    uclock_t t = monotonic();
    out->tv_sec = t / UCLOCKS_PER_SEC;
    out->tv_nsec = (t % UCLOCKS_PER_SEC) * 1000000000 / UCLOCKS_PER_SEC;
    return 0;
}

/* Reclaim on a different stack. A child that returned before detach
   keeps its descriptor valid until the creator actually detaches it. */
static void release(pthread_t t)
{
    t->prev->next = t->next;
    t->next->prev = t->prev;
    free(t->tls);
    free(t->stack.base);
    free(t);
}

static void resumed(void)
{
    if (retired) {
        release(retired);
        retired = NULL;
    }
    errno = current->saved_errno;
    _doserrno = current->saved_doserrno;
}

static pthread_t choose(void)
{
    for (;;) {
        uclock_t now = monotonic();
        pthread_t t = current;
        do {
            t = t->next;
            if ((t->state == SLEEPING || t->state == CONDITION) && now >= t->wake) {
                if (t->state == CONDITION) {
                    --t->cond->waiting;
                    t->reason = ETIMEDOUT;
                }
                t->state = RUNNING;
            }
            if (t->state == RUNNING) {
                quantum_end = now + UCLOCKS_PER_SEC / 250;
                return t;
            }
        } while (t != current);
        __dpmi_yield();
    }
}

/* libemu covers control words but not every x87 context opcode. All
   switches happen at C function calls, where the x87 operand stack is
   empty. Keep the rounding and precision controls on a bare 386 too. */
static void save_x87(pthread_t t)
{
    if (_8087) __asm__ volatile ("fnsave %0; fwait" : "=m" (t->x87.regs));
    else __asm__ volatile ("fnstcw %0" : "=m" (t->x87.control));
}

static void restore_x87(pthread_t t)
{
    if (_8087) __asm__ volatile ("frstor %0" : : "m" (t->x87.regs));
    else __asm__ volatile ("fldcw %0" : : "m" (t->x87.control));
}

static void schedule(void)
{
    current->saved_errno = errno;
    current->saved_doserrno = _doserrno;
    pthread_t next = choose();
    if (next == current) { resumed(); return; }
    if (setjmp(current->cpu) == 0) {
        save_x87(current);
        if (current->state == FINISHED && current->detached) retired = current;
        current = next;
        __djgpp_stack_limit = (uintptr_t)current->stack.base;
        __djgpp_stack_top = __djgpp_stack_limit + current->stack.bytes;
        restore_x87(current);
        longjmp(current->cpu, 1);
    }
    resumed();
}

/* -fsanitize-coverage=trace-pc on the LMX translation unit supplies a
   compiler edge even for a compute-only loop with no explicit yields.
   Avoid a timer port read on every edge and while only the root exists. */
void __sanitizer_cov_trace_pc(void)
{
    if (first.next == &first || (++sample & 255u)) return;
    int saved = errno, dos = _doserrno;
    if (monotonic() >= quantum_end) schedule();
    errno = saved;
    _doserrno = dos;
}

int sched_yield(void)
{
    if (first.next != &first) schedule();
    else __dpmi_yield();
    return 0;
}

int nanosleep(const struct timespec *interval, struct timespec *remaining)
{
    if (!interval || (unsigned long)interval->tv_nsec >= 1000000000UL) {
        errno = EINVAL;
        return -1;
    }
    current->wake = monotonic() + ticks(interval);
    current->state = SLEEPING;
    schedule();
    if (remaining) *remaining = (struct timespec){0};
    return 0;
}

int pthread_attr_init(pthread_attr_t *a)
{
    *a = (pthread_attr_t){.bytes = 512u * 1024u};
    return 0;
}

int pthread_attr_setstacksize(pthread_attr_t *a, size_t bytes)
{
    if (bytes < 16384) return EINVAL;
    a->bytes = bytes;
    return 0;
}

int pthread_attr_destroy(pthread_attr_t *a)
{
    *a = (pthread_attr_t){0};
    return 0;
}

int pthread_getattr_np(pthread_t thread, pthread_attr_t *a)
{
    if (thread == &first && !first.stack.base) {
        first.stack.base = (void *)__djgpp_stack_limit;
        first.stack.bytes = __djgpp_stack_top - __djgpp_stack_limit;
    }
    *a = thread->stack;
    return 0;
}

int pthread_attr_getstack(const pthread_attr_t *a, void **base, size_t *bytes)
{
    if (!a->base) return EINVAL;
    *base = a->base;
    *bytes = a->bytes;
    return 0;
}

static void start(void)
{
    resumed();
#ifdef LMX_DOS_FULL_THREADS
    pthread_exit(current->entry(current->arg));
#else
    current->entry(current->arg);
    current->state = FINISHED;
    schedule();
    abort(); /* no return address on a freshly constructed stack */
#endif
}

static void prepare(pthread_t t)
{
    /* Capture DJGPP selectors, flags and exception context. longjmp()
       restores these fields and resumes at the supplied stack and PC. */
    if (setjmp(t->cpu)) abort();
    uintptr_t top = (uintptr_t)t->stack.base + t->stack.bytes;
    top = (top & ~(uintptr_t)15) - sizeof(uintptr_t);
    *(uintptr_t *)top = 0;
    t->cpu[0].__esp = top;
    t->cpu[0].__ebp = 0;
    t->cpu[0].__eip = (uintptr_t)start;
    save_x87(t);
    restore_x87(t);
}

int pthread_create(pthread_t *out, const pthread_attr_t *a,
                   void *(*entry)(void *), void *arg)
{
    pthread_t t = calloc(1, sizeof *t);
    if (!t) return EAGAIN;
    pthread_attr_init(&t->stack);
    if (a && pthread_attr_setstacksize(&t->stack, a->bytes)) { free(t); return EINVAL; }
    t->stack.base = malloc(t->stack.bytes);
    if (!t->stack.base) { free(t); return EAGAIN; }
    if (!first.stack.base) pthread_getattr_np(&first, &first.stack);
#ifdef LMX_DOS_FULL_THREADS
    if (a) t->detached = t->stack.detached = a->detached;
#endif
    t->entry = entry;
    t->arg = arg;
    prepare(t);
    t->next = current->next;
    t->prev = current;
    t->next->prev = t;
    current->next = t;
    *out = t;
    return 0;
}

int pthread_detach(pthread_t t)
{
    if (t == &first || t->detached) return EINVAL;
#ifdef LMX_DOS_FULL_THREADS
    if (t->joiner) return EINVAL;
    t->stack.detached = 1;
#endif
    t->detached = 1;
    if (t->state == FINISHED) release(t);
    return 0;
}

pthread_t pthread_self(void) { return current; }

int pthread_key_create(pthread_key_t *key, void (*destroy)(void *))
{
#ifdef LMX_DOS_FULL_THREADS
    unsigned index = 0;
    while (index < keys && slots[index].valid) ++index;
    if (index == keys) {
        if (keys >= SIZE_MAX / sizeof *slots) return EAGAIN;
        struct key_entry *more = realloc(slots, (keys + 1) * sizeof *slots);
        if (!more) return ENOMEM;
        slots = more;
        ++keys;
    }
    slots[index] = (struct key_entry){1, destroy};
    *key = index;
#else
    /* LMX owns and releases its TLS block at the end of each entry. */
    if (destroy) return ENOSYS;
    if (keys >= SIZE_MAX / sizeof(void *)) return EAGAIN;
    *key = keys++;
#endif
    return 0;
}

void *pthread_getspecific(pthread_key_t key)
{
    return key < current->keys ? current->tls[key] : NULL;
}

int pthread_setspecific(pthread_key_t key, const void *value)
{
    if (key >= keys) return EINVAL;
#ifdef LMX_DOS_FULL_THREADS
    if (!slots[key].valid) return EINVAL;
#endif
    if (key >= current->keys) {
        void **v = realloc(current->tls, keys * sizeof *v);
        if (!v) return ENOMEM;
        while (current->keys < keys) v[current->keys++] = NULL;
        current->tls = v;
    }
    current->tls[key] = (void *)value;
    return 0;
}

int pthread_mutex_init(pthread_mutex_t *m, const pthread_mutexattr_t *attr)
{
#ifdef LMX_DOS_FULL_THREADS
    m->depth = 0;
    m->type = attr ? attr->type : PTHREAD_MUTEX_DEFAULT;
#else
    if (attr) return ENOSYS;
#endif
    m->owner = NULL;
    return 0;
}

int pthread_mutex_lock(pthread_mutex_t *m)
{
#ifdef LMX_DOS_FULL_THREADS
    if (m->owner == current && m->type == PTHREAD_MUTEX_RECURSIVE) {
        if (m->depth == UINT_MAX) return EAGAIN;
        ++m->depth;
        return 0;
    }
#endif
    if (m->owner == current) return EDEADLK;
    if (!m->owner) m->owner = current;
    else {
        current->mutex = m;
        current->state = LOCK;
        schedule(); /* unlock hands ownership directly to this waiter */
    }
    return 0;
}

int pthread_mutex_unlock(pthread_mutex_t *m)
{
    if (m->owner != current) return EPERM;
#ifdef LMX_DOS_FULL_THREADS
    if (m->depth) { --m->depth; return 0; }
#endif
    m->owner = NULL;
    for (pthread_t t = current->next; t != current; t = t->next) {
        if (t->state == LOCK && t->mutex == m) {
            m->owner = t;
            t->state = RUNNING;
            break;
        }
    }
    return 0;
}

int pthread_mutex_destroy(pthread_mutex_t *m) { return m->owner ? EBUSY : 0; }

int pthread_condattr_init(pthread_condattr_t *a)
{
#ifdef LMX_DOS_FULL_THREADS
    a->clock_id = CLOCK_REALTIME;
#else
    a->clock_id = CLOCK_MONOTONIC;
#endif
    return 0;
}

int pthread_condattr_setclock(pthread_condattr_t *a, int id)
{
#ifdef LMX_DOS_FULL_THREADS
    if (id != CLOCK_REALTIME && id != CLOCK_MONOTONIC) return EINVAL;
#else
    if (id != CLOCK_MONOTONIC) return EINVAL;
#endif
    a->clock_id = id;
    return 0;
}

int pthread_condattr_destroy(pthread_condattr_t *a) { a->clock_id = 0; return 0; }

int pthread_cond_init(pthread_cond_t *c, const pthread_condattr_t *a)
{
#ifdef LMX_DOS_FULL_THREADS
    c->clock_id = a ? a->clock_id : CLOCK_REALTIME;
    if (c->clock_id != CLOCK_REALTIME && c->clock_id != CLOCK_MONOTONIC) return EINVAL;
#else
    if (a && a->clock_id != CLOCK_MONOTONIC) return EINVAL;
#endif
    c->waiting = 0;
    return 0;
}

static int signal_waiters(pthread_cond_t *c, int all)
{
    if (!c->waiting) return 0;
    for (pthread_t t = current->next; t != current; t = t->next) {
        if (t->state == CONDITION && t->cond == c) {
            --c->waiting;
            t->reason = 0;
            t->state = RUNNING;
            if (!all || !c->waiting) break;
        }
    }
    return 0;
}

int pthread_cond_signal(pthread_cond_t *c) { return signal_waiters(c, 0); }

static int wait_condition(pthread_cond_t *c, pthread_mutex_t *m,
                           const struct timespec *until)
{
    if (m->owner != current) return EPERM;
#ifdef LMX_DOS_FULL_THREADS
    if (m->depth) return EINVAL; /* recursive lock held more than once */
    if (!until) current->wake = INT64_MAX;
    else if (c->clock_id == CLOCK_REALTIME) {
        struct timespec now;
        if (clock_gettime(CLOCK_REALTIME, &now)) return errno;
        current->wake = monotonic() + ticks(until) - ticks(&now);
    } else
#endif
    current->wake = ticks(until);
    current->cond = c;
    current->state = CONDITION;
    ++c->waiting;
    pthread_mutex_unlock(m);
    schedule();
    int status = pthread_mutex_lock(m);
    return status ? status : current->reason;
}

int pthread_cond_timedwait(pthread_cond_t *c, pthread_mutex_t *m,
                           const struct timespec *until)
{
    if (!until || (unsigned long)until->tv_nsec >= 1000000000UL) return EINVAL;
    return wait_condition(c, m, until);
}

#ifdef LMX_DOS_FULL_THREADS
int pthread_cond_wait(pthread_cond_t *c, pthread_mutex_t *m) { return wait_condition(c, m, NULL); }
int pthread_cond_broadcast(pthread_cond_t *c) { return signal_waiters(c, 1); }
#endif

int pthread_cond_destroy(pthread_cond_t *c) { return c->waiting ? EBUSY : 0; }

/* GCC lowers 64-bit atomics on i386 to calls. The scheduler cannot enter
   these functions while another carrier is inside either of them. memcpy
   also permits unaligned operand storage without a 486 or Pentium opcode. */
uint64_t lmx_load64(const void *, int) __asm__("___atomic_load_8");
void lmx_store64(void *, uint64_t, int) __asm__("___atomic_store_8");
uint64_t lmx_load64(const void *p, int order)
{
    uint64_t value;
    (void)order;
    memcpy(&value, p, sizeof value);
    return value;
}
void lmx_store64(void *p, uint64_t value, int order)
{
    (void)order;
    memcpy(p, &value, sizeof value);
}

#ifdef LMX_DOS_FULL_THREADS
int pthread_key_delete(pthread_key_t key)
{
    if (key >= keys || !slots[key].valid) return EINVAL;
    slots[key].valid = 0;
    /* A reused key must start empty in every existing carrier. */
    pthread_t t = current;
    do {
        if (key < t->keys) t->tls[key] = NULL;
        t = t->next;
    } while (t != current);
    return 0;
}

void pthread_exit(void *result)
{
    /* A destructor can set a new value, allocate a new key or yield. */
    for (unsigned n = 0; n < PTHREAD_DESTRUCTOR_ITERATIONS; ++n) {
        int again = 0;
        for (unsigned k = 0; k < current->keys; ++k) {
            void *value = current->tls[k];
            if (value && slots[k].valid && slots[k].destroy) {
                current->tls[k] = NULL;
                slots[k].destroy(value);
                again = 1;
            }
        }
        if (!again) break;
    }
    current->result = result;
    current->state = FINISHED;
    if (current->joiner) current->joiner->state = RUNNING;
    pthread_t next = current->next;
    while (next != current && next->state == FINISHED) next = next->next;
    if (next == current) exit(0);
    schedule();
    abort();
}

int pthread_join(pthread_t t, void **result)
{
    if (!t) return ESRCH;
    if (t->detached || t->joiner) return EINVAL;
    /* Reject self-join and cycles before putting the caller to sleep. */
    for (pthread_t p = current; p; p = p->joiner)
        if (p == t) return EDEADLK;
    if (t->state != FINISHED) {
        t->joiner = current;
        current->state = JOIN;
        schedule();
    }
    if (result) *result = t->result;
    if (t == &first) t->detached = 1; /* static descriptor and CRT stack */
    else release(t);
    return 0;
}

int pthread_equal(pthread_t a, pthread_t b) { return a == b; }

int pthread_attr_setdetachstate(pthread_attr_t *a, int detached)
{
    if (detached != PTHREAD_CREATE_JOINABLE && detached != PTHREAD_CREATE_DETACHED)
        return EINVAL;
    a->detached = detached;
    return 0;
}

int pthread_setname_np(pthread_t t, const char *name)
{
    if (strlen(name) >= sizeof t->name) return ERANGE;
    strcpy(t->name, name);
    return 0;
}

int pthread_getname_np(pthread_t t, char *name, size_t size)
{
    if (strlen(t->name) >= size) return ERANGE;
    strcpy(name, t->name);
    return 0;
}

int pthread_once(pthread_once_t *once, void (*init)(void))
{
    int rc = pthread_mutex_lock(&once->mutex);
    if (rc) return rc;
    if (!once->done) {
        init();
        once->done = 1;
    }
    return pthread_mutex_unlock(&once->mutex);
}

int pthread_mutexattr_init(pthread_mutexattr_t *a) { a->type = PTHREAD_MUTEX_DEFAULT; return 0; }
int pthread_mutexattr_destroy(pthread_mutexattr_t *a) { a->type = 0; return 0; }
int pthread_mutexattr_gettype(const pthread_mutexattr_t *a, int *type) { *type = a->type; return 0; }

int pthread_mutexattr_settype(pthread_mutexattr_t *a, int type)
{
    if (type != PTHREAD_MUTEX_NORMAL && type != PTHREAD_MUTEX_RECURSIVE &&
        type != PTHREAD_MUTEX_ERRORCHECK) return EINVAL;
    a->type = type;
    return 0;
}

int pthread_mutex_trylock(pthread_mutex_t *m)
{
    if (m->owner && (m->owner != current || m->type != PTHREAD_MUTEX_RECURSIVE))
        return EBUSY;
    return pthread_mutex_lock(m);
}

int pthread_rwlock_init(pthread_rwlock_t *rw, const void *attr)
{
    if (attr) return ENOSYS;
    *rw = (pthread_rwlock_t)PTHREAD_RWLOCK_INITIALIZER;
    return 0;
}

int pthread_rwlock_destroy(pthread_rwlock_t *rw)
{
    return rw->writer || rw->readers || rw->changed.waiting ? EBUSY : 0;
}

static int rwlock(pthread_rwlock_t *rw, int write, int wait)
{
    int rc = pthread_mutex_lock(&rw->mutex);
    if (rc) return rc;
    while (rw->writer || (write && rw->readers)) {
        if (!wait) { rc = EBUSY; break; }
        if (rw->writer == current) { rc = EDEADLK; break; }
        rc = pthread_cond_wait(&rw->changed, &rw->mutex);
        if (rc) break;
    }
    if (!rc) {
        if (write) rw->writer = current;
        else if (rw->readers == UINT_MAX) rc = EAGAIN;
        else ++rw->readers;
    }
    pthread_mutex_unlock(&rw->mutex);
    return rc;
}

int pthread_rwlock_rdlock(pthread_rwlock_t *rw) { return rwlock(rw, 0, 1); }
int pthread_rwlock_wrlock(pthread_rwlock_t *rw) { return rwlock(rw, 1, 1); }
int pthread_rwlock_tryrdlock(pthread_rwlock_t *rw) { return rwlock(rw, 0, 0); }
int pthread_rwlock_trywrlock(pthread_rwlock_t *rw) { return rwlock(rw, 1, 0); }

int pthread_rwlock_unlock(pthread_rwlock_t *rw)
{
    int rc = pthread_mutex_lock(&rw->mutex);
    if (rc) return rc;
    if (rw->writer == current) rw->writer = NULL;
    else if (rw->readers) --rw->readers;
    else rc = EPERM;
    if (!rw->readers && !rw->writer) pthread_cond_broadcast(&rw->changed);
    pthread_mutex_unlock(&rw->mutex);
    return rc;
}

/* No scheduler edge occurs inside post, trywait or getvalue. Wait uses
   the same atomic release-and-sleep path as the condition variables. */
int sem_init(sem_t *s, int shared, unsigned count)
{
    if (shared) { errno = ENOSYS; return -1; }
    if (count > SEM_VALUE_MAX) { errno = EINVAL; return -1; }
    pthread_mutex_init(&s->mutex, NULL);
    pthread_cond_init(&s->changed, NULL);
    s->count = count;
    return 0;
}

int sem_post(sem_t *s)
{
    if (s->count == SEM_VALUE_MAX) { errno = EOVERFLOW; return -1; }
    ++s->count;
    pthread_cond_signal(&s->changed);
    return 0;
}

int sem_trywait(sem_t *s)
{
    if (!s->count) { errno = EAGAIN; return -1; }
    --s->count;
    return 0;
}

static int sem_block(sem_t *s, const struct timespec *until)
{
    int rc = pthread_mutex_lock(&s->mutex);
    if (rc) { errno = rc; return -1; }
    while (!s->count && !rc)
        rc = until ? pthread_cond_timedwait(&s->changed, &s->mutex, until)
                   : pthread_cond_wait(&s->changed, &s->mutex);
    if (!rc) --s->count;
    pthread_mutex_unlock(&s->mutex);
    if (rc) { errno = rc; return -1; }
    return 0;
}

int sem_wait(sem_t *s) { return sem_block(s, NULL); }
int sem_timedwait(sem_t *s, const struct timespec *until) { return sem_block(s, until); }
int sem_getvalue(sem_t *s, int *value) { *value = s->count; return 0; }
int sem_destroy(sem_t *s)
{
    if (pthread_cond_destroy(&s->changed) || pthread_mutex_destroy(&s->mutex)) {
        errno = EBUSY;
        return -1;
    }
    return 0;
}

/* GCC emits these calls for i386, which has no xadd or cmpxchg.
   No scheduler checkpoint occurs between the load and the store. */
uint32_t lmx_sync_add(void *, uint32_t) __asm__("___sync_fetch_and_add_4");
uint32_t lmx_sync_add(void *p, uint32_t add)
{
    uint32_t old, value;
    memcpy(&old, p, sizeof old);
    value = old + add;
    memcpy(p, &value, sizeof value);
    return old;
}

uint32_t lmx_sync_add_new(void *, uint32_t) __asm__("___sync_add_and_fetch_4");
uint32_t lmx_sync_add_new(void *p, uint32_t add)
{
    return lmx_sync_add(p, add) + add;
}

uint32_t lmx_sync_cas(void *, uint32_t, uint32_t) __asm__("___sync_val_compare_and_swap_4");
uint32_t lmx_sync_cas(void *p, uint32_t expected, uint32_t desired)
{
    uint32_t old;
    memcpy(&old, p, sizeof old);
    if (old == expected) memcpy(p, &desired, sizeof desired);
    return old;
}

_Bool lmx_sync_try(void *, uint32_t, uint32_t) __asm__("___sync_bool_compare_and_swap_4");
_Bool lmx_sync_try(void *p, uint32_t expected, uint32_t desired)
{
    return lmx_sync_cas(p, expected, desired) == expected;
}

uint32_t lmx_add32(void *, uint32_t, int) __asm__("___atomic_fetch_add_4");
uint32_t lmx_add32(void *p, uint32_t add, int order)
{
    (void)order;
    return lmx_sync_add(p, add);
}

uint64_t lmx_add64(void *, uint64_t, int) __asm__("___atomic_fetch_add_8");
uint64_t lmx_add64(void *p, uint64_t add, int order)
{
    uint64_t old = lmx_load64(p, order);
    lmx_store64(p, old + add, order);
    return old;
}

uint64_t lmx_exchange64(void *, uint64_t, int) __asm__("___atomic_exchange_8");
uint64_t lmx_exchange64(void *p, uint64_t value, int order)
{
    uint64_t old = lmx_load64(p, order);
    lmx_store64(p, value, order);
    return old;
}

_Bool lmx_compare8(uint8_t *, uint8_t *, uint8_t, int, int) __asm__("___atomic_compare_exchange_1");
_Bool lmx_compare8(uint8_t *p, uint8_t *expected, uint8_t desired, int success, int failure)
{
    (void)success; (void)failure;
    if (*p == *expected) { *p = desired; return 1; }
    *expected = *p;
    return 0;
}
#endif
