#include <assert.h>
#include <stdio.h>
#include "miniaudio.h"

int main(void) {
    const ma_int16 samples[] = {10,20,30,40};
    ma_int16 output[6];
    ma_audio_buffer_ref buffer;
    assert(ma_audio_buffer_ref_init(ma_format_s16, 1, samples, 4, &buffer) == MA_SUCCESS);
    assert(ma_audio_buffer_ref_read_pcm_frames(&buffer, output, 6, MA_TRUE) == 6);
    for (int i = 0; i < 6; ++i) assert(output[i] == samples[i % 4]);
    assert(ma_audio_buffer_ref_seek_to_pcm_frame(&buffer, 3) == MA_SUCCESS);
    assert(ma_audio_buffer_ref_read_pcm_frames(&buffer, output, 2, MA_FALSE) == 1 && output[0] == 40);
    ma_audio_buffer_ref_uninit(&buffer);
    puts("looped PCM = 10, 20, 30, 40, 10, 20");
    return 0;
}
