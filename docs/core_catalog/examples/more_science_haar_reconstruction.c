#include <assert.h>
#include <stdio.h>
#include <math.h>
#include "wavelib.h"

int main(void)
{
    double input[8]={1,2,3,4,5,6,7,8},output[8];
    wave_object wave=wave_init("haar");
    assert(wave!=NULL);
    wt_object transform=wt_init(wave,"dwt",8,1);
    assert(transform!=NULL);
    dwt(transform,input);
    idwt(transform,output);
    for(int i=0;i<8;++i) assert(fabs(output[i]-input[i])<1e-12);
    wt_free(transform);
    wave_free(wave);
    puts("Haar reconstruction = [1, 2, 3, 4, 5, 6, 7, 8]");
    return 0;
}
