#include "common.h"
#include "dr_libs/dr_mp3.h"

int main(void)
{
    float x[] = {-0.5, 0.5};
    drmp3_int16 out[2];
    drmp3dec_f32_to_s16(x, out, 2);
    printf("%d %d", out[0], out[1]);
    return 0;
}
