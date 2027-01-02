#include "common.h"
#include "mbedtls/ssl.h"

int main(void)
{
    const int *suites = mbedtls_ssl_list_ciphersuites();
    CHECK(suites && *suites);
    int count = 0;
    while (*suites) {
        const char *name = mbedtls_ssl_get_ciphersuite_name(*suites);
        CHECK(name && *name && mbedtls_ssl_get_ciphersuite_id(name) == *suites);
        suites++;
        count++;
    }
    printf("%d", count > 0);
    return 0;
}
