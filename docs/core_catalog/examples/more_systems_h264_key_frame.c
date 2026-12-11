#include <assert.h>
#include <stdio.h>
#include "minih264e.h"
#include <stdlib.h>
#include <string.h>

int main(void) {
    H264E_create_param_t config = {0};
    config.width = config.height = 16; config.gop = 1; config.const_input_flag = 1; config.num_layers = 1;
    int persistent_size = 0, scratch_size = 0;
    assert(H264E_sizeof(&config, &persistent_size, &scratch_size) == H264E_STATUS_SUCCESS);
    H264E_persist_t *encoder = malloc((size_t)persistent_size);
    H264E_scratch_t *scratch = malloc((size_t)scratch_size);
    unsigned char *pixels = malloc(384);
    assert(encoder && scratch && pixels);
    memset(pixels, 128, 384);
    assert(H264E_init(encoder, &config) == H264E_STATUS_SUCCESS);
    H264E_io_yuv_t frame = {{pixels,pixels+256,pixels+320},{16,8,8}};
    H264E_run_param_t options = {0};
    options.frame_type = H264E_FRAME_TYPE_KEY; options.encode_speed = H264E_SPEED_FASTEST;
    options.desired_frame_bytes = 1000; options.qp_min = 10; options.qp_max = 20;
    unsigned char *encoded = NULL;
    int size = 0, sps = 0, pps = 0, idr = 0;
    assert(H264E_encode(encoder, scratch, &options, &frame, &encoded, &size) == H264E_STATUS_SUCCESS);
    assert(encoded && size > 8);
    for (int i = 0; i + 3 < size; ++i) if (encoded[i] == 0 && encoded[i+1] == 0 && encoded[i+2] == 1) {
        int kind = encoded[i+3] & 31;
        sps |= kind == 7; pps |= kind == 8; idr |= kind == 5;
    }
    assert(sps && pps && idr);
    for (int i = 0; i < 384; ++i) assert(pixels[i] == 128);
    free(pixels); free(scratch); free(encoder);
    puts("H.264 key frame: SPS, PPS and IDR present");
    return 0;
}
