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

/* DJGPP's stackavail() and exception handler consult these crt0 symbols. */
extern uintptr_t __djgpp_stack_limit, __djgpp_stack_top;

enum state { RUNNING, SLEEPING, CONDITION, LOCK, FINISHED };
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
    pthread_mutex_t *mutex;
    pthread_cond_t *cond;
    uclock_t wake;
    int reason;
};

static struct lmx_carrier first = { .next = &first, .prev = &first };
static pthread_t current = &first;
static pthread_t retired;
static unsigned keys;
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
    *a = (pthread_attr_t){NULL, 512u * 1024u};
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
    current->entry(current->arg);
    current->state = FINISHED;
    schedule();
    abort(); /* no return address on a freshly constructed stack */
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
    t->detached = 1;
    if (t->state == FINISHED) release(t);
    return 0;
}

pthread_t pthread_self(void) { return current; }

int pthread_key_create(pthread_key_t *key, void (*destroy)(void *))
{
    /* LMX owns and releases its TLS block at the end of each entry. */
    if (destroy) return ENOSYS;
    if (keys >= SIZE_MAX / sizeof(void *)) return EAGAIN;
    *key = keys++;
    return 0;
}

void *pthread_getspecific(pthread_key_t key)
{
    return key < current->keys ? current->tls[key] : NULL;
}

int pthread_setspecific(pthread_key_t key, const void *value)
{
    if (key >= keys) return EINVAL;
    if (key >= current->keys) {
        void **v = realloc(current->tls, keys * sizeof *v);
        if (!v) return ENOMEM;
        while (current->keys < keys) v[current->keys++] = NULL;
        current->tls = v;
    }
    current->tls[key] = (void *)value;
    return 0;
}

int pthread_mutex_init(pthread_mutex_t *m, const void *attr)
{
    if (attr) return ENOSYS;
    m->owner = NULL;
    return 0;
}

int pthread_mutex_lock(pthread_mutex_t *m)
{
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
    a->clock_id = CLOCK_MONOTONIC;
    return 0;
}

int pthread_condattr_setclock(pthread_condattr_t *a, int id)
{
    if (id != CLOCK_MONOTONIC) return EINVAL;
    a->clock_id = id;
    return 0;
}

int pthread_condattr_destroy(pthread_condattr_t *a) { a->clock_id = 0; return 0; }

int pthread_cond_init(pthread_cond_t *c, const pthread_condattr_t *a)
{
    if (a && a->clock_id != CLOCK_MONOTONIC) return EINVAL;
    c->waiting = 0;
    return 0;
}

int pthread_cond_signal(pthread_cond_t *c)
{
    if (!c->waiting) return 0;
    for (pthread_t t = current->next; t != current; t = t->next) {
        if (t->state == CONDITION && t->cond == c) {
            --c->waiting;
            t->reason = 0;
            t->state = RUNNING;
            break;
        }
    }
    return 0;
}

int pthread_cond_timedwait(pthread_cond_t *c, pthread_mutex_t *m,
                           const struct timespec *until)
{
    if (m->owner != current) return EPERM;
    if (!until || (unsigned long)until->tv_nsec >= 1000000000UL) return EINVAL;
    current->wake = ticks(until);
    current->cond = c;
    current->state = CONDITION;
    ++c->waiting;
    pthread_mutex_unlock(m);
    schedule();
    int status = pthread_mutex_lock(m);
    return status ? status : current->reason;
}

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
