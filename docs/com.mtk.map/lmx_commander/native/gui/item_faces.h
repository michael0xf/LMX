#ifndef NC_ITEM_FACES_H
#define NC_ITEM_FACES_H
#include <limits.h>
/* A smaller label uses the same platform picker and monochrome rasterizer.
   Request the actual pixel size, never stretch or resample a glyph. */
typedef struct { void *font; int cw,ch,attempted; } NcSmallFace;
static NcSmallFace nc_small_faces[129];
static void nc_close_small_faces(void) {
    for (size_t i=0;i<SDL_arraysize(nc_small_faces);i++)
        if (nc_small_faces[i].font) nc_font_close(nc_small_faces[i].font);
    memset(nc_small_faces,0,sizeof nc_small_faces);
}
static void *nc_small_face(int pixels,int *cw,int *ch) {
    if (pixels<4 || pixels>256) return NULL;
    NcSmallFace *f=nc_small_faces+(pixels+1)/2;
    if (!f->attempted) {
        f->attempted=1;
        f->font=nc_font_open("monospace",pixels,&f->cw,&f->ch);
    }
    *cw=f->cw; *ch=f->ch;
    return f->font;
}
static int nc_item_cluster(const char **s) {
    int cols=vterm_unicode_width(SDL_StepUTF8(s,NULL));
    while (**s) {
        const char *next=*s;
        if (vterm_unicode_width(SDL_StepUTF8(&next,NULL))) break;
        *s=next;
    }
    return SDL_max(cols,1);
}
/* Only the small file facts reach this renderer. Keep the date and time
   together whenever possible, breaking at a space before splitting a token. */
static const char *nc_metadata_end(const char *s,int width) {
    const char *start=s,*space=NULL;
    while (*s) {
        const char *next=s;
        int cells=nc_item_cluster(&next);
        if (cells>width) {
            if (*s==' ') return s;
            return space && space>start?space:s;
        }
        if (*s==' ') space=s;
        width-=cells;
        s=next;
    }
    return s;
}
static int nc_metadata_lines(const char *s,int width) {
    int lines=0;
    while (*s) {
        const char *end=nc_metadata_end(s,width);
        if (end==s) return INT_MAX;
        s=end;
        while (*s==' ') s++;
        lines++;
    }
    return lines;
}
static int nc_metadata_label(const char *s,int x,int y,int width,int height,int limit,unsigned fg) {
    int cw=0,ch=0,lines=0;
    void *font=NULL;
    for (int px=SDL_min(height,limit)&~1;px>=4;px-=2) {
        if (px==ui.ch) {font=ui.font; cw=ui.cw; ch=ui.ch;}
        else font=nc_small_face(px,&cw,&ch);
        if (!font || cw<1 || ch<1) {font=NULL; continue;}
        lines=nc_metadata_lines(s,width/cw);
        if (lines<=height/ch) break;
        font=NULL;
    }
    if (!font || !lines) return 0;
    y+=(height-lines*ch)/2;
    int stride=ui.canvas->pitch/4;
    while (*s) {
        const char *end=nc_metadata_end(s,width/cw);
        if (end==s) return 0;
        int col=0;
        while (s<end) {
            const char *first=s;
            int w=nc_item_cluster(&s)*cw;
            unsigned *dst=(unsigned *)ui.canvas->pixels+y*stride+x+col;
            if (!nc_font_draw(font,first,(int)(s-first),dst,stride,w,ch,fg))
                nc_font_draw(font,"?",1,dst,stride,w,ch,fg);
            col+=w;
        }
        while (*s==' ') s++;
        y+=ch;
    }
    return 1;
}
/* Modal content is composited after the image, keyboard and pane outlines.
   Paint each fitted label once, on the same layer as its original cells. */
static void nc_draw_captions(const NcFrame *f,int modal) {
    if (!f || !f->captions) return;
    for (unsigned id=1;id<=f->captionCount;id++) {
        const NcCaption *b=f->captions+id-1;
        const NcPaneRect *d=&f->dialog;
        int col=b->pos%f->cols,row=b->pos/f->cols;
        int inside=d->w && col>=d->x && row>=d->y && col+b->w<=d->x+d->w && row<d->y+d->h;
        if (inside!=modal) continue;
        const NcCell *cells=f->cells+b->pos;
        int clear=1;
        for (int j=0;j<b->w;j++) {
            const NcCell *cell=cells+j;
            if (cell->caption!=id || (cell->attrs&NC_NAV_MATCH) || cell->pill) { clear=0; break; }
        }
        if (!clear) continue;
        int x=col*ui.cw,y=row*ui.ch;
        int w=SDL_min(b->w*ui.cw,ui.px-x)-nc_gui_pixels(1)*2;
        int h=SDL_min(ui.ch,ui.py-y);
        if (w<4 || h<4) continue;
        if (!nc_visible(x,y,w+nc_gui_pixels(1)*2,h)) continue;
        NcInk ink=nc_window_ink(f,b->pos);
        const char *meta=f->text+b->text;
        /* File facts keep their own 14-unit face across changes to the
           default text size. Shrink only when the actual cell requires it. */
        int small=SDL_max(4,SDL_min(nc_gui_pixels(14),ui.ch-2)&~1);
        unsigned color=ink.bg==NC_BLUE?NC_GRAY:ink.fg;
        nc_fill(x,y,w+nc_gui_pixels(1)*2,h,nc_pixel(ink.bg));
        nc_metadata_label(meta,x,y,w,h,small,nc_pixel(color));
    }
}
#endif
