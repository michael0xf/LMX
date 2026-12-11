#include <assert.h>
#include <stdio.h>
#include "olive.c"
#include <stdint.h>

int main(void) {
    uint32_t pixels[12];
    Olivec_Canvas canvas = olivec_canvas(pixels, 4, 3, 4);
    olivec_fill(canvas, 0xff000000u);
    olivec_rect(canvas, -1, 1, 3, 2, 0xff0000ffu);
    for (int y = 0; y < 3; ++y) {
        for (int x = 0; x < 4; ++x) {
            uint32_t expected = y >= 1 && x < 2 ? 0xff0000ffu : 0xff000000u;
            assert(pixels[y * 4 + x] == expected);
        }
    }
    puts("clipped rectangle: 4 pixels");
    return 0;
}
