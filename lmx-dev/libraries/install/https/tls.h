/* The C99 build uses the portable implementations in the vendor tree. */
#undef MBEDTLS_HAVE_ASM
#undef MBEDTLS_AESNI_C
#undef MBEDTLS_AESCE_C
#undef MBEDTLS_PADLOCK_C
#define MBEDTLS_THREADING_C
#define MBEDTLS_THREADING_PTHREAD
