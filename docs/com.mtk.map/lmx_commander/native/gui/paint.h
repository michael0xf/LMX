#ifndef NC_GUI_PAINT_H
#define NC_GUI_PAINT_H

/* SDL raster port for NcPaint. The viewer owns its original, immutable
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
    Uint64 deadline;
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
    if (!brush.active || !photo.shown.pixels) return 0;
    int w=photo.shown.w,h=photo.shown.h;
    if (photo.shown.count) {
        if (!nc_strip_open(&photo.shown)) return 0;
        nc_paint_center();
        return 1;
    }
    size_t size=(size_t)w*h*sizeof(unsigned);
    unsigned *data=malloc(size);
    if (!data) return 0;
    memcpy(data,photo.shown.pixels,size);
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
    ui.press=ui.select=0;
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
    else if (photo.shown.pages>1)
        snprintf(line+n,256-n,"-p%d.png",photo.shown.page+1);
    else strcpy(line+n,"-paint.png");
}
int nc_paint_format(char *line,int step) {
    int i=nc_format(line), count=(int)SDL_arraysize(nc_formats);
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
    const NcRaster *src=&photo.shown;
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
            nc_paint_delay(-1)*10,brush.playing?"   ▶":"");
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

static void nc_paint_view(int lens,int x,int y,int w,int h) {
    NcBitmap b=brush.image;
    int z=lens?brush.zoom:1;
    NcPaintView *v=&brush.view[lens];
    *v=(NcPaintView){x,y,w,h,0,0,z};
    if (lens) {
        v->left=x+(w-z)/2-brush.cx*z;
        v->top=y+(h-z)/2-brush.cy*z;
    } else {
        brush.panX=nc_pan(brush.panX,b.w,w);
        brush.panY=nc_pan(brush.panY,b.h,h);
        v->left=x+(w>b.w?(w-b.w)/2:-brush.panX);
        v->top=y+(h>b.h?(h-b.h)/2:-brush.panY);
    }
    nc_fill(x,y,w,h,lens?0xff192535:0xff101923);
    int x0=v->left>x?v->left:x, y0=v->top>y?v->top:y;
    int x1=v->left+b.w*z, y1=v->top+b.h*z;
    if (x1>x+w) x1=x+w;
    if (y1>y+h) y1=y+h;
    int vx=x0,vy=y0,vw=x1-x0,vh=y1-y0;
    nc_clip_span(&vx,&vy,&vw,&vh);
    x0=vx; y0=vy; x1=vx+vw; y1=vy+vh;
    for (int j=y0;j<y1;++j) {
        unsigned *dst=(unsigned *)ui.canvas->pixels+j*(ui.canvas->pitch/4);
        unsigned *row=b.data+((j-v->top)/z)*b.w;
        for (int i=x0;i<x1;++i) {
            unsigned c=row[(i-v->left)/z];
            dst[i]=nc_picture_colour(c,i-x,j-y);
            if (z>=8 && (!((j-v->top)%z) || !((i-v->left)%z)))
                dst[i]=0xff000000u|((dst[i]&0xfefefe)>>1);
        }
    }
    /* Outline the selected pixel without replacing its centre at 1:1. */
    int d=lens?0:2;
    int ax=v->left+brush.x*z-d,ay=v->top+brush.y*z-d,size=z+2*d;
    SDL_Rect clip={x,y,w,h}, saved={0};
    int clipped=SDL_GetSurfaceClipRect(ui.canvas,&saved);
    if (ui.clip_on) {
        int x2=clip.x+clip.w, y2=clip.y+clip.h;
        if (clip.x<ui.clip.x) clip.x=ui.clip.x;
        if (clip.y<ui.clip.y) clip.y=ui.clip.y;
        if (x2>ui.clip.x+ui.clip.w) x2=ui.clip.x+ui.clip.w;
        if (y2>ui.clip.y+ui.clip.h) y2=ui.clip.y+ui.clip.h;
        clip.w=x2-clip.x; clip.h=y2-clip.y;
        if (clip.w<=0 || clip.h<=0) return;
    }
    SDL_SetSurfaceClipRect(ui.canvas,&clip);
    for (int border=0;border<=1;++border) {
        unsigned color=border?0xff161616:0xffffde57;
        int n=size+2*border,l=ax-border,t=ay-border;
        nc_fill(l,t,n,1,color); nc_fill(l,t+n-1,n,1,color);
        nc_fill(l,t,1,n,color); nc_fill(l+n-1,t,1,n,color);
    }
    SDL_SetSurfaceClipRect(ui.canvas,clipped?&saved:NULL);
}
static void nc_blit_paint(const NcFrame *f) {
    if (!brush.image.data || !f->imageHeight || f->rows!=ui.rows || f->cols!=ui.cols) return;
    int left=f->imageX*ui.cw,width=f->imageWidth*ui.cw;
    int split=width/2,top=f->imageY*ui.ch,height=f->imageHeight*ui.ch;
    if (split<4 || height<1 || top<0 || top+height>ui.py) return;
    nc_paint_view(0,left,top,split-1,height);
    nc_paint_view(1,left+split+1,top,width-split-1,height);
}
/* Return a redraw event to the regular Commander loop. Only pixels inside
   one valid viewport can be sampled. Crossing the gutter ends a stroke. */
