#ifndef LMX_DOS_DRAWING_H
#define LMX_DOS_DRAWING_H

#include <fcntl.h>
#include <io.h>
#include <unistd.h>
#include <errno.h>
#include <strings.h>
#include <gui/image.h>
/* A text cell can show two independently coloured half blocks. In VESA
   mode every pixel of the 8 by 16 character cell is addressable. */
#ifdef LMX_DOS_VIDEO
enum { DOS_CW=8, DOS_CH=16 };
#else
enum { DOS_CW=1, DOS_CH=2 };
#endif
typedef struct { int x,y,w,h; } DosRect;
typedef struct { DosRect image,graph; } DosViews;
static DosViews pending,drawn;
static struct DosPlot { int w,h,pitch; unsigned char *pixels; } *nc_plot;
static uint64_t dos_millis(void) {
    return (uint64_t)uclock()*1000/UCLOCKS_PER_SEC;
}
static const char *const nc_formats[]={
    ".png",".jpg",".webp",".gif",".bmp",".tiff",".pdf",".svg",".ico",
    ".qoi",".tga",".psd",".hdr",".pbm",".pgm",".ppm",".pnm",".pam"
};
static int nc_format(const char *path) {
    const char *s=path?strrchr(path,'.'):NULL;
    if (!s || s==path) return -1;
    if (!strcasecmp(s,".jpeg") || !strcasecmp(s,".jpe")) s=".jpg";
    if (!strcasecmp(s,".tif")) s=".tiff";
    for (int i=0;i<(int)(sizeof nc_formats/sizeof *nc_formats);++i)
        if (!strcasecmp(s,nc_formats[i])) return i;
    return -1;
}
int nc_picture_name(const char *path) { return nc_format(path)>=0; }
#include <dos_canvas.inc>

static DosRect area(int x,int y,int w,int h) {
    if (x<0 || y<0 || x>=dos.w || y>=dos.h || w<=0 || h<=0)
        return (DosRect){0};
    if (w>dos.w-x) w=dos.w-x;
    if (h>dos.h-y) h=dos.h-y;
    return (DosRect){x*DOS_CW,y*DOS_CH,w*DOS_CW,h*DOS_CH};
}
void nc_math_close(void) {
    if (nc_plot) free(nc_plot->pixels);
    free(nc_plot);
    nc_plot=NULL;
    pending.graph=drawn.graph=(DosRect){0};
}
int nc_math_region(int x,int y,int w,int h,int refresh) {
    DosRect r=area(x,y,w,h);
    int side=r.w<r.h?r.w:r.h;
    if (side<2) { nc_math_close(); return -1; }
    if (!nc_plot || nc_plot->w!=side) {
        nc_math_close();
        nc_plot=malloc(sizeof *nc_plot);
        if (!nc_plot) return -1;
        *nc_plot=(struct DosPlot){side,side,4*side,malloc(4*side*side)};
        if (!nc_plot->pixels) { nc_math_close(); return -1; }
        refresh=1;
    }
    pending.graph=(DosRect){r.x+(r.w-side)/2,r.y+(r.h-side)/2,side,side};
    if (!refresh) return 0;
    unsigned *p=(unsigned *)nc_plot->pixels;
    for (int i=0;i<side*side;i++) p[i]=0xff08162a;
    return 1;
}

