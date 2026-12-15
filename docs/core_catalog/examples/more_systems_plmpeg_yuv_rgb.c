#include <assert.h>
#include <stdio.h>
#include "pl_mpeg.h"

int main(void) {
    unsigned char luma[] = {16,235,16,235}, cb[] = {128}, cr[] = {128}, rgb[12];
    plm_frame_t frame = {0};
    frame.width = frame.height = 2;
    frame.y.width = frame.y.height = 2; frame.y.data = luma;
    frame.cb.width = frame.cb.height = 1; frame.cb.data = cb;
    frame.cr.width = frame.cr.height = 1; frame.cr.data = cr;
    plm_frame_to_rgb(&frame, rgb, 6);
    for (int i = 0; i < 4; ++i) for (int c = 0; c < 3; ++c)
        assert(rgb[3*i+c] == (i % 2 ? 254 : 0));
    puts("YCbCr -> RGB: black 0, white 254");
    return 0;
}
