#ifndef NC_PICTURE_CORE_H
#define NC_PICTURE_CORE_H
#include "image.h"
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    int fd,bytes,w,h,page,pages;
    unsigned *pixels;
    unsigned char *memory;
    NcImageJpeg original;
    int count, *delays;
    unsigned **frames;
} NcRaster;
static void nc_drop_gif(NcRaster *r) {
    for(int i=0;i<r->count;i++) free(r->frames[i]);
    free(r->frames);
    free(r->delays);
    r->frames=NULL;
    r->delays=NULL;
    r->count=0;
}

/* Only the ASCII filename suffix is folded, independent of locale. */
static int nc_suffix_compare(const char *a,const char *b) {
    while (*a && *b) {
        int c=(unsigned char)*a++;
        if (c>='A' && c<='Z') c+='a'-'A';
        if (c!=*b++) return 1;
    }
    return *a!=*b;
}
/* Canonical extensions first. Aliases open and save with the same codec
   without duplicating steps in the format selector. */
static const char *const nc_formats[]={
    ".png",".jpg",".webp",".gif",".bmp",".tiff",".pdf",".svg",".ico",
    ".qoi",".tga",".psd",".hdr",".pbm",".pgm",".ppm",".pnm",".pam"
};
static int nc_format(const char *path) {
    const char *s=path?strrchr(path,'.'):NULL;
    if (!s || s==path) return -1;
    if (!nc_suffix_compare(s,".jpeg") || !nc_suffix_compare(s,".jpe")) s=".jpg";
    if (!nc_suffix_compare(s,".tif")) s=".tiff";
    for (int i=0;i<(int)(sizeof nc_formats/sizeof *nc_formats);++i)
        if (!nc_suffix_compare(s,nc_formats[i])) return i;
    return -1;
}
static int nc_pan(int pos,int dim,int room) {
    return dim<=room || pos<0?0:pos>dim-room?dim-room:pos;
}
static unsigned nc_picture_colour(unsigned c,int x,int y) {
    unsigned a=c>>24;
    if (a==255) return c;
    unsigned gray=((x/8+y/8)&1)?170:215;
    unsigned back=gray*(255-a)+127;
    unsigned red=(((c>>16)&255)*a+back)/255;
    unsigned green=(((c>>8)&255)*a+back)/255;
    unsigned blue=((c&255)*a+back)/255;
    return 0xff000000|(red<<16)|(green<<8)|blue;
}
typedef struct { int x,y,w,h; } NcViewport;
typedef struct {
    unsigned *pixels;
    int pitch;
    NcViewport clip;
    void (*put)(int,int,unsigned);
} NcSurface;

static inline NcViewport nc_intersect(NcViewport r,NcViewport clip) {
    int right=r.x+r.w,bottom=r.y+r.h;
    if (r.x<clip.x) r.x=clip.x;
    if (r.y<clip.y) r.y=clip.y;
    if (right>clip.x+clip.w) right=clip.x+clip.w;
    if (bottom>clip.y+clip.h) bottom=clip.y+clip.h;
    r.w=right-r.x; r.h=bottom-r.y;
    return r;
}
static inline void nc_put_pixel(NcSurface s,int x,int y,unsigned argb) {
    if (s.put) s.put(x,y,argb);
    else s.pixels[y*s.pitch+x]=argb;
}
static inline void nc_draw_picture(NcSurface s,NcViewport r,const NcRaster *image,
                                   int actual,int *dx,int *dy) {
    int w=image->w,h=image->h;
    if (!image->pixels || w<=0 || h<=0 || r.w<=0 || r.h<=0) return;
    int dw=r.w,dh=r.h;
    if (actual) {
        if (dw>w) dw=w;
        if (dh>h) dh=h;
    } else if ((int64_t)dw*h>(int64_t)dh*w) dw=(int)((int64_t)dh*w/h);
    else dh=(int)((int64_t)dw*h/w);
    if (!dw) dw=1;
    if (!dh) dh=1;
    *dx=nc_pan(*dx,w,dw);
    *dy=nc_pan(*dy,h,dh);
    int left=r.x+(r.w-dw)/2,top=r.y+(r.h-dh)/2;
    NcViewport v=nc_intersect((NcViewport){left,top,dw,dh},s.clip);
    if (v.w<=0 || v.h<=0) return;
    /* Avoid a 64-bit division at every pixel on small CPUs. */
    int columns[256];
    for (int start=v.x;start<v.x+v.w;start+=256) {
        int count=v.x+v.w-start;
        if (count>256) count=256;
        for (int i=0;i<count;i++) {
            int x=start+i-left;
            columns[i]=actual?x+*dx:(int)((int64_t)x*w/dw);
        }
        for (int j=v.y;j<v.y+v.h;j++) {
            int y=j-top,sy=actual?y+*dy:(int)((int64_t)y*h/dh);
            const unsigned *row=image->pixels+sy*w;
            for (int i=0;i<count;i++)
                nc_put_pixel(s,start+i,j,nc_picture_colour(row[columns[i]],start+i-left,y));
        }
    }
}

static inline void nc_pan_key(int key,int *actual,int *dx,int *dy,int stepX,int stepY) {
    if (key==13) { *actual=!*actual; *dx=*dy=0; }
    if (!*actual) return;
    if (key==1107) *dx-=stepX;
    if (key==1108) *dx+=stepX;
    if (key==1101 || key==1203) *dy-=stepY;
    if (key==1102 || key==1204) *dy+=stepY;
}
#endif
