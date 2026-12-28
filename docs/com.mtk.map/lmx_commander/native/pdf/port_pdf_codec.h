#ifndef NC_PDF_CODEC_H
#define NC_PDF_CODEC_H
/* Compiled into image.c, sharing the TIFF orientation code and the memory
 * reader for PDFio. One actor owns the handles and the allocation budget. */
#include "port_pdf_api.h"
#include <pdfio-content.h>
#include <math.h>

unsigned char *nc_pdf_buffer(size_t n) { return new_block(n); }
void nc_pdf_drop(unsigned char *p) { release_block(p); }

typedef struct {
    pdfio_rect_t media, crop;
    int rotate, orientation;
    double unit;
} NcPdfBox;

struct NcPdfInput {
    const unsigned char *bytes;
    int size, count, kind;
    pdfio_file_t *pdf;
    NcPdfBox *boxes;
};

static int nc_pd_has(pdfio_dict_t *dict,const char *key) {
    pdfio_valtype_t t=pdfioDictGetType(dict,key);
    return t!=PDFIO_VALTYPE_NONE && t!=PDFIO_VALTYPE_NULL;
}

static pdfio_dict_t *nc_pd_inherited(pdfio_dict_t *dict,const char *key) {
    for (int i=0;dict && i<128;i++) {
        if (nc_pd_has(dict,key)) return dict;
        dict=pdfioObjGetDict(pdfioDictGetObj(dict,"Parent"));
    }
    return NULL;
}

static int nc_pd_box(pdfio_dict_t *dict,const char *key,pdfio_rect_t *r) {
    pdfio_array_t *a=pdfioDictGetArray(dict,key);
    if (!a) a=pdfioObjGetArray(pdfioDictGetObj(dict,key));
    if (!a || pdfioArrayGetSize(a)!=4) return 0;
    double coords[4];
    for (int i=0;i<4;i++) {
        if (pdfioArrayGetType(a,i)!=PDFIO_VALTYPE_NUMBER) return 0;
        coords[i]=pdfioArrayGetNumber(a,i);
        if (!(fabs(coords[i])<=1e7)) return 0;
    }
    *r=(pdfio_rect_t){coords[0],coords[1],coords[2],coords[3]};
    return r->x2>r->x1 && r->y2>r->y1;
}

static int nc_pd_info(pdfio_obj_t *page,NcPdfBox *b) {
    pdfio_dict_t *d=pdfioObjGetDict(page);
    if (!d || nc_pd_has(d,"AA") || nc_pd_has(d,"AF") || nc_pd_has(d,"B") ||
        nc_pd_has(d,"PresSteps") || nc_pd_has(d,"StructParents")) return 0;
    if (nc_pd_has(d,"Annots")) {
        pdfio_array_t *a=pdfioDictGetArray(d,"Annots");
        if (!a) a=pdfioObjGetArray(pdfioDictGetObj(d,"Annots"));
        if (!a || pdfioArrayGetSize(a)) return 0;
    }
    pdfio_dict_t *r=nc_pd_inherited(d,"Rotate");
    if (r && pdfioDictGetType(r,"Rotate")!=PDFIO_VALTYPE_NUMBER) return 0;
    double angle=r?pdfioDictGetNumber(r,"Rotate"):0;
    if (!(fabs(angle)<=1e7) || angle!=(int)angle || (int)angle%90) return 0;
    b->rotate=((int)angle%360+360)%360;
    b->unit=nc_pd_has(d,"UserUnit") ? pdfioDictGetNumber(d,"UserUnit") : 1;
    if (!(b->unit>0 && b->unit<=75000)) return 0;
    r=nc_pd_inherited(d,"MediaBox");
    if (!r || !nc_pd_box(r,"MediaBox",&b->media)) return 0;
    r=nc_pd_inherited(d,"CropBox");
    if (!r) b->crop=b->media;
    else if (!nc_pd_box(r,"CropBox",&b->crop)) return 0;
    r=nc_pd_inherited(d,"Resources");
    if (r && !pdfioDictGetDict(r,"Resources") && !pdfioObjGetDict(pdfioDictGetObj(r,"Resources"))) return 0;
    return (b->media.x2-b->media.x1)*b->unit<1e8 && (b->media.y2-b->media.y1)*b->unit<1e8;
}

