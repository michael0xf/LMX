#include <assert.h>
#include <stdio.h>
#include "dr_mp3.h"

int main(void) {
    const float samples[] = {-1.0f, -0.5f, 0.0f, 0.5f, 1.0f};
    drmp3_int16 pcm[5];
    drmp3dec_f32_to_s16(samples, pcm, 5);
    assert(pcm[0] == -32768 && pcm[1] == -16384 && pcm[2] == 0);
    assert(pcm[3] == 16384 && pcm[4] == 32767);
    puts("PCM16 = -32768, -16384, 0, 16384, 32767");
    return 0;
}
