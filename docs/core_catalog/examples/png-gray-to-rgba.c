#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include "lodepng.h"
int main(void) {
    const unsigned char gray[4]={0,85,170,255};
    unsigned char *png=NULL,*rgba=NULL; size_t size=0; unsigned w=0,h=0,error,i;
    LodePNGState state;
    error=lodepng_encode_memory(&png,&size,gray,4,1,LCT_GREY,8);
    if(error) { free(png); return 1; }
    lodepng_state_init(&state);
    error=lodepng_inspect(&w,&h,&state,png,size);
    lodepng_state_cleanup(&state);
    if(error) { free(png); return 1; }
    assert(w==4 && h==1);
    error=lodepng_decode32(&rgba,&w,&h,png,size); free(png);
    if(error) { free(rgba); return 1; }
    assert(w==4 && h==1);
    for(i=0;i<4;++i) {
        assert(rgba[4*i]==gray[i] && rgba[4*i+1]==gray[i] && rgba[4*i+2]==gray[i]);
        assert(rgba[4*i+3]==255);
    }
    free(rgba); puts("png-gray-to-rgba: ok"); return 0;
}
