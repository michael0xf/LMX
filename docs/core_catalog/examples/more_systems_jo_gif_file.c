#include <assert.h>
#include <stdio.h>
#include "jo_gif.h"
#include "gifdec.h"

int main(void) {
    unsigned char pixels[64];
    for (int i = 0; i < 16; ++i) { pixels[4*i]=255; pixels[4*i+1]=0; pixels[4*i+2]=0; pixels[4*i+3]=255; }
    jo_gif_t writer = jo_gif_start("palette.gif", 4, 4, 0, 255);
    assert(writer.fp);
    jo_gif_frame(&writer, pixels, 5, false);
    jo_gif_end(&writer);
    gd_GIF *reader = gd_open_gif("palette.gif");
    assert(reader && reader->width == 4 && reader->height == 4);
    assert(gd_get_frame(reader) == 1 && reader->gce.delay == 5);
    unsigned char rgb[48];
    gd_render_frame(reader, rgb);
    for (int i = 0; i < 16; ++i) assert(rgb[3*i] >= 240 && rgb[3*i+1] <= 16 && rgb[3*i+2] <= 16);
    assert(gd_get_frame(reader) == 0);
    gd_close_gif(reader);
    assert(remove("palette.gif") == 0);
    puts("jo_gif: red 4x4 frame, delay = 5 cs");
    return 0;
}
