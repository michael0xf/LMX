#include "common.h"
#include "tpng/tpng.h"
#include "make_png.h"

int main(void)
{
    CHECK(!encode());
    uint32_t w, h;
    uint8_t *p = tpng_get_rgba(image, length, &w, &h);
    CHECK(p && w == 1 && h == 1);
    hex(p, 4);
    free(p);
    free(image);
    return 0;
}
