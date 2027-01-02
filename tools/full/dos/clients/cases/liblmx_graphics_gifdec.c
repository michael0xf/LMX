#include "common.h"
#include "gifdec/gifdec.h"
#include "pixel_gif.h"

int main(void)
{
    CHECK(save("frame.gif", image, sizeof image));
    gd_GIF *g = gd_open_gif("frame.gif");
    CHECK(g);
    unsigned char pixels[3];
    printf("%d ", gd_get_frame(g));
    gd_render_frame(g, pixels);
    hex(pixels, 3);
    printf(" %d", gd_get_frame(g));
    gd_close_gif(g);
    return 0;
}
