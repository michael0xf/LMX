#include "common.h"
#include "cute_headers/cute_sound.h"

int main(void)
{
    unsigned char wav[44 + 2048] =
        "RIFF\x24\x08\0\0WAVEfmt \x10\0\0\0\x01\0\x01\0\x80\x3e\0\0\0\x7d\0\0\x02\0\x10\0"
        "data\0\x08\0\0";
    cs_audio_source_t *s = cs_read_mem_wav(wav, sizeof wav, 0);
    CHECK(s);
    printf("%d %d %d", cs_get_sample_rate(s), cs_get_channel_count(s), cs_get_sample_count(s));
    cs_free_audio_source(s);
    return 0;
}
