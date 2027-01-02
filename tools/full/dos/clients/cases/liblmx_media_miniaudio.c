#include "common.h"
#include "miniaudio/miniaudio.h"

int main(void)
{
    int16_t src[] = {-32768, 0, 16384};
    float out[3];
    ma_pcm_convert(out, ma_format_f32, src, ma_format_s16, 3, ma_dither_mode_none);
    printf("%.1f %.1f %.1f", out[0], out[1], out[2]);
    return 0;
}
