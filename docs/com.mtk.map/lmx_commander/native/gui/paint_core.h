#ifndef NC_PAINT_CORE_H
#define NC_PAINT_CORE_H

/* Pixel editor for NcPaint. The viewer owns its original, immutable
   frame. The editor owns the current pixels, one undo and an encoded copy.
   Only the suffix selects a codec. No file I/O happens here. */
typedef struct {
    unsigned *data;
    int w,h,dirty;
} NcBitmap;
typedef struct {
    int x,y,w,h;             /* clip rectangle in screen pixels */
    int left,top,zoom;       /* screen origin of image (0,0) and pixel size */
} NcPaintView;
static struct {
    NcBitmap image,undo;
    NcPaintView view[2];
    int active,x,y,cx,cy,panX,panY,zoom;
    int stroke,changed,pan,dragX,dragY;
    unsigned ink;
    unsigned char *encoded;
    char info[256];
    int strip,playing,index,count,capacity,animated;
    int stamp;
    uint64_t deadline;
    struct NcPaintCell *cells;
} brush;

#include "paint_frames.h"

int nc_paint_active(void) { return brush.active; }
int nc_paint_dirty(void) { return brush.image.dirty; }
void nc_paint_dispose(void) {
    nc_image_release(brush.encoded);
    brush.encoded=NULL;
}
void nc_paint_end(void) {
    nc_paint_dispose();
    nc_strip_free();
    free(brush.undo.data);
    memset(&brush,0,sizeof brush);
    brush.stamp=1;
}
static void nc_paint_center(void) {
    brush.cx=brush.x=brush.image.w/2;
    brush.cy=brush.y=brush.image.h/2;
    brush.panX=brush.panY=0;
    brush.stroke=brush.pan=0;
}
int nc_paint_ready(void) {
    if (brush.image.data) return 1;
    if (!brush.active || !NC_PAINT_SOURCE.pixels) return 0;
    int w=NC_PAINT_SOURCE.w,h=NC_PAINT_SOURCE.h;
    if (NC_PAINT_SOURCE.count) {
        if (!nc_strip_open(&NC_PAINT_SOURCE)) return 0;
        if (NC_PAINT_START) nc_paint_seek(NC_PAINT_START,0);
        nc_paint_center();
        return 1;
    }
    size_t size=(size_t)w*h*sizeof(unsigned);
    unsigned *data=malloc(size);
    if (!data) return 0;
    memcpy(data,NC_PAINT_SOURCE.pixels,size);
    brush.image=(NcBitmap){data,w,h,0};
    nc_paint_center();
    return 1;
}
int nc_paint_begin(int blank) {
    nc_paint_end();
    if (blank) {
        brush.image=(NcBitmap){calloc(256*256,sizeof(unsigned)),256,256,0};
        if (!brush.image.data) return 0;
        nc_paint_center();
    }
    brush.active=1;
    brush.zoom=8;
    brush.ink=0xff126bd6;
    ++brush.stamp;
    nc_paint_reset_input();
    return 1;
}
static unsigned nc_paint_pixel(void) {
    return brush.image.data[brush.y*brush.image.w+brush.x];
}
static int nc_paint_bound(int n,int upper) {
    return n<0?0:n>upper?upper:n;
}
static void nc_paint_mark(int x,int y,int follow) {
    brush.x=nc_paint_bound(x,brush.image.w-1);
    brush.y=nc_paint_bound(y,brush.image.h-1);
    if (follow) { brush.cx=brush.x; brush.cy=brush.y; }
}
void nc_paint_move(int dx,int dy) {
    nc_paint_mark(brush.x+dx,brush.y+dy,1);
    NcPaintView *v=&brush.view[0];
    if (brush.x<brush.panX || brush.x>=brush.panX+v->w)
        brush.panX=brush.x-v->w/2;
    if (brush.y<brush.panY || brush.y>=brush.panY+v->h)
        brush.panY=brush.y-v->h/2;
}
void nc_paint_zoom(int dir) {
    if (dir>0 && brush.zoom<64) brush.zoom*=2;
    if (dir<0 && brush.zoom>2) brush.zoom/=2;
    brush.cx=brush.x; brush.cy=brush.y;
}
void nc_paint_pick(void) { brush.ink=nc_paint_pixel(); }
void nc_paint_ink(int r,int g,int b,int a) {
    brush.ink=((unsigned)a<<24)|((unsigned)r<<16)|((unsigned)g<<8)|(unsigned)b;
}
int nc_paint_undo(void) {
    if (!brush.undo.data) return 0;
    int resize=brush.image.w!=brush.undo.w || brush.image.h!=brush.undo.h;
    if (!brush.cells || brush.cells[brush.index].owned) free(brush.image.data);
    if (brush.cells) brush.cells[brush.index].owned=1;
    brush.image=brush.undo;
    brush.undo=(NcBitmap){0};
    brush.stroke=0;
    ++brush.stamp;
    if (resize) nc_paint_center();
    return 1;
}
/* A drag, including the interpolated pixels between motion events, takes
   one undo slot. A repeated click on the same RGBA value takes none. */
