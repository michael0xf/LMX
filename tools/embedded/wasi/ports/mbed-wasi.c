#include <wasi/api.h>
#include <mbedtls/entropy.h>

int mbedtls_hardware_poll(void *data, unsigned char *output, size_t len, size_t *written) {
    (void)data;
    *written = 0;
    if (__wasi_random_get(output, len) != 0)
        return MBEDTLS_ERR_ENTROPY_SOURCE_FAILED;
    *written = len;
    return 0;
}

#include <mbedtls/platform_time.h>
#include <time.h>
#include <stdlib.h>

mbedtls_ms_time_t mbedtls_ms_time(void) {
    struct timespec t;
    if (clock_gettime(CLOCK_MONOTONIC, &t)) abort();
    return (mbedtls_ms_time_t)t.tv_sec * 1000 + t.tv_nsec / 1000000;
}

#include <mbedtls/ssl.h>

static int tls_random(void *context, unsigned char *output, size_t len) {
    size_t written;
    return mbedtls_hardware_poll(context, output, len, &written);
}

/* Make the WASI random provider usable by callers without C function pointers. */
void lmx_tls_random(mbedtls_ssl_config *config) {
    mbedtls_ssl_conf_rng(config, tls_random, NULL);
}

#include "transport.h"

static int tls_send(void *io, const unsigned char *input, size_t size) {
    return stream_write(io, input, size, MBEDTLS_ERR_SSL_WANT_WRITE);
}

static int tls_recv(void *io, unsigned char *output, size_t size) {
    return stream_read(io, output, size, MBEDTLS_ERR_SSL_WANT_READ);
}

void lmx_tls_stream(mbedtls_ssl_context *ssl, struct lmx_stream *io) {
    mbedtls_ssl_set_bio(ssl, io, tls_send, tls_recv, NULL);
}
