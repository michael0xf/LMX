#ifndef NC_ITEM_FACES_H
#define NC_ITEM_FACES_H
/* A smaller label uses the same platform picker and monochrome rasterizer.
   Request the actual pixel size, never stretch or resample a glyph. */
typedef struct { void *font; int cw,ch,attempted; } NcSmallFace;
static NcSmallFace nc_small_faces[129];
static NcSmallFace nc_detail; /* borrows the cached face for this grid */
static void nc_close_small_faces(void) {
    for (size_t i=0;i<SDL_arraysize(nc_small_faces);i++)
        if (nc_small_faces[i].font) nc_font_close(nc_small_faces[i].font);
    memset(nc_small_faces,0,sizeof nc_small_faces);
    memset(&nc_detail,0,sizeof nc_detail);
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
/* Cache actual metrics, not a ratio of the requested font heights.
   Card height, touch targets and the final glyphs all use this face. */
static const NcSmallFace *nc_detail_face(void) {
    if (!nc_detail.attempted) {
        int px=nc_gui_pixels(ui.details?ui.details:ui.initial/2);
        nc_detail=(NcSmallFace){ui.font,ui.cw,ui.ch,1};
        for (px=SDL_min(px,ui.ch-2)&~1;px>=4;px-=2) {
            int w,h;
            void *font=nc_small_face(px,&w,&h);
            if (font && w>0 && h>0 && h<=ui.ch) {
                nc_detail=(NcSmallFace){font,w,h,1};
                break;
            }
        }
    }
    return &nc_detail;
}

/* File facts come from NcFileCard.lines[][64]. Return bytes consumed,
   including the spaces at the break. Never split a word just to fill
   a short tail after a name. Split only if even a full row is too narrow. */
int nc_metadata_piece(char *out,const char *s,int width,int offset) {
    if (!s || !*s || width<=offset || offset<0) return 0;
    const NcSmallFace *face=nc_detail_face();
    if (face->cw<1) return 0;
    int left=(width-offset)*ui.cw/face->cw;
    /* Thousands separators and the byte unit belong to one number.
       NcFileCard separates that value from the timestamp with two spaces. */
    const char *stamp=strstr(s,"  ");
    if (offset && stamp && stamp-s>left && stamp-s<=width*ui.cw/face->cw) return 0;
    const char *end=s,*space=NULL;
    while (*end) {
        const char *next=end;
        int cells=nc_item_cluster(&next);
        if (*end==' ') space=end;
        if (cells>left) {
            if (space) end=space;
            else if (offset) return 0;
            break;
        }
        left-=cells;
        end=next;
    }
    if (end==s || end-s>=64) return 0;
    memcpy(out,s,(size_t)(end-s));
    out[end-s]=0;
    while (*end==' ') end++;
    return (int)(end-s);
}

static int nc_caption_visible(const NcCell *p,unsigned id) {
    return p->caption==id && !(p->attrs&NC_NAV_MATCH) && !p->pill;
}
static void nc_metadata_label(const char *s,int x,int y,int width,int height,unsigned fg,
                              const NcCell *cells,unsigned id) {
    int origin=x;
    const NcSmallFace *face=nc_detail_face();
    if (!face->font || face->ch>height) return;
    /* Align the small text with the lower part of the name's line. */
    y+=(height-face->ch)*3/4;
    int stride=ui.canvas->pitch/4;
    while (*s) {
        const char *first=s;
        int w=nc_item_cluster(&s)*face->cw;
        if (w>width) break;
        int col=(x-origin)/ui.cw,last=(x+w-1-origin)/ui.cw;
        while (col<=last && nc_caption_visible(cells+col,id)) col++;
        if (col>last) {
            unsigned *dst=(unsigned *)ui.canvas->pixels+y*stride+x;
            if (!nc_font_draw(face->font,first,(int)(s-first),dst,stride,w,face->ch,fg))
                nc_font_draw(face->font,"?",1,dst,stride,w,face->ch,fg);
        }
        width-=w;
        x+=w;
    }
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
        /* A menu may hide just the middle of a caption. Keep both
           exposed ends in the small face, even during a partial repaint. */
        int first=0;
        while (first<b->w && !nc_caption_visible(cells+first,id)) first++;
        if (first==b->w) continue;
        int x=col*ui.cw,y=row*ui.ch;
        int w=SDL_min(b->w*ui.cw,ui.px-x);
        int h=SDL_min(ui.ch,ui.py-y);
        if (w<4 || h<4) continue;
        if (!nc_visible(x,y,w,h)) continue;
        NcInk ink=nc_window_ink(f,b->pos+first);
        const char *meta=f->text+b->text;
        unsigned color=ink.bg==NC_BLUE?NC_GRAY:ink.fg;
        for (int j=first;j<b->w;) {
            int start=j;
            while (j<b->w && nc_caption_visible(cells+j,id)) j++;
            nc_fill(x+start*ui.cw,y,SDL_min(w,j*ui.cw)-start*ui.cw,h,nc_pixel(ink.bg));
            while (j<b->w && !nc_caption_visible(cells+j,id)) j++;
        }
        nc_metadata_label(meta,x,y,w,h,nc_pixel(color),cells,id);
    }
}
#endif