static int nc_paint_stroke(int x,int y,int first) {
    NcBitmap *b=&brush.image;
    int dx=abs(brush.x-x),sx=x<brush.x?1:-1;
    int dy=-abs(brush.y-y),sy=y<brush.y?1:-1;
    int error=dx+dy;
    if (first) brush.changed=0;
    for (;;) {
        int i=y*b->w+x;
        if (b->data[i]!=brush.ink) {
            if (!brush.changed) {
                if (!nc_strip_writable()) { brush.stroke=0; return 0; }
                size_t size=(size_t)b->w*b->h*sizeof(unsigned);
                unsigned *copy=realloc(brush.undo.data,size);
                if (!copy) { brush.stroke=0; return 0; }
                memcpy(copy,b->data,size);
                brush.undo=*b; brush.undo.data=copy;
                brush.changed=1;
            }
            b->data[i]=brush.ink;
            b->dirty=1;
            ++brush.stamp;
        }
        if (x==brush.x && y==brush.y) return 1;
        int twice=2*error;
        if (twice>=dy) { error+=dy; x+=sx; }
        if (twice<=dx) { error+=dx; y+=sy; }
    }
}
int nc_paint_put(void) { return nc_paint_stroke(brush.x,brush.y,1); }

/* Image mode resamples the source using nearest neighbours. Canvas mode
   only translates it. Zero-filled margins have RGBA (0,0,0,0). */
