/* Deterministic scheduler interleavings, no coverage hooks in this test. */
#include <pthread.h>
#include <semaphore.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define CHECK(x) do { if (!(x)) { printf("FAIL %d %s\n", __LINE__, #x); exit(1); } } while (0)

static pthread_key_t key;
static pthread_once_t once = PTHREAD_ONCE_INIT;
static pthread_mutex_t lock;
static pthread_cond_t ready = PTHREAD_COND_INITIALIZER;
static pthread_rwlock_t rw = PTHREAD_RWLOCK_INITIALIZER;
static sem_t gate;
static unsigned initialized, arrived, released, destroyed, wrote;

static void initialize(void)
{
    CHECK(!initialized);
    CHECK(!sched_yield()); /* let the other carrier try the same once */
    ++initialized;
}

static void clean(void *value)
{
    CHECK(!pthread_getspecific(key));
    ++destroyed;
    if (value == &ready) CHECK(!pthread_setspecific(key, &gate));
}

static void *worker(void *arg)
{
    CHECK(!pthread_once(&once, initialize));
    CHECK(initialized == 1);
    CHECK(!pthread_setspecific(key, &ready));
    CHECK(!pthread_mutex_lock(&lock));
    ++arrived;
    while (!released) CHECK(!pthread_cond_wait(&ready, &lock));
    CHECK(!pthread_mutex_unlock(&lock));
    CHECK(!sem_wait(&gate));
    if (arg == &lock) pthread_exit(arg);
    return arg;
}

static void *writer(void *arg)
{
    CHECK(pthread_rwlock_trywrlock(&rw) == EBUSY);
    CHECK(!pthread_rwlock_wrlock(&rw));
    CHECK(pthread_rwlock_tryrdlock(&rw) == EBUSY);
    wrote = 1;
    CHECK(!pthread_rwlock_unlock(&rw));
    return arg;
}

static void *contend(void *arg)
{
    CHECK(pthread_mutex_unlock(&lock) == EPERM);
    CHECK(pthread_mutex_trylock(&lock) == EBUSY);
    CHECK(!pthread_mutex_lock(&lock));
    CHECK(!pthread_mutex_unlock(&lock));
    return arg;
}

static void *returned(void *arg) { return arg; }

int main(void)
{
    pthread_t a, b;
    void *result;
    char name[16];
    CHECK(pthread_join(pthread_self(), NULL) == EDEADLK);
    CHECK(!pthread_key_create(&key, clean));
    pthread_mutexattr_t attr;
    CHECK(!pthread_mutexattr_init(&attr));
    CHECK(!pthread_mutexattr_settype(&attr, PTHREAD_MUTEX_RECURSIVE));
    int type;
    CHECK(!pthread_mutexattr_gettype(&attr, &type) && type == PTHREAD_MUTEX_RECURSIVE);
    CHECK(!pthread_mutex_init(&lock, &attr));
    CHECK(!pthread_mutexattr_destroy(&attr));
    CHECK(!pthread_mutex_lock(&lock));
    CHECK(!pthread_mutex_trylock(&lock));
    CHECK(!pthread_mutex_unlock(&lock));
    CHECK(!pthread_create(&a, NULL, contend, &lock));
    CHECK(!sched_yield());
    CHECK(!pthread_mutex_unlock(&lock));
    CHECK(!pthread_join(a, &result) && result == &lock);

    CHECK(!sem_init(&gate, 0, 0));
    CHECK(sem_trywait(&gate) == -1 && errno == EAGAIN);
    CHECK(!pthread_create(&a, NULL, worker, &gate));
    CHECK(!pthread_create(&b, NULL, worker, &lock));
    CHECK(!pthread_setname_np(a, "worker"));
    CHECK(!pthread_getname_np(a, name, sizeof name) && !strcmp(name, "worker"));
    while (arrived != 2) sched_yield();
    CHECK(!pthread_mutex_lock(&lock));
    CHECK(pthread_cond_destroy(&ready) == EBUSY);
    released = 1;
    CHECK(!pthread_cond_broadcast(&ready));
    CHECK(!pthread_mutex_unlock(&lock));
    CHECK(!sched_yield());
    CHECK(sem_destroy(&gate) == -1 && errno == EBUSY);
    CHECK(!sem_post(&gate) && !sem_post(&gate));
    CHECK(!pthread_join(b, &result) && result == &lock);
    CHECK(!pthread_join(a, &result) && result == &gate);
    CHECK(initialized == 1 && destroyed == 4);
    CHECK(!pthread_setspecific(key, &gate));
    CHECK(!pthread_key_delete(key));
    CHECK(!pthread_key_create(&key, NULL) && !pthread_getspecific(key));
    CHECK(!pthread_key_delete(key));

    struct timespec t;
    CHECK(!clock_gettime(CLOCK_REALTIME, &t));
    CHECK(!pthread_mutex_lock(&lock));
    CHECK(pthread_cond_timedwait(&ready, &lock, &t) == ETIMEDOUT);
    CHECK(!pthread_mutex_unlock(&lock));
    CHECK(sem_timedwait(&gate, &t) == -1 && errno == ETIMEDOUT);
    CHECK(!sem_destroy(&gate));
    CHECK(!pthread_cond_destroy(&ready));
    CHECK(!pthread_mutex_destroy(&lock));

    CHECK(!pthread_rwlock_rdlock(&rw) && !pthread_rwlock_tryrdlock(&rw));
    CHECK(!pthread_create(&a, NULL, writer, &rw));
    CHECK(!sched_yield() && !wrote);
    CHECK(!pthread_rwlock_unlock(&rw) && !sched_yield() && !wrote);
    CHECK(!pthread_rwlock_unlock(&rw));
    CHECK(!pthread_join(a, &result) && result == &rw && wrote);
    CHECK(!pthread_rwlock_destroy(&rw));

    uint8_t small = 6, expected = 7;
    CHECK(!__atomic_compare_exchange_n(&small, &expected, 8, 0, __ATOMIC_RELAXED, __ATOMIC_RELAXED));
    CHECK(expected == 6 && small == 6);
    CHECK(__atomic_compare_exchange_n(&small, &expected, 8, 0, __ATOMIC_RELAXED, __ATOMIC_RELAXED));
    CHECK(small == 8);
    uint32_t word = 17;
    uint64_t wide = UINT64_C(0x12345678ffffffff);
    CHECK(__atomic_fetch_add(&word, 3, __ATOMIC_ACQ_REL) == 17 && word == 20);
    CHECK(__atomic_fetch_add(&wide, 2, __ATOMIC_RELAXED) == UINT64_C(0x12345678ffffffff));
    CHECK(__atomic_exchange_n(&wide, 7, __ATOMIC_ACQ_REL) == UINT64_C(0x1234567900000001));
    CHECK(wide == 7);

    /* Join after return. Retaining all these stacks would need 48 MiB. */
    for (unsigned i = 0; i < 96; ++i) {
        CHECK(!pthread_create(&a, NULL, returned, &gate));
        CHECK(!sched_yield());
        CHECK(!pthread_join(a, &result) && result == &gate);
    }
    puts("PASS join once recursive broadcast semaphore rwlock TLS atomics");
    return 0;
}
