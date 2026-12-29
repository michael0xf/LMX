/* Build with -Itables and the Commander xxhash, miniz and HTTPS libraries. */
#define _GNU_SOURCE
#define _FILE_OFFSET_BITS 64
#include "../port_checksums.h"
#include <assert.h>

#define SHA_ABC "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"

static void finish(NcSum *s,const char *sha,const char *xx,const char *crc) {
    assert(nc_sum_step(s)==1 && nc_sum_valid(s));
    assert(s->done==s->size && s->fd<0 && !nc_sum_step(s));
    assert(!strcmp(nc_sum_value(s,0),sha));
    assert(!strcmp(nc_sum_value(s,1),xx));
    assert(!strcmp(nc_sum_value(s,2),crc));
}
static int check(NcSum *s,int i,const char *text) {
    nc_sum_edit(s,0,text);
    return nc_sum_check(s,i);
}
int main(void) {
    char dir[]="/tmp/lmx-sum-XXXXXX", left[1024], right[1024];
    assert(mkdtemp(dir) && !chdir(dir) && getcwd(left,sizeof left - 8));
    strcpy(right,left);
    strcat(left,"/left");
    strcat(right,"/right");
    assert(!nc_sum_open(left));
    int a=open(left,O_RDWR|O_CREAT|O_EXCL,0600);
    int b=open(right,O_RDWR|O_CREAT|O_EXCL,0600);
    assert(a>=0 && b>=0 && write(a,"abc",3)==3);
    NcSum *x=nc_sum_open(left), *y=nc_sum_open(right);
    assert(x && y && !strcmp(nc_sum_name(x),"left") && !nc_sum_valid(x));
    finish(y,"e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
           "ef46db3751d8e999","00000000");
    finish(x,SHA_ABC,"44bc2cf5ad770999","352441c2");
    assert(!nc_sum_equal(x,y));
    assert(!check(x,0,"") && !check(x,0,SHA_ABC "0") && !check(x,2,"352441c"));
    assert(!check(x,2,"352441g2") && !check(x,2,"352441c ") && !nc_sum_result(x,2));
    assert(check(x,2,"352441c3")==-1 && nc_sum_result(x,2)==-1);
    nc_sum_edit(x,8,NULL);
    nc_sum_edit(x,1,"2");
    assert(nc_sum_check(x,2)==1 && nc_sum_result(x,2)==1);
    assert(check(x,1,"44BC2CF5AD770999")==1 && check(x,0,SHA_ABC)==1);
    assert(!check(x,2,"xx") && !nc_sum_result(x,2) && nc_sum_result(x,0)==1);
    nc_sum_free(y);

    /* Replace the finished file with identical bytes in a different inode. */
    assert(write(b,"abc",3)==3);
    y=nc_sum_open(right);
    assert(y);
    finish(y,SHA_ABC,"44bc2cf5ad770999","352441c2");
    assert(nc_sum_equal(x,y) && !rename(right,left));
    assert(!check(x,0,SHA_ABC) && x->state<0);
    nc_sum_free(x);
    nc_sum_free(y);
    assert(!close(a));

    /* Two full blocks with NULs across the boundary and a three-byte tail. */
    assert(pwrite(b,"\xff\0\x80",3,65535)==3 && pwrite(b,"Z\0Q",3,131072)==3);
    x=nc_sum_open(left);
    assert(x && !nc_sum_step(x) && x->done==65536 && !nc_sum_valid(x));
    assert(!nc_sum_step(x) && x->done==131072);
    finish(x,"daf2332942d941c85e407083f3f96d3d0639c7ba45915a1e91423e363fb57f9b",
           "ce93d75e4ca09cb8","08e1038f");
    nc_sum_free(x);

    /* Appending cannot alter the original prefix. Check the version at EOF. */
    x=nc_sum_open(left);
    assert(x && !nc_sum_step(x) && x->done==65536);
    assert(pwrite(b,"!",1,131075)==1 && !nc_sum_step(x));
    assert(nc_sum_step(x)==1 && x->state<0 && x->fd<0 && !nc_sum_valid(x));
    nc_sum_free(x);
    assert(!close(b) && !unlink(left) && !chdir("/") && !rmdir(dir));
    puts("PASS SHA-256, XXH64, CRC-32, binary blocks, samples and changed files");
    return 0;
}
