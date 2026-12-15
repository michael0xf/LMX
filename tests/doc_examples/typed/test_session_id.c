#include <assert.h>
#include <stddef.h>
#include "session_id.h"

/* Assigning the function itself also checks both const qualifiers. */
static const unsigned char *(*const bytes)(const mbedtls_ssl_session *) =
    lmx_session_id_bytes;

int main(void)
{
    /* Construct the fixtures directly, so no TLS connection is required. */
    mbedtls_ssl_session first = {0};
    mbedtls_ssl_session second = {0};
    const unsigned char *start = bytes(&first);
    const size_t capacity = sizeof(*mbedtls_ssl_session_get_id(&first));

    assert(start == *mbedtls_ssl_session_get_id(&first));
    assert(mbedtls_ssl_session_get_id_len(&first) == 0);
    assert(bytes(&second) != start);

    /* A borrowed buffer stays attached to its owner, including embedded
     * zeroes. Its length comes from the accessor, never from strlen. */
    first.MBEDTLS_PRIVATE(id_len) = 3;
    first.MBEDTLS_PRIVATE(id)[0] = 0x41;
    first.MBEDTLS_PRIVATE(id)[2] = 0xff;
    assert(bytes(&first) == start);
    assert(mbedtls_ssl_session_get_id_len(&first) == 3);
    assert(start[0] == 0x41 && start[1] == 0 && start[2] == 0xff);

    assert(capacity == 32);
    second.MBEDTLS_PRIVATE(id_len) = capacity;
    second.MBEDTLS_PRIVATE(id)[capacity - 1] = 0x7e;
    assert(mbedtls_ssl_session_get_id_len(&second) == capacity);
    assert(bytes(&second)[capacity - 1] == 0x7e);
    assert(bytes(&first)[2] == 0xff);
    return 0;
}
