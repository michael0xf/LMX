#include "common.h"
#include "cute_headers/cute_spritebatch.h"

int main(void)
{
    spritebatch_config_t c;
    spritebatch_set_default_config(&c);
    printf("%d %d %d", c.pixel_stride, c.atlas_width_in_pixels, c.atlas_height_in_pixels);
    return 0;
}
