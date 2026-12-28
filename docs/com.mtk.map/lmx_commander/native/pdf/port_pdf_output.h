#ifndef NC_PDF_OUTPUT_H
#define NC_PDF_OUTPUT_H
/* Keep the object number assigned by PDFio for each appended page, even
 * when two pages have the same dimensions, content and rotation. */
typedef struct { NcPdfBox box; size_t number,streams; } NcPdExpected;

struct NcPdfOutput {
    NcPdfSink sink;
    void *context;
    pdfio_file_t *pdf;
    NcPdExpected *plan;
    size_t count,room,total;
    int failed,sealed;
};

static ssize_t nc_pd_sink(void *ctx,const void *data,size_t n) {
    NcPdfOutput *w=ctx;
    if (w->failed || n>NC_IMAGE_BYTES-w->total || !w->sink(w->context,data,n)) {
        w->failed=1;
        return -1;
    }
    w->total+=n;
    return (ssize_t)n;
}

static bool nc_pd_error(pdfio_file_t *pdf,const char *message,void *ctx) {
    (void)pdf; (void)message;
    ((NcPdfOutput *)ctx)->failed=1;
    return false;
}

NcPdfOutput *nc_pdf_create(NcPdfSink sink,void *context) {
    if (!sink) return NULL;
    NcPdfOutput *w=zero_block(1,sizeof *w);
    if (!w) return NULL;
    w->sink=sink;
    w->context=context;
    w->pdf=pdfioFileCreateOutput(nc_pd_sink,w,"1.7",NULL,NULL,nc_pd_error,w);
    if (w->pdf && !w->failed) return w;
    nc_pdf_destroy(w);
    return NULL;
}

int nc_pdf_append(NcPdfOutput *w,NcPdfInput *s,int page,int rot,int natural,int margin,unsigned bg) {
    const NcPdfBox *b=nc_pd_at(s,page);
    if (!w || w->failed || !w->pdf) return 0;
    if (!b || rot<0 || rot>270 || rot%90 || margin<0 || margin>=298) goto failed;
    if (w->room==w->count) {
        size_t room=w->room?w->room*2:16;
        NcPdExpected *more=resize_block(w->plan,room*sizeof *more);
        if (!more) goto failed;
        w->plan=more;
        w->room=room;
    }
    NcPdExpected *v=w->plan+w->count;
    v->box=*b;
    if (s->pdf) {
        pdfio_obj_t *obj=pdfioFileGetPage(s->pdf,page-1);
        pdfio_dict_t *dict=pdfioObjGetDict(obj);
        v->streams=pdfioPageGetNumStreams(obj);
        v->box.rotate=(b->rotate+rot)%360;
        /* pdfioPageCopy writes immediately, so override only this leaf in
         * the private reader, then restore its exact inherited state. */
        int present=nc_pd_has(dict,"Rotate");
        double saved=pdfioDictGetNumber(dict,"Rotate");
        if (!pdfioDictSetNumber(dict,"Rotate",v->box.rotate)) goto failed;
        int ok=pdfioPageCopy(w->pdf,obj);
        if (present) pdfioDictSetNumber(dict,"Rotate",saved);
        else pdfioDictClear(dict,"Rotate");
        if (!ok) goto failed;
    } else {
        v->streams=1;
        if (!nc_pd_image_page(w->pdf,s,page,rot,natural,margin,bg,&v->box)) goto failed;
    }
    if (w->failed || pdfioFileGetNumPages(w->pdf)!=w->count+1) goto failed;
    v->number=pdfioObjGetNumber(pdfioFileGetPage(w->pdf,w->count));
    ++w->count;
    return 1;
failed:
    w->failed=1;
    return 0;
}

int nc_pdf_seal(NcPdfOutput *w) {
    if (!w || !w->pdf) return 0;
    int ok=pdfioFileClose(w->pdf);
    w->pdf=NULL;
    return w->sealed=ok && !w->failed && w->count>0;
}
static int nc_pd_equal(pdfio_rect_t a,pdfio_rect_t b) {
    return fabs(a.x1-b.x1)<0.001 && fabs(a.x2-b.x2)<0.001 &&
           fabs(a.y1-b.y1)<0.001 && fabs(a.y2-b.y2)<0.001;
}

int nc_pdf_verify(NcPdfOutput *w,const unsigned char *data,int n) {
    if (!w || !w->sealed || n<=0 || (size_t)n!=w->total) return 0;
    pdfio_file_t *pdf=nc_pdfio_open(data,n);
    if (!pdf) return 0;
    int ok=pdfioFileGetNumPages(pdf)==w->count;
    for (size_t i=0;ok && i<w->count;i++) {
        NcPdExpected *v=w->plan+i;
        pdfio_obj_t *page=pdfioFileGetPage(pdf,i);
        NcPdfBox b;
        ok=page && pdfioObjGetNumber(page)==v->number && nc_pd_info(page,&b) &&
           b.rotate==v->box.rotate && fabs(b.unit-v->box.unit)<0.00001 &&
           nc_pd_equal(b.media,v->box.media) && nc_pd_equal(b.crop,v->box.crop) &&
           pdfioPageGetNumStreams(page)==v->streams;
    }
    return pdfioFileClose(pdf) && ok;
}
void nc_pdf_destroy(NcPdfOutput *w) {
    if (!w) return;
    if (w->pdf) pdfioFileClose(w->pdf);
    release_block(w->plan);
    release_block(w);
}
#endif