int nc_picture_active(void) { return photo.active; }
int nc_picture_ready(void) { return photo.shown.pixels!=NULL; }
void nc_picture_rect(int x,int y,int w,int h) {
    pending.image=area(x,y,w,h);
}
void nc_picture_close(void) {
    nc_image_free(photo.shown.pixels);
    nc_image_release(photo.shown.original.data);
    nc_drop_gif(&photo.shown);
    free(photo.shown.memory);
    memset(&photo,0,sizeof photo);
    pending.image=drawn.image=(DosRect){0};
}
static void decode_page(unsigned char *data,int bytes,int page,int pages) {
    NcRaster *r=&photo.shown;
    photo.active=1;
    *r=(NcRaster){.page=page,.bytes=bytes};
    int ok=nc_image_decode_source(data,bytes,page,&r->pages,&r->pixels,&r->w,&r->h,&r->original);
    if (ok==1 && bytes>=6 && (!memcmp(data,"GIF87a",6) || !memcmp(data,"GIF89a",6))) {
        int w=0,h=0;
        r->count=nc_gif_read(data,bytes,&w,&h,&r->frames,&r->delays);
        if (w!=r->w || h!=r->h) nc_drop_gif(r);
    }
    if (ok!=1) {
        if (pages>1) r->pages=pages;
        strcpy(photo.message,"Cannot decode image");
    }
    if (r->pages>1) r->memory=data;
    else free(data);
}
int nc_picture_page(int step) {
    NcRaster *r=&photo.shown;
    if (r->pages<=1 || !r->memory) return 0;
    int page=r->page+step,pages=r->pages,bytes=r->bytes;
    if (page<0 || page>=pages) return 1;
    unsigned char *data=r->memory;
    r->memory=NULL;
    nc_picture_close();
    decode_page(data,bytes,page,pages);
    return 1;
}
void nc_picture_memory(void *data,int bytes) {
    nc_picture_close();
    decode_page(data,bytes,0,0);
}
void nc_picture_load(int fd,long long size) {
    nc_picture_close();
    photo.active=1;
    if (size>NC_IMAGE_BYTES) { strcpy(photo.message,"Image exceeds 64 MiB"); return; }
    strcpy(photo.message,"Cannot read image");
    if (fd<0 || size<=0) return;
    int old=setmode(fd,O_BINARY);
    off_t offset=lseek(fd,0,SEEK_CUR);
    int bytes=(int)size,done=0;
    unsigned char *data=malloc(bytes);
    if (data && offset>=0 && lseek(fd,0,SEEK_SET)==0) {
        while (done<bytes) {
            int n=read(fd,data+done,bytes-done);
            if (n<0 && errno==EINTR) continue;
            if (n<=0) break;
            done+=n;
        }
        lseek(fd,offset,SEEK_SET);
    }
    if (old>=0) setmode(fd,old);
    if (done!=bytes) { free(data); return; }
    decode_page(data,done,0,0);
}

/* Map image colours to the physical VGA palette. Cache the nearest colour
   for each 4:4:4 sample; 386 machines have no need for a floating point
   colour conversion for every pixel. Only presentation is quantised. */
