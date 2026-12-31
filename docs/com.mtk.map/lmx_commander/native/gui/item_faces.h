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
/* The same wrap rule is used in measurement and painting, including wide
   characters and combining marks. Never truncate a suffix to add dots. */
static int nc_item_lines(const char *s,int width) {
    int col=0,n=1;
    while (*s) {
        int span=nc_item_cluster(&s);
        if (span>width) return INT_MAX;
        if (col+span>width) {col=0; ++n;}
        col+=span;
    }
    return n;
}
static int nc_item_label(const char *s,int x,int y,int width,int height,int limit,unsigned fg) {
    int cw=0,ch=0,lines=0;
    void *font=NULL;
    for (int px=SDL_min(height,limit)&~1;px>=4;px-=2) {
        if (px==ui.ch) {font=ui.font; cw=ui.cw; ch=ui.ch;}
        else font=nc_small_face(px,&cw,&ch);
        if (!font || cw<1 || ch<1) continue;
        lines=nc_item_lines(s,width/cw);
        if (lines<=height/ch) break;
        font=NULL;
    }
    if (!font || !lines) return 0;
    y+=(height-lines*ch)/2;
    int stride=ui.canvas->pitch/4,col=0;
    while (*s) {
        const char *first=s;
        int w=nc_item_cluster(&s)*cw;
        if (col+w>width) {col=0; y+=ch;}
        unsigned *dst=(unsigned *)ui.canvas->pixels+y*stride+x+col;
        if (!nc_font_draw(font,first,(int)(s-first),dst,stride,w,ch,fg))
            nc_font_draw(font,"?",1,dst,stride,w,ch,fg);
        col+=w;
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
        int inside=d->w && col>=d->x && row>=d->y && col+b->w<=d->x+d->w && row+b->h<=d->y+d->h;
        if (inside!=modal) continue;
        const NcCell *cells=f->cells+b->pos;
        int clear=1;
        for (int i=0;clear && i<b->h;i++) for (int j=0;j<b->w;j++) {
            const NcCell *cell=cells+i*f->cols+j;
            if (cell->caption!=id || (cell->attrs&NC_NAV_MATCH) || cell->pill) { clear=0; break; }
        }
        if (!clear) continue;
        int x=col*ui.cw,y=row*ui.ch;
        int w=SDL_min(b->w*ui.cw,ui.px-x)-nc_gui_pixels(1)*2;
        int h=SDL_min(b->h*ui.ch,ui.py-y);
        if (w<4 || h<4) continue;
        if (!nc_visible(x,y,w+nc_gui_pixels(1)*2,h)) continue;
        NcInk ink=nc_window_ink(f,b->pos);
        const char *title=f->text+b->text;
        const char *meta=b->detail?f->text+b->detail:NULL;
        int small=meta && *meta?SDL_max(4,(ui.ch*7/10)&~1):0;
        int footer=small?SDL_min(ui.ch,*title?h/2:h):0;
        nc_fill(x,y,w+nc_gui_pixels(1)*2,h,nc_pixel(ink.bg));
        if (*title && !nc_item_label(title,x,y,w,h-footer,ui.ch,nc_pixel(ink.fg))) {
            /* At tiny sizes the full item can exceed even a 4px face.
               Preserve the normal leading text. The status line also has
               the full name and fitting uses the entire panel there. */
            int stride=ui.canvas->pitch/4;
            for (int i=0;i<b->w && (i+1)*ui.cw<=w;i++) {
                const NcCell *cell=cells+i;
                if (!cell->len || (i+cell->width)*ui.cw>w || h<ui.ch) continue;
                unsigned *out=(unsigned *)ui.canvas->pixels+y*stride+x+i*ui.cw;
                nc_font_draw(ui.font,f->text+cell->off,cell->len,out,stride,ui.cw*cell->width,ui.ch,nc_pixel(ink.fg));
            }
        }
        if (footer) {
            unsigned color=ink.bg==NC_BLUE?NC_GRAY:ink.fg;
            nc_item_label(meta,x,y+h-footer,w,footer,small,nc_pixel(color));
        }
    }
}
#endif
