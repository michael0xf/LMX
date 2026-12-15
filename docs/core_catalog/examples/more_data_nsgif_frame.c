#include <assert.h>
#include <stdio.h>
#include <string.h>
#include <nsgif.h>
#include "more_data_bitmap_callbacks.h"

int main(void)
{
    nsgif_bitmap_cb_vt callbacks = {0};
    nsgif_t *decoder;
    nsgif_bitmap_t *bitmap;
    const nsgif_info_t *info;
    unsigned char *pixel;
    callbacks.create = more_data_gif_bitmap_create; callbacks.destroy = free;
    callbacks.get_buffer = more_data_bitmap_buffer;
    assert(nsgif_create(&callbacks, NSGIF_BITMAP_FMT_R8G8B8A8, &decoder) == NSGIF_OK);
    assert(nsgif_data_scan(decoder, sizeof more_data_gif, more_data_gif) == NSGIF_OK);
    nsgif_data_complete(decoder);
    info = nsgif_get_info(decoder);
    assert(info != NULL && info->width == 1 && info->height == 1 && info->frame_count == 1);
    assert(nsgif_frame_decode(decoder, 0, &bitmap) == NSGIF_OK);
    pixel = more_data_bitmap_buffer(bitmap);
    assert(pixel[0] == 255 && pixel[1] == 0 && pixel[2] == 0 && pixel[3] == 255);
    nsgif_destroy(decoder);
    puts("GIF frame 0: RGBA 255, 0, 0, 255");
    return 0;
}