#include "../../video/raster.h"
static Byte quantise(unsigned rgb) {
    static Byte table[4096];
    unsigned key=((rgb>>12)&0xf00)|((rgb>>8)&0xf0)|((rgb>>4)&15);
    if (!table[key]) {
        int best=3*256*256;
        for (int i=0;i<16;i++) {
            int r=(int)(key>>8)*17-palette[i][0];
            int g=(int)((key>>4)&15)*17-palette[i][1];
            int b=(int)(key&15)*17-palette[i][2];
            int cost=r*r+g*g+b*b;
            if (cost<best) { best=cost; table[key]=1+i; }
        }
    }
    return table[key]-1;
}
#ifdef LMX_DOS_VIDEO
static Byte *pixels;
#endif
/* Callers clip the destination rectangles to the actual device grid. */
static inline void pixel(int x,int y,Byte color) {
#ifdef LMX_DOS_VIDEO
    pixels[y*(dos.w*DOS_CW)+x]=color;
#else
    Cell *p=dos.frame+(y/2)*dos.w+x;
    if (p->glyph!=223) {
        p->glyph=223;
        p->ink=(p->ink&0xf0)|(p->ink>>4);
    }
    if (y&1) p->ink=(p->ink&15)|((dos.vga?color:color&7)<<4);
    else p->ink=(p->ink&240)|color;
#endif
}
static void picture_blit(DosRect r) {
    NcRaster *src=&photo.shown;
    int dw=r.w,dh=r.h;
    if (photo.actual) {
        if (dw>src->w) dw=src->w;
        if (dh>src->h) dh=src->h;
    } else if ((int64_t)dw*src->h>(int64_t)dh*src->w)
        dw=(int)((int64_t)dh*src->w/src->h);
    else dh=(int)((int64_t)dw*src->h/src->w);
    if (!dw) dw=1;
    if (!dh) dh=1;
    photo.dx=nc_pan(photo.dx,src->w,dw);
    photo.dy=nc_pan(photo.dy,src->h,dh);
    int left=r.x+(r.w-dw)/2,top=r.y+(r.h-dh)/2;
    int columns[256*DOS_CW];
    for (int x=0;x<dw;x++)
        columns[x]=photo.actual?x+photo.dx:(int)((int64_t)x*src->w/dw);
    for (int y=0;y<dh;y++) {
        int sy=photo.actual?y+photo.dy:(int)((int64_t)y*src->h/dh);
        unsigned *row=src->pixels+sy*src->w;
        for (int x=0;x<dw;x++)
            pixel(left+x,top+y,quantise(nc_picture_colour(row[columns[x]],x,y)));
    }
}
static void paint_view(int lens,DosRect r) {
    NcBitmap b=brush.image;
    int z=lens?brush.zoom:1;
    NcPaintView *v=&brush.view[lens];
    *v=(NcPaintView){r.x,r.y,r.w,r.h,0,0,z};
    if (lens) {
        v->left=r.x+(r.w-z)/2-brush.cx*z;
        v->top=r.y+(r.h-z)/2-brush.cy*z;
    } else {
        brush.panX=nc_pan(brush.panX,b.w,r.w);
        brush.panY=nc_pan(brush.panY,b.h,r.h);
        v->left=r.x+(r.w>b.w?(r.w-b.w)/2:-brush.panX);
        v->top=r.y+(r.h>b.h?(r.h-b.h)/2:-brush.panY);
    }
    int gap=lens?0:2;
    int ax=v->left+brush.x*z-gap,ay=v->top+brush.y*z-gap;
    int bx=ax+2*gap+z-1,by=ay+2*gap+z-1;
    for (int y=r.y;y<r.y+r.h;y++) for (int x=r.x;x<r.x+r.w;x++) {
        int dx=x-v->left,dy=y-v->top;
        Byte ink=1;
        if (dx>=0 && dy>=0 && dx<b.w*z && dy<b.h*z) {
            unsigned rgba=b.data[dy/z*b.w+dx/z];
            unsigned rgb=nc_picture_colour(rgba,x-r.x,y-r.y);
            if (z>=8 && (!(dx%z) || !(dy%z))) rgb=(rgb&0xfefefe)>>1;
            ink=quantise(rgb);
        }
        if (x>=ax && x<=bx && y>=ay && y<=by && (x==ax || x==bx || y==ay || y==by))
            ink=ink==14?0:14;
        pixel(x,y,ink);
    }
}
static void overlays(void) {
    DosRect g=drawn.graph,r=drawn.image;
    if (!g.w && !r.w) return;
#ifdef LMX_DOS_VIDEO
    pixels=lmx_video_pixels();
    if (!pixels) return;
#endif
    if (nc_plot && g.w==nc_plot->w) {
        unsigned *p=(unsigned *)nc_plot->pixels;
        for (int y=0;y<g.h;y++) for (int x=0;x<g.w;x++) {
            unsigned ink=*p++;
            pixel(g.x+x,g.y+y,ink==0xff08162a?1:quantise(ink));
        }
    }
    if (r.w>3 && brush.active && brush.image.data) {
        int mid=r.w/2;
        paint_view(0,(DosRect){r.x,r.y,mid-1,r.h});
        paint_view(1,(DosRect){r.x+mid+1,r.y,r.w-mid-1,r.h});
    } else if (r.w && photo.shown.pixels) picture_blit(r);
#ifdef LMX_DOS_VIDEO
    if (dos.mouse.shown) {
        int x=dos.mouse.rawx,y=dos.mouse.rawy;
        if ((x>=g.x && x<g.x+g.w && y>=g.y && y<g.y+g.h) ||
            (x>=r.x && x<r.x+r.w && y>=r.y && y<r.y+r.h)) {
            for (int i=-4;i<=4;i++) {
                Byte c=i&1?0:15;
                if (x+i>=0 && x+i<dos.w*DOS_CW) pixel(x+i,y,c);
                if (y+i>=0 && y+i<dos.h*DOS_CH) pixel(x,y+i,c);
            }
        }
    }
#endif
}
/* Real pixel coordinates are needed for brush strokes, even for motion
   which would not ordinarily change the Commander's text cell. */
static int paint_event(int x,int y,int down,int prev,int moved) {
    if (!brush.active || brush.strip || !brush.image.data || !drawn.image.w) return 0;
    if (!down && prev) { brush.stroke=brush.pan=0; return 0; }
    if (!moved && prev==down) return 0;
    if (brush.pan && (down&4)) {
        brush.panX+=brush.dragX-x;
        brush.panY+=brush.dragY-y;
        brush.dragX=x; brush.dragY=y;
        return 1205;
    }
    for (int i=0;i<2;i++) {
        NcPaintView v=brush.view[i];
        if (x<v.x || y<v.y || x>=v.x+v.w || y>=v.y+v.h) continue;
        if (!i && (down&4) && !(prev&4)) {
            brush.pan=1; brush.dragX=x; brush.dragY=y; brush.stroke=0;
            return 1205;
        }
        if (x<v.left || y<v.top) break;
        int px=(x-v.left)/v.zoom,py=(y-v.top)/v.zoom;
        if (px>=brush.image.w || py>=brush.image.h) break;
        int ox=brush.x,oy=brush.y;
        nc_paint_mark(px,py,!i);
        if ((down&2) && !(prev&2)) nc_paint_pick();
        if ((down&1) && !(prev&1)) {
            brush.stroke=i+1;
            if (!nc_paint_put()) return 1206;
        } else if ((down&1) && brush.stroke==i+1) {
            if (!nc_paint_stroke(ox,oy,0)) return 1206;
        } else brush.stroke=0;
        return 1205;
    }
    brush.stroke=0;
    return 0;
}
#endif
