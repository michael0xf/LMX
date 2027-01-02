#include "common.h"
#include "tjpgdec/src/tjpgd.h"
#include "make_jpg.h"

static size_t offset;
static int count;
static size_t reader(JDEC *d, uint8_t *out, size_t n)
{
    if (n > size - offset)
        n = size - offset;
    if (out)
        memcpy(out, jpg + offset, n);
    offset += n;
    return n;
}
static int draw(JDEC *d, void *buffer, JRECT *r)
{
    count++;
    return 1;
}

int main(void)
{
    CHECK(encode());
    JDEC d;
    unsigned char pool[65536];
    CHECK(jd_prepare(&d, reader, pool, sizeof pool, 0) == 0);
    CHECK(jd_decomp(&d, draw, 0) == 0);
    printf("%d", count);
    return 0;
}
