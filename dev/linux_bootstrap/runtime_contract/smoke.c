/* A consumer of generated LMX APIs, not a second implementation of them. */
#include <errno.h>
#include <inttypes.h>
#include <pthread.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#include "l2src/lmx_clock.lm1.h"
#include "l2src/lmx_process_deadline.lm1.h"
#include "l2src/lmx_manager_running.lm1.h"

static int fail(const char *operation)
{
    fprintf(stderr, "RUNTIME_CONTRACT_FAIL %s\n", operation);
    return 1;
}

/* Only the harness's timeout/measurement clock; the clock under test is LMX. */
static uint64_t host_milliseconds(void)
{
    struct timespec now;
    if (clock_gettime(CLOCK_MONOTONIC, &now) != 0) {
        perror("harness clock_gettime");
        exit(2);
    }
    return (uint64_t)now.tv_sec * UINT64_C(1000) +
           (uint64_t)now.tv_nsec / UINT64_C(1000000);
}

static int test_clock(void)
{
    uint64_t first = lmx_clock_now();
    uint64_t previous = first;
    unsigned i;
    for (i = 0; i < 16U; ++i) {
        uint64_t reading;
        if (lmx_manager_running_pause_ms(1U) != 0)
            return fail("clock: pause");
        reading = lmx_clock_now();
        if (reading < previous)
            return fail("clock: monotonic reading went backwards");
        previous = reading;
    }
    if (previous <= first)
        return fail("clock: no progress across sixteen pauses");
    if (lmx_clock_since(first) < previous - first)
        return fail("clock: elapsed reading lost time");
    printf("CLOCK steady samples=17 elapsed_ms=%" PRIu64 "\n", previous - first);
    return 0;
}

static int deadline_cleared(const LmxProcessDeadline *guard)
{
    return guard->event == NULL && guard->thread == NULL &&
           guard->wait_ms == 0U && guard->armed == 0;
}

static int test_deadline_disarm(void)
{
    LmxProcessDeadline guard;
    uint64_t maximum = 0;
    unsigned i;
    memset(&guard, 0, sizeof guard);
    /* Immediate disarm exercises a signal before the waiter reaches its wait.
       Alternate delayed cases also allow the waiter to block. The same caller
       storage is reused only after disarm returns, including its required join. */
    for (i = 0; i < 64U; ++i) {
        uint64_t began;
        uint64_t elapsed;
        size_t deadline = lmx_clock_word() + (size_t)30000U;
        if (deadline == 0U)
            ++deadline;
        if (lmx_process_deadline_arm(&guard, deadline) != 0)
            return fail("deadline: arm");
        if (guard.armed != 1 || guard.event == NULL || guard.thread == NULL) {
            lmx_process_deadline_disarm(&guard);
            return fail("deadline: successful arm did not own both handles");
        }
        if ((i & 1U) != 0U && lmx_manager_running_pause_ms(2U) != 0) {
            lmx_process_deadline_disarm(&guard);
            return fail("deadline: delayed disarm pause");
        }
        began = host_milliseconds();
        if (lmx_process_deadline_disarm(&guard) != 0)
            return fail("deadline: disarm");
        elapsed = host_milliseconds() - began;
        if (elapsed > maximum)
            maximum = elapsed;
        if (!deadline_cleared(&guard))
            return fail("deadline: handles/state survive disarm");
        if (elapsed >= UINT64_C(2000))
            return fail("deadline: disarm did not promptly wake and join");
        if (lmx_process_deadline_disarm(&guard) != 0 || !deadline_cleared(&guard))
            return fail("deadline: second disarm of cleared storage");
    }
    printf("DEADLINE disarmed rounds=64 immediate=32 delayed=32 max_join_ms=%" PRIu64 "\n", maximum);
    return 0;
}

/* The public selftest thread entry always calls work(NULL). A single test-owned
   record supplies the handshake; it is unrelated to any runtime global state. */
static struct {
    pthread_mutex_t mutex;
    pthread_cond_t condition;
    int entered;
    int release;
    int finished;
    unsigned calls;
    size_t thread_id;
} worker;

