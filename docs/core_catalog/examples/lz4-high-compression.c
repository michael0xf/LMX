#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "lz4.h"
#include "lz4hc.h"
int main(void) {
    char input[4096], fast[4200], dense[4200], restored[4096];
    int i, fast_size, dense_size;
    for (i=0; i<4096; ++i) input[i]=(char)(i%37);
    fast_size=LZ4_compress_default(input,fast,sizeof input,sizeof fast);
    dense_size=LZ4_compress_HC(input,dense,sizeof input,sizeof dense,12);
    if (fast_size<=0 || dense_size<=0) return 1;
    assert(dense_size<=fast_size);
    assert(LZ4_decompress_safe(dense,restored,dense_size,sizeof restored)==4096);
    assert(memcmp(input,restored,sizeof input)==0);
    assert(LZ4_decompress_safe(fast,restored,fast_size,sizeof restored)==4096);
    assert(memcmp(input,restored,sizeof input)==0);
    puts("lz4-high-compression: ok");
    return 0;
}
