#include "common.h"
#include "mbedtls/ecp.h"
#include "everest/everest.h"

int main(void)
{
    mbedtls_ecdh_context_everest e;
    int rc = mbedtls_everest_setup(&e, MBEDTLS_ECP_DP_CURVE25519);
    printf("%d", rc);
    if (!rc)
        mbedtls_everest_free(&e);
    return 0;
}
