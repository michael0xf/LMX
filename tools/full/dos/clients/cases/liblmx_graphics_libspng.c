#include "common.h"
#include "libspng/spng/spng.h"
#include "make_png.h"

int main(void)
{
    CHECK(!encode());
    spng_ctx *c = spng_ctx_new(0);
    CHECK(c && !spng_set_png_buffer(c, image, length));
    struct spng_ihdr h;
    CHECK(!spng_get_ihdr(c, &h));
    printf("%u %u", (unsigned)h.width, (unsigned)h.height);
    spng_ctx_free(c);
    free(image);
    return 0;
}
