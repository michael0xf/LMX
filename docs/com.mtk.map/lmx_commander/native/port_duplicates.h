#ifndef NC_DUPLICATES_H
#define NC_DUPLICATES_H
#include <port_table_file.h>
#include <xxhash.h>
#include <stdint.h>

/* One contiguous row array, two buffers shared by every comparison. */
typedef struct {
    char *path;
    uint64_t dev, ino, size, hash;
    int64_t mtime, ctime;
    int mns, cns, group, anchor;
} NcDxRow;
typedef struct {
    NcDxRow *row;
    int n, capacity, a, b;
    XXH64_state_t *hash;
    unsigned char left[131072], right[131072];
} NcDx;
static NcDx *nc_dx_new(void) {
    NcDx *d=calloc(1,sizeof *d);
    if(d) {
        d->a=d->b=-1;
        if(!(d->hash=XXH64_createState())) { free(d); return NULL; }
    }
    return d;
}
static void nc_dx_done(NcDx *d) {
    if(d->a>=0) close(d->a);
    if(d->b>=0) close(d->b);
    d->a=d->b=-1;
}
static void nc_dx_free(NcDx *d) {
    if(!d) return;
    nc_dx_done(d);
    XXH64_freeState(d->hash);
    for(int i=0;i<d->n;i++) free(d->row[i].path);
    free(d->row);
    free(d);
}
static int nc_dx_add(NcDx *d,const char *path) {
    CmdFsStat s;
    if(!path || !nc_tf_version(path,&s)) return 0;
    if(d->n==d->capacity) {
        if(d->n>=1048576) return -1;
        int n=d->n?2*d->n:32;
        NcDxRow *p=realloc(d->row,n*sizeof *p);
        if(!p) return -1;
        d->row=p; d->capacity=n;
    }
    char *name=strdup(path);
    if(!name) return -1;
    d->row[d->n++]=(NcDxRow){name,s.st_dev,s.st_ino,s.st_size,0,
        s.st_mtim.tv_sec,s.st_ctim.tv_sec,s.st_mtim.tv_nsec,s.st_ctim.tv_nsec,0,-1};
    return 1;
}
static int nc_dx_sorted(const void *a,const void *b) {
    const NcDxRow *x=a,*y=b;
    if(x->size!=y->size) return x->size<y->size?-1:1;
    if(x->hash!=y->hash) return x->hash<y->hash?-1:1;
    if(x->dev!=y->dev) return x->dev<y->dev?-1:1;
    if(x->ino!=y->ino) return x->ino<y->ino?-1:1;
    return strcmp(x->path,y->path);
}
static int nc_dx_group(const void *a,const void *b) {
    const NcDxRow *x=a,*y=b;
    if(x->group!=y->group) return y->group-x->group;
    return strcmp(x->path,y->path);
}
static int nc_dx_sort(NcDx *d,int phase) {
    if(d->n) qsort(d->row,d->n,sizeof *d->row,phase==3?nc_dx_group:nc_dx_sorted);
    if(phase==1) {
        int n=0;
        for(int i=0;i<d->n;i++) {
            NcDxRow *x=d->row+i;
            if(n && x->dev==d->row[n-1].dev && x->ino==d->row[n-1].ino)
                free(x->path);
            else d->row[n++]=*x;
        }
        d->n=n;
    }
    int n=0;
    while(n<d->n && d->row[n].group>0) n++;
    return n;
}
static NcDxRow *nc_dx_row(NcDx *d,int i) {
    return i<0||i>=d->n?NULL:d->row+i;
}
static int nc_dx_valid(int fd,NcDxRow *r) {
    CmdFsStat s,t;
    return fd>=0 && !fstat(fd,&s) && nc_tf_version(r->path,&t) && nm_equal(&s,&t) &&
        r->dev==(uint64_t)s.st_dev && r->ino==(uint64_t)s.st_ino &&
        r->size==(uint64_t)s.st_size && r->mtime==s.st_mtim.tv_sec &&
        r->mns==s.st_mtim.tv_nsec && r->ctime==s.st_ctim.tv_sec && r->cns==s.st_ctim.tv_nsec;
}
/* One chunk per tick. Return 0 for more input, 1 for a complete read
 * or an exact match, 2 for a difference, -1 for changed/unreadable input. */
static int nc_dx_chunk(NcDx *d,int i,int j) {
    NcDxRow *a=d->row+i,*b=j<0?NULL:d->row+j;
    if(d->a<0) {
        d->a=nc_tf_source(a->path);
        if(!nc_dx_valid(d->a,a)) goto error;
        if(b) {
            d->b=nc_tf_source(b->path);
            if(!nc_dx_valid(d->b,b)) goto error;
        } else XXH64_reset(d->hash,0);
    }
    int n=read(d->a,d->left,sizeof d->left);
    if(n<0) goto error;
    if(b) {
        int m=read(d->b,d->right,sizeof d->right);
        if(m<0) goto error;
        if(n!=m || memcmp(d->left,d->right,n)) { nc_dx_done(d); return 2; }
    } else if(n) XXH64_update(d->hash,d->left,n);
    if(n) return 0;
    if(!nc_dx_valid(d->a,a) || (b && !nc_dx_valid(d->b,b))) goto error;
    if(!b) a->hash=XXH64_digest(d->hash);
    nc_dx_done(d);
    return 1;
error:
    nc_dx_done(d);
    return -1;
}
#endif
