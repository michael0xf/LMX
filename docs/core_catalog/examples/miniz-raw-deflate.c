#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "miniz.h"
int main(void) {
    unsigned char input[256], restored[256]; size_t i, packed_size=0, decoded;
    void *packed;
    for(i=0;i<256;++i) input[i]=(unsigned char)(i%2 ? 0x55 : 0xaa);
    packed=tdefl_compress_mem_to_heap(input,sizeof input,&packed_size,128);
    if(!packed) return 1;
    decoded=tinfl_decompress_mem_to_mem(restored,sizeof restored,packed,packed_size,0);
    mz_free(packed);
    assert(decoded==sizeof input);
    assert(memcmp(input,restored,sizeof input)==0);
    puts("miniz-raw-deflate: ok"); return 0;
}
