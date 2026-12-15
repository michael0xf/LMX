#include <assert.h>
#include <stdio.h>
#include "dr_wav.h"
#include <string.h>

int main(void) {
    drwav writer, reader;
    drwav_data_format format = {drwav_container_riff, DR_WAVE_FORMAT_PCM, 1, 8000, 16};
    const drwav_int16 samples[] = {-1000, 0, 1000, 2000};
    drwav_int16 restored[4];
    void *bytes = NULL;
    size_t size = 0;
    assert(drwav_init_memory_write(&writer, &bytes, &size, &format, NULL));
    assert(drwav_write_pcm_frames(&writer, 4, samples) == 4);
    assert(drwav_uninit(&writer) == DRWAV_SUCCESS);
    assert(drwav_init_memory(&reader, bytes, size, NULL));
    assert(reader.channels == 1 && reader.sampleRate == 8000 && reader.totalPCMFrameCount == 4);
    assert(drwav_read_pcm_frames_s16(&reader, 4, restored) == 4);
    assert(memcmp(samples, restored, sizeof(samples)) == 0);
    assert(drwav_uninit(&reader) == DRWAV_SUCCESS);
    drwav_free(bytes, NULL);
    puts("WAV: 8000 Hz mono, 4 samples preserved");
    return 0;
}
