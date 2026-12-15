#include <assert.h>
#include <stdio.h>
#include "jo_mp1.h"
#include <stdlib.h>

int main(void) {
    unsigned char frame[136] = {0xff,0xff,0x40,0x00};
    short *pcm = NULL;
    int count = 0, rate = 0, channels = 0;
    assert(jo_read_mp1(frame, sizeof(frame), &pcm, &count, &rate, &channels));
    assert(pcm && count == 768 && rate == 44100 && channels == 2);
    for (int i = 0; i < count; ++i) assert(pcm[i] == 0);
    free(pcm);
    puts("MPEG Layer I: 384 silent stereo samples at 44100 Hz");
    return 0;
}
