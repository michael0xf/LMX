#include <assert.h>
#include <stdio.h>
#include "minimp3.h"

int main(void) {
    uint8_t frame[417] = {0xff, 0xfb, 0x90, 0x00};
    mp3dec_t decoder;
    mp3dec_frame_info_t info;
    mp3d_sample_t pcm[MINIMP3_MAX_SAMPLES_PER_FRAME];
    mp3dec_init(&decoder);
    int samples = mp3dec_decode_frame(&decoder, frame, sizeof(frame), pcm, &info);
    assert(samples == 1152 && info.channels == 2 && info.hz == 44100);
    assert(info.frame_bytes == 417);
    for (int i = 0; i < samples * info.channels; ++i) assert(pcm[i] == 0);
    puts("MP3: 1152 silent stereo samples at 44100 Hz");
    return 0;
}