static int nc_pd_book(NcPdfInput *s) {
    s->pdf=nc_pdfio_open(s->bytes,s->size);
    if (!s->pdf) return 0;
    pdfio_dict_t *d=pdfioFileGetCatalog(s->pdf);
    /* These objects require document-level remapping or invalidate an
     * existing signature. Never silently flatten them to a page copy. */
    if (!d || nc_pd_has(d,"AcroForm") || nc_pd_has(d,"Perms") ||
        nc_pd_has(d,"OCProperties") || nc_pd_has(d,"Collection") ||
        nc_pd_has(d,"AF") || nc_pd_has(d,"Threads") || nc_pd_has(d,"StructTreeRoot")) return 0;
    pdfio_dict_t *names=pdfioDictGetDict(d,"Names");
    if (!names) names=pdfioObjGetDict(pdfioDictGetObj(d,"Names"));
    if (names && nc_pd_has(names,"EmbeddedFiles")) return 0;
    size_t count=pdfioFileGetNumPages(s->pdf);
    if (!count || count>INT_MAX || !(s->boxes=zero_block(count,sizeof *s->boxes))) return 0;
    s->count=(int)count;
    for (int i=0;i<s->count;i++)
        if (!nc_pd_info(pdfioFileGetPage(s->pdf,i),s->boxes+i)) return 0;
    return 1;
}

static void nc_pd_inches(NcPdfBox *b,int w,int h,int orientation,double dx,double dy) {
    b->orientation=orientation;
    b->unit=1;
    if (!(dx>0 && dy>0 && dx<1e8 && dy<1e8)) return;
    double x=w*72.0/dx,y=h*72.0/dy;
    if (!(x>0 && x<1e8 && y>0 && y<1e8)) return;
    b->media=b->crop=(pdfio_rect_t){0,0,orientation>=5?y:x,orientation>=5?x:y};
}

static int nc_pd_tiff(NcPdfInput *s) {
    NcTiff m={0};
    m.input=s->bytes;
    m.size=s->size;
    TIFF *t=nc_tiff_open(&m);
    if (!t) return 0;
    tdir_t count=TIFFNumberOfDirectories(t);
    int ok=count && count<=INT_MAX && !m.failed &&
           (s->boxes=zero_block(count,sizeof *s->boxes))!=NULL;
    for (tdir_t i=0;ok && i<count;i++) {
        uint32_t w,h;
        uint16_t orientation,unit;
        float x=0,y=0;
        if ((i && !TIFFReadDirectory(t)) || !TIFFGetField(t,TIFFTAG_IMAGEWIDTH,&w) ||
            !TIFFGetField(t,TIFFTAG_IMAGELENGTH,&h) || w>INT_MAX || h>INT_MAX ||
            !within_limits((int)w,(int)h) || !TIFFGetFieldDefaulted(t,TIFFTAG_ORIENTATION,&orientation) ||
            orientation<1 || orientation>8) { ok=0; break; }
        if (TIFFGetFieldDefaulted(t,TIFFTAG_RESOLUTIONUNIT,&unit) &&
            (unit==RESUNIT_INCH || unit==RESUNIT_CENTIMETER)) {
            TIFFGetField(t,TIFFTAG_XRESOLUTION,&x);
            TIFFGetField(t,TIFFTAG_YRESOLUTION,&y);
            if (unit==RESUNIT_CENTIMETER) { x*=2.54f; y*=2.54f; }
        }
        nc_pd_inches(s->boxes+i,(int)w,(int)h,orientation,x,y);
        /* nc_tiff_decode has already applied the TIFF orientation. */
        s->boxes[i].orientation=1;
    }
    TIFFClose(t);
    if (!ok || m.failed) return 0;
    s->count=(int)count;
    return 1;
}

static unsigned nc_pd_u16(const unsigned char *p,int le) {
    return le ? (unsigned)p[1]*256+p[0] : (unsigned)p[0]*256+p[1];
}
static unsigned nc_pd_u32(const unsigned char *p,int le) {
    return (nc_pd_u16(p+(le?2:0),le)<<16) | nc_pd_u16(p+(le?0:2),le);
}

/* Only read the bounded IFD0 of PNG eXIf / JPEG APP1. Neither embedded
 * thumbnails nor maker-specific data determine the page orientation. */
static void nc_pd_exif(const unsigned char *p,size_t n,int *orient,double *dx,double *dy) {
    if (n<8) return;
    int le=!memcmp(p,"II*\0",4);
    if (!le && memcmp(p,"MM\0*",4)) return;
    size_t start=nc_pd_u32(p+4,le);
    if (start>n-2) return;
    unsigned count=nc_pd_u16(p+start,le),unit=2;
    if (count>(n-start-2)/12) return;
    double x=0,y=0;
    for (unsigned i=0;i<count;i++) {
        const unsigned char *e=p+start+2+12*i;
        unsigned tag=nc_pd_u16(e,le),kind=nc_pd_u16(e+2,le);
        if (nc_pd_u32(e+4,le)!=1) continue;
        if (kind==3) {
            unsigned value=nc_pd_u16(e+8,le);
            if (tag==274 && value>=1 && value<=8) *orient=(int)value;
            if (tag==296) unit=value;
        } else if (kind==5 && (tag==282 || tag==283)) {
            unsigned off=nc_pd_u32(e+8,le);
            if (off>n-8) continue;
            unsigned den=nc_pd_u32(p+off+4,le);
            if (den) *(tag==282 ? &x : &y)=nc_pd_u32(p+off,le)/(double)den;
        }
    }
    if (x && y && (unit==2 || unit==3)) {
        *dx=unit==2 ? x : x*2.54;
        *dy=unit==2 ? y : y*2.54;
    }
}

