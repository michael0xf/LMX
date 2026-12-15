#include <assert.h>
#include <stdio.h>
#include "cute_sound.h"
#include "more_systems_fixtures.h"

int main(void) {
    cs_error_t error;
    cs_audio_source_t *source = cs_read_mem_wav(more_systems_wav, MORE_SYSTEMS_WAV_SIZE, &error);
    assert(source && error == CUTE_SOUND_ERROR_NONE);
    assert(cs_get_sample_rate(source) == 8000 && cs_get_channel_count(source) == 1);
    assert(cs_get_sample_count(source) == 4);
    cs_free_audio_source(source);
    assert(cs_read_mem_wav(more_systems_wav, 8, &error) == NULL);
    assert(error == CUTE_SOUND_ERROR_THE_FILE_IS_NOT_A_WAV_FILE);
    puts("cute_sound source: 8000 Hz, mono, 4 samples");
    return 0;
}
