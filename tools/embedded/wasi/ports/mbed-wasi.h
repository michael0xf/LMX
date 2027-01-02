/* All five Mbed TLS libraries must use the same context layouts. WASI
 * supplies entropy, the caller supplies the transport via ssl_set_bio. */
#define MBEDTLS_ECDH_VARIANT_EVEREST_ENABLED
#define MBEDTLS_PSA_P256M_DRIVER_ENABLED
#define MBEDTLS_NO_PLATFORM_ENTROPY
#define MBEDTLS_ENTROPY_HARDWARE_ALT
#undef MBEDTLS_NET_C
#undef MBEDTLS_TIMING_C
#define MBEDTLS_PLATFORM_MS_TIME_ALT
