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
#include <gui/picture_core.h>
static struct { NcRaster shown; int active,actual,dx,dy; char message[112]; } photo;
#define NC_CELL_WIDTH DOS_CW
#define NC_CELL_HEIGHT DOS_CH
#include <gui/picture_controls.h>
#undef NC_CELL_WIDTH
#undef NC_CELL_HEIGHT
int nc_picture_name(const char *path) { return nc_format(path)>=0; }
static void nc_paint_reset_input(void) {}
#define NC_PAINT_SOURCE photo.shown
#define NC_PAINT_START 0
#define NC_PAINT_PLAY "   Play"
#define NC_PAINT_TICKS() dos_millis()
#define NC_PAINT_GIF nc_gif_write
#include <gui/paint_core.h>
#include <gui/math_raster.h>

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
static void dos_pixel(int x,int y,unsigned argb) {
    pixel(x,y,quantise(argb));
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
    NcViewport view={r.x,r.y,r.w,r.h};
    NcSurface surface={NULL,0,view,dos_pixel};
    if (brush.active) nc_draw_paint(surface,view);
    else nc_draw_picture(surface,view,&photo.shown,photo.actual,&photo.dx,&photo.dy);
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
/* Convert button transitions from INT 33h to device-independent actions. */
static int paint_event(int x,int y,int down,int prev,int moved,int wheel) {
    if (!brush.active || !drawn.image.w) return -1;
    int action;
    if (prev&~down) action=NC_POINT_RELEASE;
    else if (wheel) action=NC_POINT_WHEEL;
    else if ((down&4) && !(prev&4)) action=NC_POINT_PAN;
    else if ((down&2) && !(prev&2)) action=NC_POINT_PICK;
    else if ((down&1) && !(prev&1)) action=NC_POINT_DRAW;
    else if (moved && down) action=NC_POINT_MOVE;
    else return -1;
    return nc_paint_pointer(x,y,action,down&1,wheel);
}
#endif
