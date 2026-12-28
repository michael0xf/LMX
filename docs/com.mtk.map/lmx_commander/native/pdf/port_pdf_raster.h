#ifndef NC_PDF_RASTER_H
#define NC_PDF_RASTER_H

struct NcPdfRaster { int w,h; unsigned pixels[]; };
unsigned *nc_pdf_pixels(NcPdfRaster *r) { return r?r->pixels:NULL; }
int nc_pdf_columns(NcPdfRaster *r) { return r?r->w:0; }
int nc_pdf_rows(NcPdfRaster *r) { return r?r->h:0; }
void nc_pdf_release(NcPdfRaster *r) { release_block(r); }

typedef struct {
    unsigned *pixels;
    int w,h,orientation;
    unsigned bg;
} NcPdPhoto;

static int nc_pd_decode(NcPdPhoto *r,const NcPdfInput *s,int page,unsigned bg) {
    const NcPdfBox *b=nc_pd_at(s,page);
    int count;
    if (!b || s->pdf || nc_image_decode_page(s->bytes,s->size,page-1,&count,
        &r->pixels,&r->w,&r->h)!=1) return 0;
    r->orientation=b->orientation;
    r->bg=bg;
    return 1;
}

/* Read an upright pixel without allocating another full-size raster. */
static unsigned nc_pd_pixel(const NcPdPhoto *r,int x,int y) {
    int o=r->orientation;
    if (o>=5) { int t=x; x=y; y=t; }
    if (o==2 || o==3 || o==7 || o==8) x=r->w-1-x;
    if (o==3 || o==4 || o==6 || o==7) y=r->h-1-y;
    unsigned p=r->pixels[y*r->w+x],a=p>>24;
    if (a==255) return p;
    unsigned rgb=0xff000000u;
    for (int k=0;k<=16;k+=8)
        rgb|=((((p>>k)&255)*a+((r->bg>>k)&255)*(255-a)+127)/255)<<k;
    return rgb;
}
static void nc_pd_fit(double w,double h,double *dw,double *dh) {
    if (w*(*dh)>h*(*dw)) *dh=*dw*h/w;
    else *dw=*dh*w/h;
}

NcPdfRaster *nc_pdf_preview(const NcPdfInput *s,int page,int rot,unsigned bg,int w,int h) {
    NcPdPhoto r;
    if (rot<0 || rot>270 || rot%90 || !within_limits(w,h) || !nc_pd_decode(&r,s,page,bg)) return NULL;
    NcPdfRaster *out=new_block(sizeof *out+sizeof(unsigned)*(size_t)w*h);
    if (out) {
        out->w=w;
        out->h=h;
        memset(out->pixels,255,sizeof(unsigned)*(size_t)w*h);
        int sw=r.orientation>=5?r.h:r.w,sh=r.orientation>=5?r.w:r.h;
        const NcPdfBox *b=nc_pd_at(s,page);
        double pw=b->media.x2>0?b->media.x2:sw,ph=b->media.y2>0?b->media.y2:sh;
        double fw=w,fh=h;
        nc_pd_fit(rot%180?ph:pw,rot%180?pw:ph,&fw,&fh);
        int dw=(int)(fw+0.5),dh=(int)(fh+0.5);
        if (dw<1) dw=1;
        if (dh<1) dh=1;
        for (int j=0;j<dh;j++) {
            unsigned *line=out->pixels+((h-dh)/2+j)*w+(w-dw)/2;
            for (int i=0;i<dw;i++) {
                int x=(int)((int64_t)(rot%180?j:i)*sw/(rot%180?dh:dw));
                int y=(int)((int64_t)(rot%180?i:j)*sh/(rot%180?dw:dh));
                if (rot==180 || rot==270) x=sw-1-x;
                if (rot==90 || rot==180) y=sh-1-y;
                line[i]=nc_pd_pixel(&r,x,y);
            }
        }
    }
    nc_image_free(r.pixels);
    return out;
}

/* The output page's /Rotate is applied by the reader. Exchange A4 axes
 * before fitting on a quarter turn so the final sheet stays portrait. */
static int nc_pd_image_page(pdfio_file_t *pdf,NcPdfInput *s,int page,int rot,
                            int natural,int margin,unsigned bg,NcPdfBox *b) {
    NcPdPhoto r;
    if (!nc_pd_decode(&r,s,page,bg)) return 0;
    int w=r.orientation>=5?r.h:r.w,h=r.orientation>=5?r.w:r.h;
    unsigned char *pixels=new_block((size_t)w*h*3);
    if (!pixels) { nc_image_free(r.pixels); return 0; }
    unsigned char *p=pixels;
    for (int j=0;j<h;j++) for (int i=0;i<w;i++) {
        unsigned c=nc_pd_pixel(&r,i,j);
        *p++=(unsigned char)(c>>16);
        *p++=(unsigned char)(c>>8);
        *p++=(unsigned char)c;
    }
    nc_image_free(r.pixels);
    pdfio_obj_t *image=pdfioFileCreateImageObjFromData(pdf,pixels,w,h,3,NULL,false,true);
    release_block(pixels);
    if (!image) return 0;
    b->rotate=rot;
    double pw=b->media.x2,ph=b->media.y2,dw=pw,dh=ph;
    if (!natural || pw<=0 || ph<=0) {
        b->media=b->crop=(pdfio_rect_t){0,0,rot%180?842:595,rot%180?595:842};
        dw=b->media.x2-2*margin;
        dh=b->media.y2-2*margin;
        if (dw<=0 || dh<=0) return 0;
        nc_pd_fit(pw>0?pw:w,ph>0?ph:h,&dw,&dh);
    }
    pdfio_dict_t *dict=pdfioDictCreate(pdf);
    if (!dict || !pdfioDictSetRect(dict,"MediaBox",&b->media) ||
        !pdfioDictSetRect(dict,"CropBox",&b->crop) ||
        !pdfioDictSetNumber(dict,"Rotate",rot) || !pdfioPageDictAddImage(dict,"I",image)) return 0;
    pdfio_stream_t *st=pdfioFileCreatePage(pdf,dict);
    if (!st) return 0;
    int ok=pdfioContentDrawImage(st,"I",(b->media.x2-dw)/2,(b->media.y2-dh)/2,dw,dh);
    return pdfioStreamClose(st) && ok;
}
#endif
