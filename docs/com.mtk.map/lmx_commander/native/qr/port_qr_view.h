#ifndef NC_QR_VIEW_H
#define NC_QR_VIEW_H
#include <port_frame.h>
#include "port_qr.h"

/* Raster primitives for a rectangle of terminal cells. A window cell holds
 * cw by ch pixels. A text cell shows a pair of vertically stacked samples. */
#ifdef NC_GUI
int nc_qr_cw(void);
int nc_qr_ch(void);
void nc_qr_pixels(const unsigned *,int,int,int,int);
static inline void nc_qr_layer(const unsigned *p,int x,int y,int w,int h) {
    nc_qr_pixels(p,x,y,w,h);
    if (p) for (int i=0;i<h;i++) nc_frame_line(y+i,x,w,91);
}
int nc_qr_clip(const unsigned char *,int);
#else
static inline int nc_qr_cw(void) { return 1; }
static inline int nc_qr_ch(void) { return 2; }
static inline int nc_qr_clip(const unsigned char *s,int n) {
    (void)s; (void)n;
    return 0;
}
static inline int nc_qr_white(unsigned p) {
    return ((p>>16)&255)*77+((p>>8)&255)*150+(p&255)*29>=32768;
}
static inline void nc_qr_layer(const unsigned *p,int x,int y,int w,int h) {
    if (!p) return;
    for (int row=0;row<h;row++,p+=2*w) {
        int n=nc_frame_line(y+row,x,w,3);
        for (int i=0;i<n;i++) {
            int role=(p[i]==0xffffaa00u || p[i+w]==0xffffaa00u)?5:
                (p[i]==0xff00ffffu || p[i+w]==0xff00ffffu)?1:3;
            int mask=nc_qr_white(p[i])+2*nc_qr_white(p[i+w]);
            nc_frame.role=role;
            if (role!=3 || !mask) nc_frame_glyph(" ",1U,1);
            else nc_frame_glyph(mask==1?"▀":mask==2?"▄":"█",3U,1);
        }
    }
}
#endif

/* Round the shared source projection only at the final pixel. */
static inline int nc_qr_project(int v,int extent,int original) {
    return (int)((int64_t)v*extent/original);
}
static inline void nc_qr_raster(unsigned *r,int width,int height,int x,int y,
        int w,int h,const unsigned *src,int sw,int sh,const unsigned char *grid) {
    int right=w+x<width?w+x:width, bottom=h+y<height?h+y:height;
    int left=x<0?0:x, top=y<0?0:y;
    /* Keep the surround distinct from the quiet zone. */
    for (int j=0;j<width*height;j++) r[j]=0xff142338u;
    if (right<=left || bottom<=top) return;
    int last=-1;
    for (int j=top;j<bottom;j++) {
        unsigned *line=r+j*width;
        int sy=nc_qr_project(j-y,sh,h);
        if (sy==last) {
            memcpy(line+left,line-width+left,(size_t)(right-left)*sizeof(unsigned));
            continue;
        }
        last=sy;
        for (int i=left;i<right;i++) {
            int sx=nc_qr_project(i-x,sw,w);
            if (grid) {
                line[i]=qrcodegen_getModule(grid,sx-4,sy-4)?0xff000000u:0xffffffffu;
            } else {
                unsigned c=src[sy*sw+sx],a=c>>24;
                if (a<255) {
                    unsigned b=(255-a)*255;
                    c=0xff000000u | ((((c>>16&255)*a+b)/255)<<16) |
                        ((((c>>8&255)*a+b)/255)<<8) | (((c&255)*a+b)/255);
                }
                line[i]=c;
            }
        }
    }
}
/* Thick strokes, clipped to the image's panel. */
static inline void nc_qr_stroke(unsigned *p,int w,int h,int x,int y,int u,int v,
        int radius,unsigned color) {
    int dx=abs(u-x),dy=-abs(v-y),sx=u>x?1:-1,sy=v>y?1:-1,err=dx+dy;
    for (;;) {
        for (int j=y-radius;j<=y+radius;j++) if ((unsigned)j<(unsigned)h)
            for (int i=x-radius;i<=x+radius;i++) if ((unsigned)i<(unsigned)w)
                p[j*w+i]=color;
        if (x==u && y==v) break;
        int e=2*err;
        if (e>=dy) { err+=dy; x+=sx; }
        if (e<=dx) { err+=dx; y+=sy; }
    }
}
static inline int nc_qr_inside(const int *xy,int x,int y) {
    int sign=0;
    for (int k=0;k<8;k+=2) {
        int next=(k+2)%8;
        int64_t cross=(int64_t)(x-xy[k])*(xy[next+1]-xy[k+1])-
                      (int64_t)(y-xy[k+1])*(xy[next]-xy[k]);
        if (cross>0) sign|=1;
        if (cross<0) sign|=2;
    }
    return sign==1 || sign==2;
}
#endif
