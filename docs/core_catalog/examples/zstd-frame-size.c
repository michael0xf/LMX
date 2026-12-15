#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "zstd.h"
int main(void) {
    unsigned char input[512], packed[600], restored[512];
    size_t i, count, decoded;
    for(i=0;i<sizeof input;++i) input[i]=(unsigned char)(i%17);
    count=ZSTD_compress(packed,sizeof packed,input,sizeof input,3);
    if(ZSTD_isError(count)) return 1;
    assert(ZSTD_getFrameContentSize(packed,count)==sizeof input);
    assert(ZSTD_getFrameContentSize(packed,3)==ZSTD_CONTENTSIZE_ERROR);
    decoded=ZSTD_decompress(restored,sizeof restored,packed,count);
    assert(!ZSTD_isError(decoded) && decoded==sizeof input);
    assert(memcmp(input,restored,sizeof input)==0);
    puts("zstd-frame-size: ok");
    return 0;
}
