#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "lz4.h"
int main(void) {
    const char input[] = "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd";
    char compressed[80], restored[48], too_small[8];
    int count, decoded;
    assert(LZ4_compressBound(48) <= (int)sizeof compressed);
    count = LZ4_compress_default(input, compressed, 48, sizeof compressed);
    if (count <= 0) return 1;
    decoded = LZ4_decompress_safe(compressed, restored, count, sizeof restored);
    assert(decoded == 48 && memcmp(input, restored, 48) == 0);
    assert(LZ4_decompress_safe(compressed, too_small, count, sizeof too_small) < 0);
    puts("lz4-block-roundtrip: ok");
    return 0;
}
