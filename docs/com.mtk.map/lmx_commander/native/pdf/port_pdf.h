#ifndef NC_PDF_PORT_H
#define NC_PDF_PORT_H
#include "port_pdf_api.h"
#include "../tables/port_table_file.h"

typedef struct {
    CmdFsStat stamp;
    NcPdfInput *input;
    unsigned char *data;
    char *path;
} NcPdFile;
typedef struct {
    NcSheetTemp temp;
    CmdFsStat snapshot,*prior;
    NcPdfOutput *out;
    FILE *stream;
    NcPdFile **inputs;
    size_t count,room;
    char *path;
    int failed;
} NcPdWriter;

/* Read the exact opened version. The codec budgets all live source buffers
 * together with PDFio and decoded images, including while verifying. */
static unsigned char *nc_pd_read(int fd,CmdFsStat *stamp) {
    if (fd<0) return NULL;
    CmdFsStat before,after;
    unsigned char *data=NULL;
    if (!fstat(fd,&before) && before.st_size>0 && before.st_size<=NC_IMAGE_BYTES) {
        size_t size=(size_t)before.st_size;
        data=nc_pdf_buffer(size);
        if (data) {
            size_t off=0;
            while (off<size) {
                int n=(int)read(fd,data+off,(unsigned)(size-off));
                if (n<0 && errno==EINTR) continue;
                if (n<=0) break;
                off+=(size_t)n;
            }
            if (off!=size || fstat(fd,&after) || !nm_equal(&before,&after)) {
                nc_pdf_drop(data);
                data=NULL;
            } else *stamp=before;
        }
    }
    if (close(fd)) { nc_pdf_drop(data); return NULL; }
    return data;
}
static void nc_pd_close(NcPdFile *f) {
    if (!f) return;
    nc_pdf_dispose(f->input);
    nc_pdf_drop(f->data);
    free(f->path);
    free(f);
}
static NcPdFile *nc_pd_open(const char *path) {
    NcPdFile *f=calloc(1,sizeof *f);
    if (!f) return NULL;
    if (path && (f->path=strdup(path)) &&
        (f->data=nc_pd_read(nc_tf_source(path),&f->stamp)) &&
        (f->input=nc_pdf_inspect(f->data,(int)f->stamp.st_size)) &&
        nc_tf_current(&f->stamp,path)) return f;
    nc_pd_close(f);
    return NULL;
}
static int nc_pd_same(NcPdFile *f,const char *path) {
    CmdFsStat now;
    return f && path && (!strcmp(path,f->path) ||
                (nc_tf_version(path,&now) && nm_identity(&f->stamp,&now)));
}
static int nc_pd_write(void *context,const void *bytes,size_t n) {
    FILE *stream=context;
    return fwrite(bytes,1,n,stream)==n && !ferror(stream);
}
static void nc_pd_cleanup(NcPdWriter *w) {
    if (!w) return;
    nc_pdf_destroy(w->out);
    if (w->stream) fclose(w->stream);
    nc_tf_release(&w->temp);
    free(w->inputs);
    free(w->path);
    free(w);
}
static NcPdWriter *nc_pd_begin(const char *path,CmdFsStat *stamp) {
    NcPdWriter *w=calloc(1,sizeof *w);
    if (!w) return NULL;
    w->temp.parent=w->temp.dir=-1;
    if (stamp) { w->snapshot=*stamp; w->prior=&w->snapshot; }
    if (path && (w->path=strdup(path)) && nc_tf_begin(&w->temp,path,w->prior)==1 &&
        (w->stream=nc_tf_create(&w->temp,w->prior)) &&
        (w->out=nc_pdf_create(nc_pd_write,w->stream))) return w;
    nc_pd_cleanup(w);
    return NULL;
}
static int nc_pd_track(NcPdWriter *w,NcPdFile *f) {
    if (!f || (w->prior && nm_identity(w->prior,&f->stamp)) ||
        !strcmp(w->path,f->path) || !nc_tf_current(&f->stamp,f->path)) return 0;
    for (size_t i=0;i<w->count;i++) if (w->inputs[i]==f) return 1;
    if (w->room==w->count) {
        size_t room=w->room?w->room*2:8;
        NcPdFile **p=realloc(w->inputs,room*sizeof *p);
        if (!p) return 0;
        w->inputs=p;
        w->room=room;
    }
    w->inputs[w->count++]=f;
    return 1;
}
static int nc_pd_unchanged(NcPdWriter *w) {
    for (size_t i=0;i<w->count;i++)
        if (!nc_tf_current(&w->inputs[i]->stamp,w->inputs[i]->path)) return 0;
    return 1;
}
static int nc_pd_check(NcPdWriter *w) {
    if (fclose(w->stream)) { w->stream=NULL; return 0; }
    w->stream=NULL;
    CmdFsStat st;
    unsigned char *data=nc_pd_read(nc_tf_reopen(&w->temp),&st);
    if (!data) return 0;
    int ok=nm_equal(&st,&w->temp.sealed) && nc_pdf_verify(w->out,data,(int)st.st_size);
    nc_pdf_drop(data);
    return ok;
}
#endif
