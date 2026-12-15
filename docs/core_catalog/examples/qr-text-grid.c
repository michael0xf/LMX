#include <assert.h>
#include <stdio.h>
#include "qrcodegen.h"
int main(void) {
    uint8_t work[qrcodegen_BUFFER_LEN_MAX], code[qrcodegen_BUFFER_LEN_MAX];
    int size, dark=0, x,y;
    if(!qrcodegen_encodeText("HELLO WORLD",work,code,qrcodegen_Ecc_MEDIUM,1,1,qrcodegen_Mask_0,false)) return 1;
    size=qrcodegen_getSize(code); assert(size==21);
    assert(qrcodegen_getModule(code,0,0));
    assert(!qrcodegen_getModule(code,1,1));
    assert(qrcodegen_getModule(code,3,3));
    for(y=0;y<size;++y) for(x=0;x<size;++x) dark+=qrcodegen_getModule(code,x,y);
    assert(dark>0 && dark<size*size);
    puts("qr-text-grid: ok"); return 0;
}
