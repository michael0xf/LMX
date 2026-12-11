#include <assert.h>
#include <stdio.h>
#include "spng.h"
#include "more_systems_fixtures.h"
#include <string.h>

int main(void) {
    spng_ctx *context = spng_ctx_new(0);
    assert(context);
    assert(spng_set_png_buffer(context, more_systems_png, MORE_SYSTEMS_PNG_SIZE) == 0);
    size_t size = 0;
    assert(spng_decoded_image_size(context, SPNG_FMT_RGBA8, &size) == 0 && size == 8);
    unsigned char pixels[8];
    const unsigned char expected[] = {255,0,0,255, 0,255,0,128};
    assert(spng_decode_image(context, pixels, sizeof(pixels), SPNG_FMT_RGBA8, 0) == 0);
    assert(memcmp(pixels, expected, 8) == 0);
    spng_ctx_free(context);
    puts("libspng: 8 RGBA bytes decoded");
    return 0;
}
