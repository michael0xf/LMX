#include <assert.h>
#include <math.h>
#include <stdio.h>
#include "kiss_fft.h"

int main(void) {
    kiss_fft_cpx interleaved[8] = {{1,0},{2,0},{0,0},{2,0},{-1,0},{2,0},{0,0},{2,0}};
    kiss_fft_cpx left[4], right[4];
    kiss_fft_cfg plan = kiss_fft_alloc(4,0,NULL,NULL);
    assert(plan);
    kiss_fft_stride(plan, interleaved, left, 2);
    kiss_fft_stride(plan, interleaved + 1, right, 2);
    assert(fabsf(left[0].r) < 1e-5f && fabsf(left[1].r - 2) < 1e-5f);
    assert(fabsf(right[0].r - 8) < 1e-5f);
    for (int i = 1; i < 4; ++i) assert(fabsf(right[i].r) < 1e-5f && fabsf(right[i].i) < 1e-5f);
    free(plan);
    puts("left bin 1 = 2; right DC = 8");
    return 0;
}
