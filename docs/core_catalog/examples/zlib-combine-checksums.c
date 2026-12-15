/* See ../bindings/help/base_zlib.md: crc32_combine. */
#include <assert.h>
#include <stdio.h>
#include "zlib.h"
int main(void) {
    const Bytef first[] = "1234", second[] = "56789", whole[] = "123456789";
    uLong left = crc32(0, first, 4), right = crc32(0, second, 5);
    uLong combined = crc32_combine(left, right, 5);
    assert(combined == crc32(0, whole, 9));
    assert(combined == 0xcbf43926UL);
    assert(crc32_combine(left, right, 4) != combined);
    puts("zlib-combine-checksums: ok");
    return 0;
}
