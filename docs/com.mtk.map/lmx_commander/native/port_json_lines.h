#ifndef NC_PORT_JSON_LINES_H
#define NC_PORT_JSON_LINES_H
#include <errno.h>
#include <stdint.h>
#include "port_source_view.h"
#include "port_json_tree.h"

/* Borrow the validated UTF-8 snapshot and its line offsets. Keep only
   the first error byte per record, or -1 for a complete JSON value. */
typedef struct {
    NcSourceView *source;
    int count, done, errors;
    int bad[];
} NcJl;

static NcJl *nc_jl_new(NcSourceView *v) {
    if (!v || !v->offset || !v->data || v->lines<1) return NULL;
    int count=v->lines-(v->offset[v->lines-1]==v->size);
    NcJl *j=malloc(sizeof *j+(size_t)count*sizeof(int));
    if (!j) return NULL;
    j->source=v;
    j->count=count;
    j->done=j->errors=0;
    return j;
}

static void nc_jl_free(NcJl *j) { free(j); }

/* nc_jt_parse reads a sentinel after a scalar. Isolate the physical line
   during that call, then restore its original terminator even on failure.
   The returned tree uses byte ranges relative to the borrowed line. */
static NcJt *nc_jl_parse(NcSourceView *v,int row,int *bad) {
    int start=v->offset[row], end=v->offset[row+1];
    if (end>start && v->data[end-1]=='\n') --end;
    if (end>start && v->data[end-1]=='\r') --end;
    char saved=v->data[end];
    v->data[end]=0;
    NcJt *tree=nc_jt_parse(v->data+start,end-start,bad);
    v->data[end]=saved;
    return tree;
}

static int nc_jl_step(NcJl *j) {
    if (!j) return -1;
    int first=j->done;
    int limit=j->source->offset[first]+65536;
    while (j->done<j->count && j->done-first<8192) {
        int i=j->done;
        /* Always make progress, even on a single record larger than 64 KiB. */
        if (i>first && j->source->offset[i+1]>limit) break;
        errno=0;
        NcJt *tree=nc_jl_parse(j->source,i,&j->bad[i]);
        if (!tree && errno==ENOMEM) return -1;
        if (!tree) ++j->errors;
        nc_jt_free(tree);
        ++j->done;
    }
    return j->done==j->count;
}

static int nc_jl_bad(NcJl *j,int row) {
    return j && row>=0 && row<j->done ? j->bad[row] : -1;
}

static int nc_jl_find(NcJl *j,int row,int dir) {
    if (!j || !j->errors || !dir || row< -1 || row>j->done) return -1;
    int step=dir<0?-1:1;
    for (int i=row+step;i>=0 && i<j->done;i+=step)
        if (j->bad[i]>=0) return i;
    return -1;
}

static NcJt *nc_jl_tree(NcJl *j,int row) {
    if (!j || row<0 || row>=j->done || j->bad[row]>=0) return NULL;
    return nc_jl_parse(j->source,row,NULL);
}
#endif
