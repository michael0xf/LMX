#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "lodepng.h"
int main(void) {
    const unsigned char pixels[16]={255,0,0,255,0,255,0,255,0,0,255,128,255,255,255,255};
    unsigned char *png=NULL,*restored=NULL; size_t size=0; unsigned width=0,height=0,error;
    error=lodepng_encode32(&png,&size,pixels,2,2);
    if(error) { free(png); return 1; }
    error=lodepng_decode32(&restored,&width,&height,png,size);
    free(png);
    if(error) { free(restored); return 1; }
    assert(width==2 && height==2 && memcmp(restored,pixels,sizeof pixels)==0);
    free(restored);
    puts("png-rgba-roundtrip: ok"); return 0;
}
