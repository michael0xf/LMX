#include <assert.h>
#include <stdio.h>
#include "tpng.h"
#include "more_systems_fixtures.h"
#include <stdlib.h>
#include <string.h>

int main(void) {
    uint32_t width = 0, height = 0;
    const unsigned char expected[] = {255,0,0,255, 0,255,0,128};
    uint8_t *rgba = tpng_get_rgba(more_systems_png, MORE_SYSTEMS_PNG_SIZE, &width, &height);
    assert(rgba && width == 2 && height == 1);
    assert(memcmp(rgba, expected, 8) == 0);
    free(rgba);
    puts("PNG: opaque red and translucent green");
    return 0;
}
