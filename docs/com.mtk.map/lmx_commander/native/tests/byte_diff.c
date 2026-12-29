/* cc -std=c99 -Itables tests/byte_diff.c */
#define _GNU_SOURCE
#define _FILE_OFFSET_BITS 64
#include "../port_byte_diff.h"
#include <assert.h>

static NcBd *pair(void) {
    char left[1024], right[1024];
    assert(getcwd(left,sizeof left - 8));
    strcpy(right,left);
    strcat(left,"/left");
    strcat(right,"/right");
    NcBd *d=nc_bd_new();
    assert(d && !nc_bd_add(d,"./missing"));
    assert(nc_bd_add(d,left) && nc_bd_add(d,right) && nc_bd_current(d));
    assert(!strcmp(nc_bd_name(d,0),"left") && !nc_bd_add(d,left));
    return d;
}
static long long seek_diff(NcBd *d,long long at,int step) {
    int rc;
    do { rc=nc_bd_scan(d,&at,step); } while (!rc);
    assert(rc==1 || rc==2);
    return rc==1?at:-1;
}
static long long parse(NcBd *d,const char *s) {
    nc_bd_input(d,0);
    while (*s) nc_bd_input(d,*s++);
    return nc_bd_offset(d);
}
int main(void) {
    char dir[]="/tmp/lmx-byte-XXXXXX";
    assert(mkdtemp(dir) && !chdir(dir));
    int a=open("left",O_RDWR|O_CREAT|O_EXCL,0600);
    int b=open("right",O_RDWR|O_CREAT|O_EXCL,0600);
    assert(a>=0 && b>=0);
    NcBd *d=pair();
    assert(seek_diff(d,0,1)==-1 && nc_bd_byte(d,0,0)==-1);
    assert(!ftruncate(a,131075) && !ftruncate(b,131075));
    assert(!nc_bd_current(d));
    nc_bd_free(d);

    d=pair();
    long long at=0;
    assert(nc_bd_scan(d,&at,1)==0 && at==65536);
    assert(seek_diff(d,at,1)==-1 && seek_diff(d,131074,-1)==-1);
    nc_bd_free(d);
    assert(pwrite(a,"\xff\x80",2,65535)==2 && !ftruncate(b,131076));
    d=pair();
    assert(nc_bd_size(d,1)==131076 && nc_bd_byte(d,0,65535)==255);
    assert(seek_diff(d,0,1)==65535 && seek_diff(d,65536,1)==65536);
    assert(seek_diff(d,65537,1)==131075 && seek_diff(d,131076,1)==-1);
    assert(nc_bd_byte(d,0,131075)==-1 && nc_bd_byte(d,1,131075)==0);
    assert(seek_diff(d,131075,-1)==131075 && seek_diff(d,131074,-1)==65536);
    assert(seek_diff(d,65535,-1)==65535 && seek_diff(d,65534,-1)==-1);
    assert(parse(d,"")==-1 && parse(d,"0x")==-1 && parse(d,"0xG1")==-1);
    assert(parse(d,"0010")==10 && parse(d,"0Xffff")==65535);
    assert(parse(d,"9223372036854775808")==-1 && parse(d,"0x10000000000000000")==-1);
    assert(parse(d,"131076")==-1 && parse(d,"-1")==-1);
    nc_bd_free(d);

    const long long high=4294967296LL;
    assert(pwrite(a,"!",1,high)==1 && !ftruncate(b,high+1));
    d=pair();
    assert(parse(d,"0x100000000")==high && nc_bd_byte(d,0,high)=='!');
    assert(seek_diff(d,high-1,1)==high && seek_diff(d,high,-1)==high);
    assert(!unlink("left") && !nc_bd_current(d) && nc_bd_scan(d,&at,1)==-1);
    nc_bd_free(d);
    assert(!close(a) && !close(b) && !unlink("right") && !chdir("/") && !rmdir(dir));
    puts("PASS byte offsets, bidirectional scan, EOF, changed input and sparse files");
    return 0;
}