int nc_paint_resize(int w,int h,int image,int keep,int anchor) {
    NcBitmap b=brush.image;
    if (!b.data || w<1 || w>65535 || anchor<0 || anchor>8) return 0;
    if (!h && image) {
        int64_t height=((int64_t)b.h*w+b.w/2)/b.w;
        if (height>65535) return 0;
        h=height?(int)height:1;
    }
    if (h<1 || h>65535) return 0;
    int sw=image?w:b.w,sh=image?h:b.h;
    int cw=image && keep?b.w:w,ch=image && keep?b.h:h;
    if (ch>NC_IMAGE_RASTER/(4*cw) || brush.count>1 || !nc_strip_writable()) return 0;
    if (w==b.w && h==b.h) return 1;
    int left=(cw-sw)*(anchor%3)/2,top=(ch-sh)*(anchor/3)/2;
    unsigned *out=calloc((size_t)cw*ch,sizeof(unsigned));
    if (!out) return 0;
    for (int y=top>0?top:0;y<ch && y<top+sh;++y) {
        int sy=(int)((int64_t)(y-top)*b.h/sh);
        for (int x=left>0?left:0;x<cw && x<left+sw;++x) {
            int sx=(int)((int64_t)(x-left)*b.w/sw);
            out[y*cw+x]=b.data[sy*b.w+sx];
        }
    }
    free(brush.undo.data);
    brush.undo=b;
    brush.image=(NcBitmap){out,cw,ch,1};
    ++brush.stamp;
    nc_paint_center();
    return 1;
}
void nc_paint_name(char *line,const char *source) {
    if (!source || strlen(source)>230) source="drawing";
    strcpy(line,source);
    char *ext=strrchr(line,'.');
    if (ext && ext!=line) *ext=0;
    size_t n=strlen(line);
    if (brush.animated) strcpy(line+n,"-paint.gif");
    else if (NC_PAINT_SOURCE.pages>1)
        snprintf(line+n,256-n,"-p%d.png",NC_PAINT_SOURCE.page+1);
    else strcpy(line+n,"-paint.png");
}
int nc_paint_format(char *line,int step) {
    int i=nc_format(line), count=(int)(sizeof nc_formats/sizeof *nc_formats);
    char *ext=strrchr(line,'.');
    if (!ext || ext==line) ext=line+strlen(line);
    if (ext==line) { strcpy(line,"drawing"); ext=line+7; }
    const char *next=nc_formats[i<0 ? 0 : (i+count+step)%count];
    if (brush.count>1) next=i>=0 && !strcmp(nc_formats[i],".gif")?".png":".gif";
    if (ext-line+strlen(next)>=256) return 0;
    strcpy(ext,next);
    return 1;
}
int nc_paint_encode(const char *line) {
    nc_paint_dispose();
    int i=nc_format(line);
    if (i<0) return 0;
    if (brush.animated && !strcmp(nc_formats[i],".gif")) return nc_strip_encode();
    if (brush.count>1 && strcmp(nc_formats[i],".png")) return -2;
    NcBitmap b=brush.image;
    if (!strcmp(nc_formats[i],".ico") && (b.w>256 || b.h>256)) return -1;
    /* A successful save clears dirty even after a change. Only an exact
       match to the immutable input permits copying the JPEG stream. */
    const NcRaster *src=&NC_PAINT_SOURCE;
    const NcImageJpeg *jpeg=NULL;
    if (src->original.data && src->pixels && b.w==src->w && b.h==src->h &&
        (!strcmp(nc_formats[i],".pdf") || !strcmp(nc_formats[i],".svg") || !strcmp(nc_formats[i],".jpg")) &&
        !memcmp(b.data,src->pixels,(size_t)b.w*b.h*sizeof *b.data))
        jpeg=&src->original;
    return nc_image_encode_source(nc_formats[i],b.data,b.w,b.h,jpeg,&brush.encoded);
}
char *nc_paint_data(void) { return (char *)brush.encoded; }
int nc_paint_saved(const char *path) {
    /* A frame export does not save the other frames or their timing. */
    int i=nc_format(path);
    if (brush.animated && i>=0 && strcmp(nc_formats[i],".gif")) return 0;
    brush.image.dirty=0;
    brush.undo.dirty=1;
    return 1;
}
#define NC_RGBA(c) (((c)>>16)&255),(((c)>>8)&255),((c)&255),((c)>>24)
char *nc_paint_info(int line) {
    char *s=brush.info;
    if (line==0)
        snprintf(s,sizeof brush.info,"LMX Paint %s %d × %d    1:1    Лупа ×%d",brush.image.dirty?"*":" ",
            brush.image.w,brush.image.h,brush.zoom);
    if (line==0 && (brush.animated || brush.strip)) {
        size_t n=strlen(s);
        snprintf(s+n,sizeof brush.info-n,"   GIF %d/%d   %d мс%s",brush.index+1,nc_paint_frames(),
            nc_paint_delay(-1)*10,brush.playing?NC_PAINT_PLAY:"");
    }
    if (line==4) snprintf(s,sizeof brush.info,"%d",nc_paint_delay(-1));
    if (line==1) {
        unsigned p=nc_paint_pixel();
        snprintf(s,sizeof brush.info,"(%d, %d)   RGBA %u %u %u %u    Кисть %u %u %u %u",
                 brush.x,brush.y,NC_RGBA(p),NC_RGBA(brush.ink));
    }
    if (line==2) snprintf(s,sizeof brush.info,"%d %d",brush.image.w,brush.image.h);
    if (line==3) snprintf(s,sizeof brush.info,"%u %u %u %u",NC_RGBA(brush.ink));
    return s;
}
#undef NC_RGBA

#include "pixel_canvas.h"
#endif
