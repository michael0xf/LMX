#include "common.h"

#include "webp/encode.h"
#include "webp/decode.h"
static uint8_t *data;
static size_t encode(void)
{
    uint8_t in[] = {0, 230, 128, 255};
    return WebPEncodeLosslessRGBA(in, 1, 1, 4, &data);
}

int main(void)
{
    size_t n = encode();
    CHECK(n > 0 && data);
    int w, h;
    uint8_t *rgba = WebPDecodeRGBA(data, n, &w, &h);
    CHECK(rgba && w == 1 && h == 1);
    hex(rgba, 4);
    WebPFree(rgba);
    WebPFree(data);
    return 0;
}
