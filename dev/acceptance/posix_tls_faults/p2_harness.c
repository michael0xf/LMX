/* Single-threaded consumer of the real C emitted by l1_unit. */
#include "p2-tls-function-pointer.c"

int main(void)
{
    /* The first TLS access creates the key and attaches one state block. */
    if (p2_tls_address_stable() != 1)
        return 71;

    /* The release mode injects its failure here, after a successful attach. */
    LMX_TLS_RELEASE();
    return 0;
}
