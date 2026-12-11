#include <assert.h>
#include <math.h>
#include <stdio.h>
#include "kiss_fft.h"

int main(void) {
    kiss_fft_cpx input[4] = {{1,0},{2,0},{3,0},{0,0}};
    kiss_fft_cpx filter[4] = {{1,0},{-1,0},{0,0},{0,0}};
    kiss_fft_cpx a[4], b[4], product[4], output[4];
    float expected[4] = {1,1,1,-3};
    kiss_fft_cfg forward = kiss_fft_alloc(4,0,NULL,NULL);
    kiss_fft_cfg inverse = kiss_fft_alloc(4,1,NULL,NULL);
    assert(forward && inverse);
    kiss_fft(forward, input, a);
    kiss_fft(forward, filter, b);
    for (int i = 0; i < 4; ++i) {
        product[i].r = a[i].r * b[i].r - a[i].i * b[i].i;
        product[i].i = a[i].r * b[i].i + a[i].i * b[i].r;
    }
    kiss_fft(inverse, product, output);
    for (int i = 0; i < 4; ++i) {
        assert(fabsf(output[i].r / 4 - expected[i]) < 1e-5f);
        assert(fabsf(output[i].i) < 1e-5f);
    }
    free(inverse);
    free(forward);
    puts("filtered samples = [1, 1, 1, -3]");
    return 0;
}
