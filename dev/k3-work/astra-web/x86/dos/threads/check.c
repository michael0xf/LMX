/* Run in DOS. Compile this translation unit with -fsanitize-coverage=trace-pc. */
#include <pthread.h>
#include <sched.h>
#include <stdint.h>
#include <dos.h>
#include <stdio.h>
#include <stdlib.h>

#define CHECK(expr) do { if (!(expr)) { printf("FAIL %d: %s\n", __LINE__, #expr); exit(1); } } while (0)

static pthread_key_t key;
static pthread_attr_t stack;
static pthread_mutex_t lock;
static pthread_cond_t bell;
static volatile unsigned gate, seen[2], post, done;
static uint64_t total;

static void check_stack(void)
{
    pthread_attr_t a;
    void *base;
    size_t bytes;
    CHECK(!pthread_getattr_np(pthread_self(), &a));
    CHECK(!pthread_attr_getstack(&a, &base, &bytes));
    CHECK((uintptr_t)&a >= (uintptr_t)base && (uintptr_t)&a - (uintptr_t)base < bytes);
    CHECK(!pthread_attr_destroy(&a));
}

static void *worker(void *arg)
{
    unsigned id = (uintptr_t)arg;
    check_stack();
    CHECK(!pthread_getspecific(key));
    CHECK(!pthread_setspecific(key, &id));
    unsigned short mode, actual;
    __asm__ volatile ("fnstcw %0" : "=m" (mode));
    mode = (mode & ~0xc00u) | ((id + 1u) << 10);
    __asm__ volatile ("fldcw %0" : : "m" (mode));
    errno = 41 + id;
    _doserrno = 51 + id;
    /* No call, explicit yield or system service in either spin. */
    while (!gate) {}
    while (seen[1 - id] < 1000 || seen[id] < 1000) ++seen[id];
    CHECK(errno == 41 + (int)id && _doserrno == 51 + (int)id);
    __asm__ volatile ("fnstcw %0" : "=m" (actual));
    CHECK(actual == mode);
    volatile double x = 1.25 + (double)id;
    CHECK(x * 4.0 == (id ? 9.0 : 5.0));
    CHECK(pthread_getspecific(key) == &id);
    for (unsigned i = 0; i < 32; ++i) {
        CHECK(!pthread_mutex_lock(&lock));
        uint64_t last = __atomic_load_8(&total, __ATOMIC_ACQUIRE);
        CHECK(!sched_yield());
        __atomic_store_8(&total, last + 1, __ATOMIC_RELEASE);
        CHECK(!pthread_mutex_unlock(&lock));
    }
    while (!post) {}
    CHECK(!pthread_mutex_lock(&lock));
    ++done;
    CHECK(!pthread_cond_signal(&bell));
    CHECK(!pthread_mutex_unlock(&lock));
    return NULL;
}

static struct timespec deadline(void)
{
    struct timespec until;
    CHECK(!clock_gettime(CLOCK_MONOTONIC, &until));
    until.tv_sec += 3;
    return until;
}

static void *returned(void *arg) { ++done; return arg; }

int main(void)
{
    pthread_t a, b;
    pthread_condattr_t attr;
    printf("387=%d\n", _8087);
    check_stack();
    CHECK(!pthread_attr_init(&stack));
    CHECK(pthread_attr_setstacksize(&stack, 1) == EINVAL);
    CHECK(!pthread_attr_setstacksize(&stack, 128u * 1024u));
    CHECK(!pthread_key_create(&key, NULL));
    CHECK(!pthread_setspecific(key, &stack));
    CHECK(!pthread_mutex_init(&lock, NULL));
    CHECK(!pthread_condattr_init(&attr));
    CHECK(!pthread_condattr_setclock(&attr, CLOCK_MONOTONIC));
    CHECK(!pthread_cond_init(&bell, &attr));
    CHECK(!pthread_condattr_destroy(&attr));
    total = UINT64_C(0x12345678fffffffe);
    CHECK(!pthread_create(&a, &stack, worker, (void *)0));
    CHECK(!pthread_create(&b, &stack, worker, (void *)1));
    CHECK(a != b && a != pthread_self() && b != pthread_self());
    CHECK(!pthread_detach(a));
    CHECK(!pthread_detach(b));
    gate = 1;
    while (seen[0] < 1000 || seen[1] < 1000) {}
    CHECK(!pthread_mutex_lock(&lock));
    struct timespec until = deadline();
    post = 1; /* cannot signal before the root starts to wait */
    while (done != 2) CHECK(!pthread_cond_timedwait(&bell, &lock, &until));
    CHECK(total == UINT64_C(0x123456790000003e));
    CHECK(pthread_getspecific(key) == &stack);

    CHECK(!clock_gettime(CLOCK_MONOTONIC, &until));
    until.tv_nsec += 20000000;
    if (until.tv_nsec >= 1000000000) { ++until.tv_sec; until.tv_nsec -= 1000000000; }
    CHECK(pthread_cond_timedwait(&bell, &lock, &until) == ETIMEDOUT);
    struct timespec now;
    CHECK(!clock_gettime(CLOCK_MONOTONIC, &now));
    CHECK(now.tv_sec > until.tv_sec ||
          (now.tv_sec == until.tv_sec && now.tv_nsec >= until.tv_nsec));
    CHECK(!pthread_mutex_unlock(&lock));
    CHECK(!pthread_cond_destroy(&bell));
    CHECK(!pthread_mutex_destroy(&lock));
    CHECK(!nanosleep(&(struct timespec){0, 1000000}, NULL));

    /* Finish first, then detach. Repeating exceeds a 16 MiB guest if
       retired stacks leak. */
    for (unsigned i = 0; i < 160; ++i) {
        CHECK(!pthread_create(&a, &stack, returned, NULL));
        while (done < 3 + i) sched_yield();
        CHECK(!pthread_detach(a));
    }
    CHECK(!pthread_attr_destroy(&stack));
    puts("PASS preemption stacks TLS errno x87 mutex atomic64 bell timeout sleep detach");
    return 0;
}
