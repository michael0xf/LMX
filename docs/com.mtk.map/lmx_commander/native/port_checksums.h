#ifndef NC_PORT_CHECKSUMS_H
#define NC_PORT_CHECKSUMS_H
#include <stdint.h>
#include <limits.h>
#include <port_table_file.h>
#include <mbedtls/sha256.h>
#include <xxhash.h>
#include <miniz.h>

/* The three streams consume the same bytes. Each panel has an independent
 * descriptor and version, so a bad peer cannot invalidate the other file. */
typedef struct {
    char *path;
    CmdFsStat stamp;
    int fd, state;
    long long size, done;
    mbedtls_sha256_context sha;
    XXH64_state_t *xx;
    mz_ulong crc;
    char digest[3][65], input[66];
    int verdict[3];
    unsigned char block[65536];
} NcSum;

static void nc_sum_stop(NcSum *s, int state) {
    if (s->fd>=0) close(s->fd);
    s->fd=-1;
    s->state=state;
}
static void nc_sum_free(NcSum *s) {
    if (!s) return;
    nc_sum_stop(s,-1);
    mbedtls_sha256_free(&s->sha);
    if (s->xx) XXH64_freeState(s->xx);
    free(s->path);
    free(s);
}
static NcSum *nc_sum_open(const char *path) {
    NcSum *s=calloc(1,sizeof *s);
    if (!s) return NULL;
    mbedtls_sha256_init(&s->sha);
    s->fd=nc_tf_source(path);
    if (s->fd<0 || fstat(s->fd,&s->stamp) || (uint64_t)s->stamp.st_size>LLONG_MAX ||
        !(s->path=strdup(path)) || !(s->xx=XXH64_createState()) ||
        XXH64_reset(s->xx,0)!=XXH_OK || mbedtls_sha256_starts(&s->sha,0)) {
        nc_sum_free(s);
        return NULL;
    }
    s->size=(long long)s->stamp.st_size;
    return s;
}
static char *nc_sum_name(NcSum *s) {
    char *p=strrchr(s->path,'/');
    return p?p+1:s->path;
}
static int nc_sum_valid(NcSum *s) {
    if (!s || s->state!=1) return 0;
    if (!nc_tf_current(&s->stamp,s->path)) { s->state=-1; return 0; }
    return 1;
}
/* Zero while reading, one on completion, negative on error or cancellation. */
static int nc_sum_step(NcSum *s) {
    if (!s || s->state) return 0;
    long long left=s->size-s->done;
    if (left) {
        size_t count=left>(long long)sizeof s->block?sizeof s->block:(size_t)left;
        int n=(int)read(s->fd,s->block,count);
        if (n<0 && errno==EINTR) return 0;
        if (n<=0 || mbedtls_sha256_update(&s->sha,s->block,(size_t)n) ||
            XXH64_update(s->xx,s->block,(size_t)n)!=XXH_OK) {
            nc_sum_stop(s,-1);
            return 1;
        }
        s->crc=mz_crc32(s->crc,s->block,(size_t)n);
        s->done+=n;
        if (s->done<s->size) return (s->done-n)/4194304!=s->done/4194304;
    }
    unsigned char sha[32];
    if (mbedtls_sha256_finish(&s->sha,sha) || !nc_tf_current(&s->stamp,s->path)) {
        nc_sum_stop(s,-1);
        return 1;
    }
    nm_hex(s->digest[0],sha,32);
    snprintf(s->digest[1],sizeof s->digest[1],"%016llx",(unsigned long long)XXH64_digest(s->xx));
    snprintf(s->digest[2],sizeof s->digest[2],"%08lx",(unsigned long)s->crc);
    nc_sum_stop(s,1);
    return 1;
}
static char *nc_sum_value(NcSum *s,int i) { return s->digest[i]; }
static int nc_sum_result(NcSum *s,int i) { return s->verdict[i]; }
static int nc_sum_equal(NcSum *a,NcSum *b) {
    return !strcmp(a->digest[0],b->digest[0]) && !strcmp(a->digest[1],b->digest[1]) &&
           !strcmp(a->digest[2],b->digest[2]);
}
/* Retain an extra character so a long pasted value cannot match by truncation. */
static char *nc_sum_edit(NcSum *s,int key,const char *text) {
    size_t n=strlen(s->input);
    if (!key) n=0;
    if (key==8 && n) --n;
    if (text) {
        while (*text && n+1<sizeof s->input) {
            unsigned char c=(unsigned char)*text++;
            if (c>='A' && c<='F') c=(unsigned char)(c+32);
            s->input[n++]=(c>=32 && c<127)?(char)c:'?';
        }
    }
    s->input[n]=0;
    return s->input;
}
static int nc_sum_check(NcSum *s,int i) {
    if (!nc_sum_valid(s)) return 0;
    s->verdict[i]=0;
    if (strlen(s->input)!=strlen(s->digest[i]) ||
        strspn(s->input,nm_digits)!=strlen(s->input)) return 0;
    s->verdict[i]=strcmp(s->input,s->digest[i])?-1:1;
    return s->verdict[i];
}
#endif
