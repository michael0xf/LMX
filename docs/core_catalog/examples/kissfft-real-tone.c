#include <assert.h>
#include <math.h>
#include <stdio.h>
#include "kiss_fftr.h"

int main(void) {
    kiss_fft_scalar input[8] = {1,0,-1,0,1,0,-1,0}, restored[8];
    kiss_fft_cpx spectrum[5];
    kiss_fftr_cfg forward = kiss_fftr_alloc(8,0,NULL,NULL);
    kiss_fftr_cfg inverse = kiss_fftr_alloc(8,1,NULL,NULL);
    assert(forward && inverse);
    kiss_fftr(forward, input, spectrum);
    for (int k = 0; k < 5; ++k) {
        assert(fabsf(spectrum[k].r - (k == 2 ? 4.0f : 0.0f)) < 1e-5f);
        assert(fabsf(spectrum[k].i) < 1e-5f);
    }
    kiss_fftri(inverse, spectrum, restored);
    for (int i = 0; i < 8; ++i) assert(fabsf(restored[i] / 8 - input[i]) < 1e-5f);
    free(inverse);
    free(forward);
    puts("bin 2 = 4; eight samples restored");
    return 0;
}
