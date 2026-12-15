#include <assert.h>
#include <stdio.h>
#include <libnsbmp.h>
#include "more_data_bitmap_callbacks.h"

int main(void)
{
    bmp_bitmap_callback_vt callbacks = {more_data_bitmap_create, free, more_data_bitmap_buffer};
    bmp_image image;
    unsigned char *pixel;
    assert(bmp_create(&image, &callbacks) == BMP_OK);
    assert(bmp_analyse(&image, sizeof more_data_bmp, more_data_bmp) == BMP_OK);
    assert(image.width == 1 && image.height == 1);
    assert(bmp_decode(&image) == BMP_OK);
    pixel = more_data_bitmap_buffer(image.bitmap);
    assert(pixel[0] == 255 && pixel[1] == 0 && pixel[2] == 0 && pixel[3] == 255);
    bmp_finalise(&image);
    puts("BMP 1 x 1: RGBA 255, 0, 0, 255");
    return 0;
}
