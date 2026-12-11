#include <assert.h>
#include <stdio.h>
#include "cute_png.h"
#include "more_systems_fixtures.h"
#include <stdlib.h>
#include <string.h>

int main(void) {
    cp_image_t pixels = cp_load_png_mem(more_systems_png, MORE_SYSTEMS_PNG_SIZE);
    assert(pixels.pix && pixels.w == 2 && pixels.h == 1);
    cp_premultiply(&pixels);
    assert(pixels.pix[0].r == 255 && pixels.pix[0].a == 255);
    assert(pixels.pix[1].g == 128 && pixels.pix[1].a == 128);
    cp_saved_png_t encoded = cp_save_png_to_memory(&pixels);
    assert(encoded.data && encoded.size > 0);
    cp_image_t restored = cp_load_png_mem(encoded.data, encoded.size);
    assert(restored.pix && restored.w == 2 && restored.h == 1);
    assert(memcmp(restored.pix, pixels.pix, 2 * sizeof(cp_pixel_t)) == 0);
    cp_free_png(&restored);
    free(encoded.data);
    cp_free_png(&pixels);
    puts("premultiplied green = 128; alpha = 128");
    return 0;
}
