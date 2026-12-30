#include <mbedtls/entropy.h>
extern int lmx_dos_random(void *,size_t);
int mbedtls_hardware_poll(void *ctx,unsigned char *bytes,size_t length,size_t *read_bytes)
{
    (void)ctx;
    *read_bytes=0;
    if (lmx_dos_random(bytes,length)) return MBEDTLS_ERR_ENTROPY_SOURCE_FAILED;
    *read_bytes=length;
    return 0;
}
#include <pthread.h>
#include <mbedtls/platform_time.h>
mbedtls_ms_time_t mbedtls_ms_time(void) {
    struct timespec ts;
    if(clock_gettime(CLOCK_MONOTONIC,&ts)) return (mbedtls_ms_time_t) time(NULL)*1000;
    return (mbedtls_ms_time_t)ts.tv_sec * 1000 + ts.tv_nsec / 1000000;
}