static int one_worker(void *argument)
{
    (void)argument;
    pthread_mutex_lock(&worker.mutex);
    ++worker.calls;
    worker.thread_id = lmx_manager_running_thread_id();
    worker.entered = 1;
    pthread_cond_signal(&worker.condition);
    while (!worker.release)
        pthread_cond_wait(&worker.condition, &worker.mutex);
    worker.finished = 1;
    pthread_mutex_unlock(&worker.mutex);
    return 37;
}

static int test_worker_join(void)
{
    pthread_condattr_t attributes;
    struct timespec until;
    size_t caller_id = lmx_manager_running_thread_id();
    void *handle = NULL;
    int result = 0;
    int rc;
    if (pthread_mutex_init(&worker.mutex, NULL) != 0)
        return fail("worker: harness mutex init");
    if (pthread_condattr_init(&attributes) != 0) {
        pthread_mutex_destroy(&worker.mutex);
        return fail("worker: harness condattr init");
    }
    rc = pthread_condattr_setclock(&attributes, CLOCK_MONOTONIC);
    if (rc == 0)
        rc = pthread_cond_init(&worker.condition, &attributes);
    pthread_condattr_destroy(&attributes);
    if (rc != 0) {
        pthread_mutex_destroy(&worker.mutex);
        return fail("worker: harness monotonic condition init");
    }
    handle = lmx_manager_running_thread_start(one_worker);
    if (handle == NULL) {
        result = fail("worker: start");
        goto cleanup;
    }
    if (clock_gettime(CLOCK_MONOTONIC, &until) != 0) {
        result = fail("worker: harness absolute deadline");
        goto release_and_join;
    }
    until.tv_sec += 2;
    pthread_mutex_lock(&worker.mutex);
    while (!worker.entered) {
        rc = pthread_cond_timedwait(&worker.condition, &worker.mutex, &until);
        if (rc != 0) {
            result = fail("worker: entry handshake timed out or failed");
            break;
        }
    }
    pthread_mutex_unlock(&worker.mutex);
    /* The callback cannot finish before release: this is an ordered observation,
       not a timing guess about how fast a newly created thread will run. */
    if (result == 0 && lmx_manager_running_thread_running(handle) != 1)
        result = fail("worker: blocked callback was not reported running");

release_and_join:
    pthread_mutex_lock(&worker.mutex);
    worker.release = 1;
    pthread_cond_signal(&worker.condition);
    pthread_mutex_unlock(&worker.mutex);
    if (lmx_manager_running_thread_join(handle) != 0)
        result = fail("worker: join");
    /* A successful join releases the opaque handle. Never look through it or
       join it again. Only the test-owned callback record is read afterward. */
    handle = NULL;
    if (result == 0 && (!worker.entered || !worker.finished || worker.calls != 1U))
        result = fail("worker: join returned before one complete callback");
    if (result == 0 && worker.thread_id == caller_id)
        result = fail("worker: callback did not run on its own thread");
    if (result == 0)
        puts("WORKER joined callbacks=1 running_observed=1 completion_observed=1");

cleanup:
    pthread_cond_destroy(&worker.condition);
    pthread_mutex_destroy(&worker.mutex);
    return result;
}

static int expired_watchdog(void)
{
    LmxProcessDeadline guard;
    size_t now = lmx_clock_word();
    size_t expired;
    if (now < 2U) {
        lmx_manager_running_pause_ms(2U);
        now = lmx_clock_word();
    }
    if (now < 2U)
        return fail("expiry: clock not ready");
    expired = now - 1U;
    memset(&guard, 0, sizeof guard);
    if (lmx_process_deadline_arm(&guard, expired) != 0)
        return fail("expiry: arm");
    /* The runner expects SIGABRT and the watchdog's own diagnostic in this
       separate process. No parent/test thread is killed to simulate expiry. */
    lmx_manager_running_pause_ms(2000U);
    lmx_process_deadline_disarm(&guard);
    return fail("expiry: expired armed watchdog did not abort");
}

int main(int argc, char **argv)
{
    if (argc == 2 && strcmp(argv[1], "--expired-watchdog") == 0)
        return expired_watchdog();
    if (argc != 1)
        return fail("usage: runtime-contract [--expired-watchdog]");
    if (test_clock() != 0 || test_deadline_disarm() != 0 || test_worker_join() != 0)
        return 1;
    puts("RUNTIME_CONTRACT_PASS");
    return 0;
}
