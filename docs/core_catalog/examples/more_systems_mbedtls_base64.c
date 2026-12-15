#include <assert.h>
#include <stdio.h>
#include "mbedtls/base64.h"
#include <string.h>

int main(void) {
    const unsigned char binary[] = {0,255,65};
    unsigned char encoded[5], restored[3];
    size_t required = 0, written = 0;
    assert(mbedtls_base64_encode(NULL, 0, &required, binary, 3) == MBEDTLS_ERR_BASE64_BUFFER_TOO_SMALL);
    assert(required == sizeof(encoded));
    assert(mbedtls_base64_encode(encoded, sizeof(encoded), &written, binary, 3) == 0);
    assert(written == 4 && strcmp((const char *)encoded, "AP9B") == 0);
    assert(mbedtls_base64_decode(restored, sizeof(restored), &written, encoded, 4) == 0);
    assert(written == 3 && memcmp(restored, binary, 3) == 0);
    const unsigned char invalid[] = {65,36,57,66};
    assert(mbedtls_base64_decode(restored, sizeof(restored), &written, invalid, 4) == MBEDTLS_ERR_BASE64_INVALID_CHARACTER);
    puts("Base64: 00 FF 41 -> AP9B -> 00 FF 41");
    return 0;
}
