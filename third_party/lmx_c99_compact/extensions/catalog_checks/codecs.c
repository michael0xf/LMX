/* One pixel and two PCM frames. No files, window or audio device required. */
#include <stdlib.h>
#include <string.h>
#include "lmx_extras.h"
#include "qoi.h"
#include "miniaudio.h"

#if LMX_EXPECT_NO_AUDIO
#if !defined(MA_NO_DEVICE_IO) || !defined(MA_NO_RUNTIME_LINKING)
#error "The miniaudio consumer must inherit the device-free configuration"
#endif
#elif defined(MA_NO_DEVICE_IO)
#error "The normal audio profile must provide device I/O"
#endif

int main(void)
{
    static const unsigned char wav[] = {
        'R','I','F','F', 40,0,0,0, 'W','A','V','E',
        'f','m','t',' ', 16,0,0,0, 1,0, 1,0,
        0x40,0x1f,0,0, 0x80,0x3e,0,0, 2,0, 16,0,
        'd','a','t','a', 4,0,0,0, 0,0xc0, 0,0x40
    };
    static const unsigned char pixel[] = { 10, 20, 30, 255 };
    qoi_desc image = { 1, 1, 4, QOI_SRGB }, decoded;
    int size = 0;
    void *encoded = qoi_encode(pixel, &image, &size);
    void *result;
    ma_decoder decoder;
    ma_decoder_config config = ma_decoder_config_init(ma_format_f32, 1, 8000);
    ma_uint64 count = 0;
    ma_result status;
    float samples[2];
    int ok;

    if (!encoded) return 1;
    result = qoi_decode(encoded, size, &decoded, 4);
    free(encoded);
    ok = result && decoded.width == 1 && decoded.height == 1 &&
         memcmp(pixel, result, sizeof(pixel)) == 0;
    free(result);
    if (!ok) return 2;

    if (ma_decoder_init_memory(wav, sizeof(wav), &config, &decoder) != MA_SUCCESS) return 3;
    status = ma_decoder_read_pcm_frames(&decoder, samples, 2, &count);
    ma_decoder_uninit(&decoder);
    if (status != MA_SUCCESS || count != 2) return 4;
    return (samples[0] == -0.5f && samples[1] == 0.5f) ? 0 : 5;
}
