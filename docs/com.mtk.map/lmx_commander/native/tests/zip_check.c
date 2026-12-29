/* In native, with vendor pointing at third_party/lmx_c99_compact/vendor:
   gcc -std=c99 -D_POSIX_C_SOURCE=200809L -O1 -g -Wall -Wextra -Werror \
       -Wno-unused-function -fsanitize=address,undefined -fno-omit-frame-pointer -no-pie \
       -Itables -I"$vendor/miniz" -DMINIZ_NO_DEFLATE_APIS -DMINIZ_NO_ZLIB_APIS \
       -DMINIZ_NO_ZLIB_COMPATIBLE_NAMES tests/zip_check.c "$vendor/miniz/miniz.c" \
       "$vendor/miniz/miniz_tinfl.c" "$vendor/miniz/miniz_zip.c" -o zip_check
   ASAN_OPTIONS=detect_leaks=0:halt_on_error=1 UBSAN_OPTIONS=halt_on_error=1 ./zip_check */
#define _GNU_SOURCE
#define _FILE_OFFSET_BITS 64
#define NC_ZC_FILE_LIMIT 131072ULL
#define NC_ZC_TOTAL_LIMIT 262144ULL
#include "../port_zip_check.h"
#include <assert.h>

/* Raw DEFLATE of 131072 zero bytes, independently produced by zlib. */
static const unsigned char compressed[143]={
    0xed,0xc1,0x31,1,[7]=0xc2,0xa0,0xf5,0x4f,0xed,0x61,0x0d,0xa0,[142]=0x6e
};
typedef struct {
    const char *name;
    const void *data;
    unsigned packed, size, crc, method, flags;
} Entry;
static const Entry entries[]={
    {"same","abc",3,3,0x352441c2,0,0},
    {"same",compressed,sizeof compressed,131072,0x7ee8cdcd,8,0},
    {"empty","",0,0,0,0,0},
    {"dir/","",0,0,0,0,0},
    {"bad-empty","",0,0,1,0,0},
    {"encrypted","0123456789abcdef",16,3,0,8,1},
    {"unsupported","abc",3,3,0x352441c2,12,0},
    {"broken","\x07",1,1,0,8,0}, /* reserved DEFLATE block type */
    {"tail","abc",3,3,0x352441c2,0,0}
};

/* Write the exact headers and payloads, including intentionally bad ones.
   The application builds miniz without ZIP writing support. */
static unsigned char image[4096];
static unsigned used;
static void append(const void *data,unsigned n) {
    assert(n<=sizeof image-used);
    memcpy(image+used,data,n);
    used+=n;
}
static void u16(unsigned v) {
    unsigned char b[2]={(unsigned char)v,(unsigned char)(v>>8)};
    append(b,2);
}
static void u32(unsigned v) { u16(v); u16(v>>16); }
static void build(const Entry *files,unsigned count) {
    unsigned offset[16], central=0;
    assert(count<=16);
    used=0;
    for (int directory=0;directory<=1;++directory) {
        if (directory) central=used;
        for (unsigned i=0;i<count;++i) {
            const Entry *e=&files[i];
            unsigned n=(unsigned)strlen(e->name);
            if (directory) { u32(0x02014b50); u16(20); }
            else { offset[i]=used; u32(0x04034b50); }
            u16(20); u16(e->flags); u16(e->method); u16(0); u16(0x21);
            u32(e->crc); u32(e->packed); u32(e->size); u16(n); u16(0);
            if (directory) { u16(0); u16(0); u16(0); u32(0); u32(offset[i]); }
            append(e->name,n);
            if (!directory) append(e->data,e->packed);
        }
    }
    unsigned size=used-central;
    u32(0x06054b50); u16(0); u16(0); u16(count); u16(count);
    u32(size); u32(central); u16(0);
}
static char path[1024];
static void save(const char *name) {
    int fd=open(name,O_CREAT|O_TRUNC|O_WRONLY,0600);
    assert(fd>=0 && write(fd,image,used)==used && !close(fd));
}
static int run(NcZc *z,int index) {
    int rc=nc_zc_begin(z,index);
    for (int i=0;!rc;++i) {
        assert(i<64);
        rc=nc_zc_step(z);
    }
    return rc;
}

