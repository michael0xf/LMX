#define _POSIX_C_SOURCE 200809L
#include <stdint.h>
#include <time.h>
#include <sodium.h>

/* lwIP requires a wrapping, monotonic millisecond counter. */
uint32_t sys_now(void)
{
    struct timespec ts;
    if (clock_gettime(CLOCK_MONOTONIC, &ts) != 0)
        return 0;
    return (uint32_t)ts.tv_sec * 1000U + (uint32_t)(ts.tv_nsec / 1000000L);
}

uint32_t lmx_lwip_rand(void)
{
    return randombytes_random();
}
