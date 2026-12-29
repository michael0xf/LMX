#ifndef NC_SOURCE_VIEW_H
#define NC_SOURCE_VIEW_H
#include <port_table_file.h>

/* Keep original byte offsets for every navigator, even with mixed line endings. */
typedef struct {
    int fd, size, used, lines;
    char *path, *data;
    int *offset;
    CmdFsStat stamp;
    char text[12289];
} NcSourceView;
static void nc_sv_free(NcSourceView *v) {
    if(!v) return;
    if(v->fd>=0) close(v->fd);
    free(v->path); free(v->data); free(v->offset); free(v);
}
static NcSourceView *nc_sv_open(const char *path) {
    NcSourceView *v=calloc(1,sizeof *v);
    if(!v) return NULL;
    v->fd=nc_tf_source(path);
    if(v->fd<0 || fstat(v->fd,&v->stamp) || (uint64_t)v->stamp.st_size>4194304 ||
       !(v->path=strdup(path)) || !(v->data=malloc((size_t)v->stamp.st_size+1))) {
        nc_sv_free(v); return NULL;
    }
    v->size=(int)v->stamp.st_size;
    return v;
}
static int nc_sv_utf(const unsigned char *s,int n) {
    int lines=1;
    for(int i=0;i<n;) {
        int a=s[i++];
        if(a=='\n' || (a=='\r' && (i==n || s[i]!='\n'))) lines++;
        if(!a) return 0;
        if(a<128) continue;
        int more=a<224?1:a<240?2:3;
        if(a<194 || a>244 || n-i<more || (a==224 && s[i]<160) ||
           (a==237 && s[i]>=160) || (a==240 && s[i]<144) || (a==244 && s[i]>=144)) return 0;
        while(more--) if((s[i++]&192)!=128) return 0;
    }
    return lines;
}
static int nc_sv_read(NcSourceView *v) {
    int left=v->size-v->used;
    if(left) {
        int n=read(v->fd,v->data+v->used,left<65536?left:65536);
        if(n<=0) return -1;
        v->used+=n;
        if(v->used!=v->size) return 0;
    }
    close(v->fd); v->fd=-1;
    if(!nc_tf_current(&v->stamp,v->path)) return -1;
    v->data[v->size]=0;
    int lines=nc_sv_utf((unsigned char *)v->data,v->size);
    if(!lines || !(v->offset=malloc((lines+1)*sizeof(int)))) return -1;
    v->offset[v->lines++]=0;
    for(int i=0;i<v->size;i++)
        if(v->data[i]=='\n' || (v->data[i]=='\r' && v->data[i+1]!='\n'))
            v->offset[v->lines++]=i+1;
    v->offset[v->lines]=v->size;
    return 1;
}
static int nc_sv_line(NcSourceView *v,int pos) {
    int lo=0,hi=v->lines;
    while(lo+1<hi) {
        int mid=(lo+hi)/2;
        if(v->offset[mid]>pos) hi=mid; else lo=mid;
    }
    return lo;
}
static char *nc_sv_slice(NcSourceView *v,int i,int skip) {
    if(i<0 || i>=v->lines) return "";
    int start=v->offset[i], end=v->offset[i+1], n=0;
    if(skip>end-start) skip=end-start;
    int j=start+skip;
    while(j<end && (v->data[j]&192)==128) j++;
    while(j<end && n<12284) {
        unsigned char x=v->data[j++];
        if(x=='\n' || x=='\r') break;
        v->text[n++]=x<32 || x==127?' ':x;
        while(j<end && (v->data[j]&192)==128) v->text[n++]=v->data[j++];
    }
    v->text[n]=0;
    return v->text;
}
#endif
