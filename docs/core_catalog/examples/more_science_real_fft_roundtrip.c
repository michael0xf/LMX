#include <assert.h>
#include <stdio.h>
#include <math.h>
#include "pffft/pffft.h"

int main(void)
{
    PFFFT_Setup *plan=pffft_new_setup(32,PFFFT_REAL);
    float *input=pffft_aligned_malloc(32*sizeof(float));
    float *spectrum=pffft_aligned_malloc(32*sizeof(float));
    float *output=pffft_aligned_malloc(32*sizeof(float));
    assert(plan && input && spectrum && output);
    for(int i=0;i<32;++i) input[i]=1;
    pffft_transform_ordered(plan,input,spectrum,NULL,PFFFT_FORWARD);
    assert(fabsf(spectrum[0]-32)<1e-5f);
    for(int i=1;i<32;++i) assert(fabsf(spectrum[i])<1e-5f);
    pffft_transform_ordered(plan,spectrum,output,NULL,PFFFT_BACKWARD);
    for(int i=0;i<32;++i) assert(fabsf(output[i]/32-1)<1e-5f);
    pffft_aligned_free(output);pffft_aligned_free(spectrum);pffft_aligned_free(input);
    pffft_destroy_setup(plan);
    puts("DC = 32; inverse / 32 restores 32 unit samples");
    return 0;
}