static int nc_paint_mouse(const SDL_Event *e,int *col,int *row) {
    int down=e->type==SDL_EVENT_MOUSE_BUTTON_DOWN;
    int motion=e->type==SDL_EVENT_MOUSE_MOTION;
    int wheel=e->type==SDL_EVENT_MOUSE_WHEEL;
    if (e->type==SDL_EVENT_MOUSE_BUTTON_UP) { brush.stroke=brush.pan=0; return 0; }
    float fx=motion?e->motion.x:wheel?e->wheel.mouse_x:e->button.x;
    float fy=motion?e->motion.y:wheel?e->wheel.mouse_y:e->button.y;
    int x=(int)(fx*ui.px/ui.logicalW),y=(int)(fy*ui.py/ui.logicalH);
    *col=x/ui.cw; *row=y/ui.ch;
    if (down && e->button.button==SDL_BUTTON_LEFT && (!ui.frame || !ui.frame->imageHeight ||
            *col<ui.frame->imageX || *col>=ui.frame->imageX+ui.frame->imageWidth ||
            *row>=ui.frame->imageY+ui.frame->imageHeight)) return 1202;
    if (!brush.image.data || !ui.frame || !ui.frame->imageHeight) return 0;
    if (down && e->button.button==SDL_BUTTON_LEFT && *row<ui.frame->imageY) return 1202;
    if (brush.strip) return 0;
    if (motion && brush.pan) {
        brush.panX+=brush.dragX-x; brush.panY+=brush.dragY-y;
        brush.dragX=x; brush.dragY=y;
        return 1205;
    }
    for (int i=0;i<2;++i) {
        NcPaintView v=brush.view[i];
        if (x<v.x || y<v.y || x>=v.x+v.w || y>=v.y+v.h) continue;
        if (wheel) {
            float dy=e->wheel.direction==SDL_MOUSEWHEEL_FLIPPED?-e->wheel.y:e->wheel.y;
            if (dy) nc_paint_zoom(dy>0?1:-1);
            return 1205;
        }
        if (!i && down && e->button.button==SDL_BUTTON_MIDDLE) {
            brush.pan=1; brush.dragX=x; brush.dragY=y; brush.stroke=0;
            return 0;
        }
        if (x<v.left || y<v.top) break;
        int px=(x-v.left)/v.zoom,py=(y-v.top)/v.zoom;
        if (px>=brush.image.w || py>=brush.image.h) break;
        int ox=brush.x,oy=brush.y;
        nc_paint_mark(px,py,!i);
        if (down && e->button.button==SDL_BUTTON_RIGHT) nc_paint_pick();
        if (down && e->button.button==SDL_BUTTON_LEFT) {
            brush.stroke=1+i;
            if (!nc_paint_put()) return 1206;
        } else if (motion && brush.stroke==1+i && (e->motion.state&SDL_BUTTON_LMASK)) {
            if (!nc_paint_stroke(ox,oy,0)) return 1206;
        } else brush.stroke=0;
        return 1205;
    }
    brush.stroke=0;
    return 0;
}
#endif
