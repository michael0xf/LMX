#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "zstd.h"
int main(void) {
    const char *messages[]={"first packet","second packet: longer and independent"};
    ZSTD_CCtx *context=ZSTD_createCCtx();
    unsigned char packed[128], restored[64];
    size_t count, decoded, length; int i, failed=0;
    if(!context) return 1;
    for(i=0;i<2;++i) {
        length=strlen(messages[i]);
        count=ZSTD_compressCCtx(context,packed,sizeof packed,messages[i],length,1+i*4);
        if(ZSTD_isError(count)) { failed=1; break; }
        decoded=ZSTD_decompress(restored,sizeof restored,packed,count);
        assert(!ZSTD_isError(decoded) && decoded==length);
        assert(memcmp(restored,messages[i],length)==0);
    }
    assert(!ZSTD_isError(ZSTD_freeCCtx(context)));
    if(failed) return 1;
    puts("zstd-reuse-context: ok");
    return 0;
}
