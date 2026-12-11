#include <assert.h>
#include <stdio.h>
#include "jo_mpeg.h"
#include "pl_mpeg.h"

int main(void) {
    unsigned char pixels[1024], rgb[768];
    for (int i = 0; i < 256; ++i) { pixels[4*i]=128; pixels[4*i+1]=128; pixels[4*i+2]=128; pixels[4*i+3]=255; }
    FILE *file = tmpfile();
    assert(file);
    for (int n = 0; n < 4; ++n) jo_write_mpeg(file, pixels, 16, 16, 25);
    assert(fflush(file) == 0);
    rewind(file);
    plm_buffer_t *buffer = plm_buffer_create_with_file(file, 0);
    assert(buffer);
    plm_video_t *decoder = plm_video_create_with_buffer(buffer, 1);
    assert(decoder);
    plm_video_set_no_delay(decoder, 1);
    for (int n = 0; n < 4; ++n) {
        plm_frame_t *frame = plm_video_decode(decoder);
        assert(frame && frame->width == 16 && frame->height == 16);
        assert(plm_video_get_framerate(decoder) == 25.0);
        plm_frame_to_rgb(frame, rgb, 48);
        for (int i = 0; i < 768; ++i) assert(rgb[i] >= 126 && rgb[i] <= 130);
    }
    assert(plm_video_decode(decoder) == NULL);
    plm_video_destroy(decoder);
    assert(fclose(file) == 0);
    puts("MPEG-1: 4 grey 16x16 frames at 25 fps");
    return 0;
}