static int nc_pd_photo(NcPdfInput *s) {
    int w,h,orient=1;
    unsigned *pix=NULL;
    if (!nc_image_decode(s->bytes,s->size,&pix,&w,&h)) return 0;
    nc_image_free(pix);
    s->count=1;
    s->boxes=zero_block(1,sizeof *s->boxes);
    if (!s->boxes) return 0;
    double x=0,y=0;
    const unsigned char *p=s->bytes;
    size_t n=s->size;
    if (s->kind==2) {
        for (size_t i=8;i+12<=n;) {
            size_t len=nc_pd_u32(p+i,0);
            if (len>n-i-12) return 0;
            const unsigned char *q=p+i+8;
            if (!memcmp(q-4,"pHYs",4) && len==9 && q[8]==1) {
                x=nc_pd_u32(q,0)*0.0254;
                y=nc_pd_u32(q+4,0)*0.0254;
            } else if (!memcmp(q-4,"eXIf",4)) nc_pd_exif(q,len,&orient,&x,&y);
            i+=len+12;
        }
    } else {
        size_t i=2;
        while (i<n && p[i]==255) {
            while (i<n && p[i]==255) ++i;
            if (i+3>n || p[i]==0xda || p[i]==0xd9) break;
            unsigned marker=p[i++];
            size_t len=nc_pd_u16(p+i,0);
            if (len<2 || len>n-i) break;
            const unsigned char *q=p+i+2;
            if (marker==0xe0 && len>=14 && !memcmp(q,"JFIF\0",5) && (q[7]==1 || q[7]==2)) {
                x=nc_pd_u16(q+8,0)*(q[7]==2?2.54:1);
                y=nc_pd_u16(q+10,0)*(q[7]==2?2.54:1);
            } else if (marker==0xe1 && len>=8 && !memcmp(q,"Exif\0\0",6))
                nc_pd_exif(q+6,len-8,&orient,&x,&y);
            i+=len;
        }
    }
    nc_pd_inches(s->boxes,w,h,orient,x,y);
    return 1;
}

NcPdfInput *nc_pdf_inspect(const unsigned char *p,int n) {
    if (!p || n<8 || n>NC_IMAGE_BYTES) return NULL;
    NcPdfInput *s=zero_block(1,sizeof *s);
    if (!s) return NULL;
    s->bytes=p;
    s->size=n;
    if (!memcmp(p,"%PDF-",5)) s->kind=1;
    else if (!memcmp(p,"\211PNG\r\n\032\n",8)) s->kind=2;
    else if (p[0]==255 && p[1]==216) s->kind=3;
    else if (!memcmp(p,"II*\0",4) || !memcmp(p,"MM\0*",4) ||
             !memcmp(p,"II+\0",4) || !memcmp(p,"MM\0+",4)) s->kind=4;
    if (s->kind && (s->kind==1 ? nc_pd_book(s) : s->kind==4 ? nc_pd_tiff(s) : nc_pd_photo(s))) return s;
    nc_pdf_dispose(s);
    return NULL;
}
void nc_pdf_dispose(NcPdfInput *s) {
    if (!s) return;
    if (s->pdf) pdfioFileClose(s->pdf);
    release_block(s->boxes);
    release_block(s);
}
int nc_pdf_count(const NcPdfInput *s) { return s?s->count:0; }
int nc_pdf_kind(const NcPdfInput *s) { return s?s->kind:0; }
static const NcPdfBox *nc_pd_at(const NcPdfInput *s,int page) {
    return s && page>0 && page<=s->count ? &s->boxes[page-1] : NULL;
}
int nc_pdf_width(const NcPdfInput *s,int page) {
    const NcPdfBox *b=nc_pd_at(s,page);
    return b ? (int)((b->media.x2-b->media.x1)*b->unit+0.5) : 0;
}
int nc_pdf_height(const NcPdfInput *s,int page) {
    const NcPdfBox *b=nc_pd_at(s,page);
    return b ? (int)((b->media.y2-b->media.y1)*b->unit+0.5) : 0;
}
int nc_pdf_rotate(const NcPdfInput *s,int page) {
    const NcPdfBox *b=nc_pd_at(s,page);
    return b ? b->rotate : 0;
}

#include "port_pdf_raster.h"
#include "port_pdf_output.h"
#endif
