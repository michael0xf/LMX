#include <assert.h>
#include <stdio.h>
#include "webp/encode.h"
#include "webp/decode.h"
#include <string.h>

int main(void) {
    const uint8_t pixels[] = {20,40,60,255, 90,120,150,128};
    uint8_t *encoded = NULL;
    size_t size = WebPEncodeLosslessRGBA(pixels, 2, 1, 8, &encoded);
    assert(size > 0 && encoded);
    int width = 0, height = 0;
    uint8_t *restored = WebPDecodeRGBA(encoded, size, &width, &height);
    assert(restored && width == 2 && height == 1);
    assert(memcmp(restored, pixels, 8) == 0);
    WebPFree(restored);
    WebPFree(encoded);
    puts("WebP lossless: 2 RGBA pixels preserved");
    return 0;
}
