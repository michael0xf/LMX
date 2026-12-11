#include <assert.h>
#include <stdio.h>
#include "dr_flac.h"
#include "more_systems_fixtures.h"

int main(void) {
    drflac *decoder = drflac_open_memory(more_systems_flac, MORE_SYSTEMS_FLAC_SIZE, NULL);
    assert(decoder && decoder->channels == 1 && decoder->sampleRate == 8000);
    drflac_int16 pcm[4];
    assert(drflac_read_pcm_frames_s16(decoder, 4, pcm) == 4);
    assert(pcm[0] == -1000 && pcm[1] == 0 && pcm[2] == 1000 && pcm[3] == 2000);
    assert(drflac_read_pcm_frames_s16(decoder, 1, pcm) == 0);
    drflac_close(decoder);
    puts("FLAC samples = -1000, 0, 1000, 2000");
    return 0;
}
