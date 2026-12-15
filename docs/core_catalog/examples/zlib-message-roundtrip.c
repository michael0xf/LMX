/* See ../bindings/help/base_zlib.md: compress2 and uncompress. */
#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "zlib.h"
int main(void) {
    const unsigned char input[] = "red green blue red green blue";
    const uLong input_size = (uLong)(sizeof input - 1);
    uLongf packed_size = compressBound(input_size);
    unsigned char *packed = (unsigned char *)malloc(packed_size);
    unsigned char restored[sizeof input - 1];
    uLongf restored_size = sizeof restored;
    int result;
    if (packed == NULL) return 1;
    result = compress2(packed, &packed_size, input, input_size, Z_BEST_COMPRESSION);
    if (result != Z_OK) { free(packed); return 1; }
    result = uncompress(restored, &restored_size, packed, packed_size);
    free(packed);
    if (result != Z_OK) return 1;
    assert(restored_size == input_size);
    assert(memcmp(input, restored, input_size) == 0);
    puts("zlib-message-roundtrip: ok");
    return 0;
}
