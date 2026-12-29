/* cc -std=c99 -I"$vendor/xxhash" tests/stats_index.c "$vendor/xxhash/xxhash.c" */
#include "../port_stats.h"
#include <assert.h>
#include <stdio.h>
#include <locale.h>

int main(void) {
    assert(nc_ts_letter('7',0) && nc_ts_letter('x',0));
    assert(!nc_ts_letter('_',0) && !nc_ts_letter(',',1));
    assert(!nc_ts_letter(0x301,0) && nc_ts_letter(0x301,1));
    if(setlocale(LC_CTYPE,"C.UTF-8")) {
        assert(nc_ts_letter(0x451,0) && nc_ts_letter(0x6c34,0));
        assert(!nc_ts_letter(0x1f33f,0));
    }
    NcTsIndex *t=nc_ts_new(8192);
    assert(t && !nc_ts_row(t,1,0));
    char source[8192];
    int pos=0;
    for(int i=0;i<1000;++i) {
        int n=snprintf(source+pos,sizeof source-(size_t)pos,"v%d",i);
        assert(n>0 && nc_ts_add(t,source,i,pos,n));
        pos+=n;
        nc_ts_line(t,i,i%100);
    }
    /* More words than hash buckets. Also test an equal spelling stored at
       another offset, a case variant, and ties in both bounded rankings. */
    memcpy(source+pos,"v3V3",4);
    assert(nc_ts_add(t,source,1000,pos,2));
    assert(nc_ts_add(t,source,1001,pos+2,2));
    assert(nc_ts_add(t,source,1002,2,2));
    nc_ts_finish(t);
    assert(t->count==1001 && nc_ts_size(t,1)==32 && nc_ts_size(t,0)==32);
    assert(nc_ts_row(t,1,0)->line==1 && nc_ts_row(t,1,0)->score==2);
    assert(nc_ts_row(t,1,1)->line==3 && nc_ts_row(t,1,1)->start==6);
    assert(nc_ts_row(t,1,2)->line==0 && nc_ts_row(t,1,2)->score==1);
    assert(nc_ts_row(t,0,0)->line==99 && nc_ts_row(t,0,0)->score==99);
    assert(nc_ts_row(t,0,31)->line==196 && nc_ts_row(t,0,31)->score==96);
    assert(!nc_ts_row(t,0,-1) && !nc_ts_row(t,1,32));
    nc_ts_free(t);
    nc_ts_free(NULL);
    puts("PASS text statistics, word index and stable rankings");
    return 0;
}
