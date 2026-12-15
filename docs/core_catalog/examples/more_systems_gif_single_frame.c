#include <assert.h>
#include <stdio.h>
#include "gifdec.h"
#include "more_systems_fixtures.h"

int main(void) {
    FILE *file = fopen("pixel.gif", "wb");
    assert(file && fwrite(more_systems_gif, 1, MORE_SYSTEMS_GIF_SIZE, file) == MORE_SYSTEMS_GIF_SIZE);
    assert(fclose(file) == 0);
    gd_GIF *gif = gd_open_gif("pixel.gif");
    assert(gif && gif->width == 1 && gif->height == 1);
    unsigned char rgb[3];
    assert(gd_get_frame(gif) == 1);
    gd_render_frame(gif, rgb);
    assert(rgb[0] == 255 && rgb[1] == 0 && rgb[2] == 0);
    assert(gd_get_frame(gif) == 0);
    gd_rewind(gif);
    assert(gd_get_frame(gif) == 1);
    gd_close_gif(gif);
    assert(remove("pixel.gif") == 0);
    puts("GIF: red frame, end, rewind");
    return 0;
}
