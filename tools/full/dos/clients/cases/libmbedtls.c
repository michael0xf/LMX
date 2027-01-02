#include "common.h"
#include "noise.h"
#include "mbedtls/ssl.h"
#include "psa/crypto.h"
static int psa_random(void *ctx, unsigned char *out, size_t n)
{
    return psa_generate_random(out, n) == PSA_SUCCESS ? 0 : MBEDTLS_ERR_SSL_INTERNAL_ERROR;
}

int main(void)
{
    CHECK(disk_activity());

    CHECK(psa_crypto_init() == PSA_SUCCESS);
    mbedtls_ssl_config cfg;
    mbedtls_ssl_context c;
    mbedtls_ssl_config_init(&cfg);
    mbedtls_ssl_init(&c);
    CHECK(!mbedtls_ssl_config_defaults(&cfg, MBEDTLS_SSL_IS_CLIENT, MBEDTLS_SSL_TRANSPORT_STREAM,
                                       MBEDTLS_SSL_PRESET_DEFAULT));
    mbedtls_ssl_conf_rng(&cfg, psa_random, NULL);
    CHECK(!mbedtls_ssl_setup(&c, &cfg));
    CHECK(!mbedtls_ssl_set_hostname(&c, "files.example.invalid"));
    const char *name = mbedtls_ssl_get_hostname(&c);
    CHECK(name);
    printf("%s", name);
    mbedtls_ssl_free(&c);
    mbedtls_ssl_config_free(&cfg);
    mbedtls_psa_crypto_free();
    return 0;
}
