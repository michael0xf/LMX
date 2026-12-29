#ifndef NC_PORT_BYTE_DIFF_H
#define NC_PORT_BYTE_DIFF_H
#include <port_table_file.h>
#include <limits.h>
#include <stdint.h>

/* A separate read cache per descriptor. No whole-file buffer or index of
   differences. All positions, including those entered in hex, are byte offsets. */
typedef struct {
    char *path;
    CmdFsStat stamp;
    int fd, used;
    long long first, size;
    unsigned char bytes[65536];
} NcBdFile;
typedef struct {
    NcBdFile side[2];
    long long length;
    int count, failed;
    char query[24];
} NcBd;

static NcBd *nc_bd_new(void) { return calloc(1,sizeof(NcBd)); }
static void nc_bd_free(NcBd *d) {
    if (!d) return;
    for (int i=0; i<d->count; ++i) {
        close(d->side[i].fd);
        free(d->side[i].path);
    }
    free(d);
}
static int nc_bd_add(NcBd *d, const char *path) {
    if (!d || !path || d->count==2) return 0;
    NcBdFile *f=&d->side[d->count];
    f->fd=nc_tf_source(path);
    if (f->fd<0) return 0;
    if (fstat(f->fd,&f->stamp) || (uint64_t)f->stamp.st_size>LLONG_MAX ||
        !(f->path=strdup(path))) {
        close(f->fd);
        return 0;
    }
    f->size=(long long)f->stamp.st_size;
    if (f->size>d->length) d->length=f->size;
    ++d->count;
    return 1;
}
static char *nc_bd_name(NcBd *d,int side) {
    char *s=d->side[side].path, *p=strrchr(s,'/');
    return p?p+1:s;
}
static long long nc_bd_size(NcBd *d,int side) { return d->side[side].size; }
static int nc_bd_current(NcBd *d) {
    for (int i=0; i<d->count; ++i)
        if (!nc_tf_current(&d->side[i].stamp,d->side[i].path)) d->failed=1;
    return !d->failed;
}
static int nc_bd_load(NcBd *d,NcBdFile *f,long long at) {
    if (d->failed || at<0 || at>=f->size) return 0;
    if (at>=f->first && at-f->first<f->used) return 1;
    f->first=at-at%(long long)sizeof f->bytes;
    f->used=0;
    long long left=f->size-f->first;
    int n=left>(long long)sizeof f->bytes ? (int)sizeof f->bytes : (int)left;
    while (f->used<n) {
        int got=(int)pread(f->fd,f->bytes+f->used,n-f->used,f->first+f->used);
        if (got<0 && errno==EINTR) continue;
        if (got<=0) { d->failed=1; return 0; }
        f->used+=got;
    }
    return 1;
}
/* Borrow the unread suffix of the cache until the next load on this side. */
static unsigned char *nc_bd_block(NcBd *d,int side,long long at,int *count) {
    NcBdFile *f=&d->side[side];
    if (!nc_bd_load(d,f,at)) return NULL;
    int offset=(int)(at-f->first);
    *count=f->used-offset;
    return f->bytes+offset;
}
static int nc_bd_byte(NcBd *d,int side,long long at) {
    NcBdFile *f=&d->side[side];
    return nc_bd_load(d,f,at)?(int)f->bytes[at-f->first]:-1;
}
/* Visit at most the rest of one aligned block, in either direction.
   1 found, 0 more data, 2 exhausted, -1 changed or unreadable. */
static int nc_bd_scan(NcBd *d,long long *offset,int direction) {
    long long pos=*offset;
    if (!d || d->count!=2 || (direction!=1 && direction!=-1) || d->failed) return -1;
    if (pos<0 || pos>=d->length) return 2;
    NcBdFile *a=d->side, *b=a+1;
    if (!nc_bd_load(d,a,pos) || !nc_bd_load(d,b,pos)) return d->failed?-1:1;
    int i=(int)(pos-a->first), n=a->used<b->used?a->used:b->used;
    int first=direction>0?i:0, count=direction>0?n-i:i+1;
    if (memcmp(a->bytes+first,b->bytes+first,(size_t)count)) {
        while (a->bytes[i]==b->bytes[i]) i+=direction;
        *offset=a->first+i;
        return 1;
    }
    *offset=direction>0?a->first+n:a->first-1;
    return *offset<0 || *offset>=d->length?2:0;
}
static char *nc_bd_input(NcBd *d,int c) {
    size_t n=strlen(d->query);
    if (!c) d->query[0]=0;
    else if (c==8 && n) d->query[n-1]=0;
    else if (c>=32 && c<127 && n+1<sizeof d->query) {
        d->query[n]=(char)c;
        d->query[n+1]=0;
    }
    return d->query;
}
static long long nc_bd_offset(NcBd *d) {
    const char *s=d->query;
    int base=10;
    long long result=0;
    if (s[0]=='0' && (s[1]=='x'||s[1]=='X')) { base=16; s+=2; }
    if (!*s) return -1;
    for (;*s;++s) {
        int digit=*s>='0' && *s<='9'?*s-'0':
                  *s>='a' && *s<='f'?*s-'a'+10:
                  *s>='A' && *s<='F'?*s-'A'+10:16;
        if (digit>=base || result>(LLONG_MAX-digit)/base) return -1;
        result=result*base+digit;
    }
    return result<d->length?result:-1;
}
#endif