int main(void) {
    char dir[]="/tmp/lmx-zip-XXXXXX";
    assert(mkdtemp(dir) && !chdir(dir) && getcwd(path,sizeof path-16));
    strcat(path,"/source.zip");
    build(entries,sizeof entries/sizeof entries[0]);
    save(path);
    CmdFsStat before,after;
    assert(!stat(path,&before));
    NcZc *z=nc_zc_open(path);
    assert(z && z->count==9 && !z->total && nc_zc_current(z));
    const int expected[]={1,1,1,2,7,3,4,8,1};
    for (int i=0;i<z->count;++i) {
        char name[64];
        const Entry *e=&entries[i];
        assert(mz_zip_reader_get_filename(nc_zc_zip(z),i,name,sizeof name));
        assert(!strcmp(name,e->name) && nc_zc_info(z,i));
        assert(z->packed==e->packed && z->unpacked==e->size);
        assert(z->method==(int)e->method && z->crc==e->crc);
        assert(run(z,i)==expected[i]);
    }
    assert(z->total==131078);
    nc_zc_free(z);
    unsigned char actual[sizeof image+1];
    int fd=open(path,O_RDONLY);
    assert(fd>=0 && read(fd,actual,sizeof actual)==used && !close(fd));
    assert(!memcmp(image,actual,used) && !stat(path,&after) && nm_equal(&before,&after));

    image[30+strlen(entries[0].name)]^=1;
    save(path);
    z=nc_zc_open(path);
    assert(z && run(z,0)==7 && run(z,1)==1);
    nc_zc_free(z);
    assert(!truncate(path,used-23) && !nc_zc_open(path));
    assert(nc_zc_error() && *nc_zc_error());

    build(entries,2);
    save(path);
    z=nc_zc_open(path);
    assert(z && run(z,0)==1 && !nc_zc_begin(z,1) && !nc_zc_step(z));
    unsigned long long partial=z->total;
    assert(partial>3 && partial<=65539);
    nc_zc_stop(z);
    assert(!nc_zc_zip(z) && z->count==2 && z->total==partial && nc_zc_info(z,1));
    assert(z->unpacked==131072 && z->crc==0x7ee8cdcd);
    nc_zc_free(z);

    build(NULL,0);
    save(path);
    z=nc_zc_open(path);
    assert(z && !z->count && !z->total && !nc_zc_info(z,0));
    nc_zc_free(z);

    build(entries,2);
    save(path);
    z=nc_zc_open(path);
    assert(z && !z->total && !nc_zc_begin(z,1) && !nc_zc_step(z));
    save("replacement.zip");
    assert(!rename("replacement.zip",path) && !nc_zc_current(z));
    assert(nc_zc_step(z)==9);
    nc_zc_free(z);

    Entry limits[]={entries[1],entries[1],entries[0],entries[3],entries[5],entries[6]};
    build(limits,6);
    save(path);
    z=nc_zc_open(path);
    assert(z && run(z,0)==1 && run(z,1)==1 && z->total==NC_ZC_TOTAL_LIMIT);
    assert(run(z,2)==6 && z->total==NC_ZC_TOTAL_LIMIT);
    assert(run(z,3)==2 && run(z,4)==3 && run(z,5)==4 && z->total==NC_ZC_TOTAL_LIMIT);
    nc_zc_free(z);

    /* Only the remaining budget may be consumed in a partial entry. */
    limits[1]=entries[0];
    limits[2]=entries[1];
    build(limits,3);
    save(path);
    z=nc_zc_open(path);
    assert(z && run(z,0)==1 && run(z,1)==1 && run(z,2)==6);
    assert(z->total==NC_ZC_TOTAL_LIMIT);
    nc_zc_free(z);

    /* Independent zlib stream with one byte over the per-file limit. */
    unsigned char over[143];
    memcpy(over,compressed,sizeof over);
    over[12]=0x63; over[13]=0x0c;
    limits[0]=(Entry){"large",over,sizeof over,131073,0x37a9b94d,8,0};
    limits[1]=limits[0];
    limits[1].size=131072;  /* Undeclared excess must also stop the stream. */
    limits[2]=entries[0];
    build(limits,3);
    save(path);
    z=nc_zc_open(path);
    assert(z && run(z,0)==5 && !z->total);
    assert(run(z,1)==5 && z->total==NC_ZC_FILE_LIMIT && run(z,2)==1);
    nc_zc_free(z);
    assert(!unlink(path) && !chdir("/") && !rmdir(dir));
    puts("PASS ZIP records, CRC, limits, cancellation, replacement and unchanged source");
    return 0;
}
