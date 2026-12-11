#include <assert.h>
#include <stdio.h>
#include "qrcodegen.h"
int main(void) {
    uint8_t data[qrcodegen_BUFFER_LEN_MAX], code[qrcodegen_BUFFER_LEN_MAX]; int i;
    for(i=0;i<40;++i) data[i]=(uint8_t)(i*7);
    assert(!qrcodegen_encodeBinary(data,40,code,qrcodegen_Ecc_MEDIUM,1,1,qrcodegen_Mask_1,false));
    for(i=0;i<40;++i) data[i]=(uint8_t)(i*7);
    if(!qrcodegen_encodeBinary(data,40,code,qrcodegen_Ecc_MEDIUM,1,4,qrcodegen_Mask_1,false)) return 1;
    assert(qrcodegen_getSize(code)==29);
    assert(qrcodegen_getModule(code,28,0));
    assert(!qrcodegen_getModule(code,27,1));
    puts("qr-binary-capacity: ok"); return 0;
}
