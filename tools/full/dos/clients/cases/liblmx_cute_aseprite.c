#include "common.h"
#include "cute_headers/cute_aseprite.h"

int main(void)
{
    uint8_t frame[144] = {[0] = 144, [4] = 0xe0, [5] = 0xa5,   [6] = 1,      [8] = 2,    [10] = 3,
                          [12] = 32, [128] = 16, [132] = 0xfa, [133] = 0xf1, [136] = 100};
    ase_t *a = cute_aseprite_load_from_memory(frame, sizeof frame, 0);
    CHECK(a);
    printf("%d %d", a->w, a->h);
    cute_aseprite_free(a);
    return 0;
}
