#include <assert.h>
#include <stdio.h>
#include "cute_aseprite.h"
#include "more_systems_fixtures.h"

int main(void) {
    ase_t *sprite = cute_aseprite_load_from_memory(more_systems_aseprite, MORE_SYSTEMS_ASEPRITE_SIZE, NULL);
    assert(sprite && sprite->w == 1 && sprite->h == 1);
    assert(sprite->frame_count == 1 && sprite->layer_count == 1);
    assert(sprite->frames[0].duration_milliseconds == 100);
    assert(sprite->frames[0].pixels[0].r == 23 && sprite->frames[0].pixels[0].g == 67);
    assert(sprite->frames[0].pixels[0].b == 101 && sprite->frames[0].pixels[0].a == 255);
    cute_aseprite_free(sprite);
    puts("Aseprite: 1 frame, 100 ms, RGBA (23,67,101,255)");
    return 0;
}
