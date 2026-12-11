/* Link the C emitted for ExecutorCheck\watchdog\run on Linux with this fixture,
 * -pthread and -Wl,--wrap=pthread_create,--wrap=pthread_join,--wrap=free.
 * The isolated program starts the parser and then the close watchdog. */
#include <errno.h>
#include <pthread.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

int __real_pthread_create(pthread_t *, const pthread_attr_t *, void *(*)(void *), void *);
int __real_pthread_join(pthread_t, void **);
void __real_free(void *);

static pthread_once_t register_check = PTHREAD_ONCE_INIT;
static __thread int coordinator;
static pthread_t watchdog;
static uintptr_t watchdog_handle;
static uintptr_t watchdog_packet;
static unsigned int created;
static unsigned int watchdog_attempts;
static unsigned int parser_joins;
static unsigned int handle_frees;
static unsigned int packet_frees;
static int watchdog_joined;

static void verify(void)
{
    if (created != 2 || parser_joins != 1 || watchdog_attempts != 2 ||
        !watchdog_joined || handle_frees != 1 || packet_frees != 1) {
        fputs("Watchdog join retry did not preserve and release the original carrier\n", stderr);
        abort();
    }
    puts("watchdog join retry: PASS");
}

static void before_first_create(void)
{
    coordinator = 1;
    if (atexit(verify) != 0)
        abort();
}

int __wrap_pthread_create(pthread_t *thread, const pthread_attr_t *attributes,
                          void *(*start)(void *), void *argument)
{
    if (pthread_once(&register_check, before_first_create) != 0)
        abort();
    if (!coordinator)
        return __real_pthread_create(thread, attributes, start, argument);

    int result = __real_pthread_create(thread, attributes, start, argument);
    if (result == 0) {
        ++created;
        if (created == 2) {
            watchdog = *thread;
            watchdog_handle = (uintptr_t)thread;
            watchdog_packet = (uintptr_t)argument;
        }
    }
    return result;
}

int __wrap_pthread_join(pthread_t thread, void **result)
{
    if (!coordinator)
        return __real_pthread_join(thread, result);
    if (created < 2 || !pthread_equal(thread, watchdog)) {
        int status = __real_pthread_join(thread, result);
        if (status == 0)
            ++parser_joins;
        return status;
    }

    ++watchdog_attempts;
    if (watchdog_attempts == 1)
        return EDEADLK;
    if (watchdog_attempts != 2)
        abort();

    int status = __real_pthread_join(thread, result);
    watchdog_joined = status == 0;
    return status;
}

void __wrap_free(void *address)
{
    if (coordinator && address != NULL) {
        uintptr_t freed = (uintptr_t)address;
        if (freed == watchdog_handle && (!watchdog_joined || ++handle_frees != 1))
            abort();
        if (freed == watchdog_packet && (!watchdog_joined || ++packet_frees != 1))
            abort();
    }
    __real_free(address);
}
