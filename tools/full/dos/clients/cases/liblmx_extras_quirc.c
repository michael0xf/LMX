#include "common.h"
#include "quirc/lib/quirc.h"

int main(void)
{
    struct quirc *q = quirc_new();
    int w, h;
    CHECK(q && quirc_resize(q, 32, 64) == 0);
    uint8_t *p = quirc_begin(q, &w, &h);
    CHECK(p);
    memset(p, 0, w * h);
    quirc_end(q);
    printf("%d %d %d", w, h, quirc_count(q));
    quirc_destroy(q);
    return 0;
}
