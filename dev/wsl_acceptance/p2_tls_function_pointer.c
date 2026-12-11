/* Compile with the C emitted by l1_unit when LMX_P2_TLS_PROBE_OUT is set. */
#define _XOPEN_SOURCE 700
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include "p2-tls-function-pointer.c"

static pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;
static pthread_barrier_t phase;
static int calls[3];

struct check {
    TlsUnary fn;
    int expected;
    TlsUnary *place;
    int passed;
};

static int first(int argument)
{
    ++calls[0];
    return argument + 2;
}

static int second(int argument)
{
    ++calls[1];
    return argument * 3;
}

static int third(int argument)
{
    ++calls[2];
    return argument - 1;
}

static void wait_for_threads(void)
{
    int status = pthread_barrier_wait(&phase);
    if (status != 0 && status != PTHREAD_BARRIER_SERIAL_THREAD)
        exit(1);
}

static void install(struct check *check)
{
    check->place = &LMX_TLS_PLACE(tls_target);
    check->passed = *check->place == NULL;
    *check->place = check->fn;
}

static void invoke(struct check *check)
{
    check->passed &= &LMX_TLS_PLACE(tls_target) == check->place && *check->place == check->fn;
    check->passed &= p2_tls_address_stable() == 1;
    check->passed &= p2_tls_invoke() == check->expected;
    check->passed &= p2_tls_discard() == 0;
}

static void *worker(void *argument)
{
    struct check *check = argument;
    /* Even an implementation with one shared cell must be safe to test. */
    pthread_mutex_lock(&lock);
    install(check);
    pthread_mutex_unlock(&lock);
    wait_for_threads();
    pthread_mutex_lock(&lock);
    invoke(check);
    pthread_mutex_unlock(&lock);
    wait_for_threads();
    return NULL;
}

int main(void)
{
    struct check root = {first, 7, NULL, 0};
    struct check a = {second, 15, NULL, 0};
    struct check b = {third, 4, NULL, 0};
    pthread_t left, right;
    if (pthread_barrier_init(&phase, NULL, 3) != 0)
        return 1;
    install(&root);
    if (pthread_create(&left, NULL, worker, &a) != 0 ||
        pthread_create(&right, NULL, worker, &b) != 0)
        exit(2);

    wait_for_threads();
    pthread_mutex_lock(&lock);
    invoke(&root);
    int distinct = root.place != a.place && root.place != b.place && a.place != b.place;
    pthread_mutex_unlock(&lock);
    wait_for_threads();
    if (pthread_join(left, NULL) != 0 || pthread_join(right, NULL) != 0)
        exit(3);
    if (pthread_barrier_destroy(&phase) != 0)
        return 4;
    LMX_TLS_RELEASE();
    if (!distinct || !root.passed || !a.passed || !b.passed ||
        calls[0] != 2 || calls[1] != 2 || calls[2] != 2)
        return 5;
    puts("P2 TLS function pointer: PASS (7, 15, 4; stable distinct cells)");
    return 0;
}
