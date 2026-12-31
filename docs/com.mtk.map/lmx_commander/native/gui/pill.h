#ifndef NC_PILL_H
#define NC_PILL_H

/* Application controls use the whole rectangular face. Only Klava
   keys have a circular hit area (key_faces.h). */
typedef struct { int x,y,w,h; } NcPillBox;

static NcPillBox nc_pill_box(const NcPill *b) {
    int w=b->w*ui.cw, h=b->h*ui.ch;
    int pad=SDL_min(w,h)/26;
    return (NcPillBox){b->x*ui.cw+pad,b->y*ui.ch+pad,w-2*pad,h-2*pad};
}
static int nc_pill_inside(NcPillBox b,int x,int y) {
    return x>=b.x && x<b.x+b.w && y>=b.y && y<b.y+b.h;
}
static void nc_pill_draw(const NcFrame *f,unsigned id) {
    const NcPill *p;
    NcPillBox b;
    if (!f || !f->pills || id<1 || id>f->pillCount) return;
    p=f->pills+id-1;
    b=nc_pill_box(p);
    if (!nc_visible(b.x,b.y,b.w,b.h)) return;
    NcInk ink=nc_button_ink(p->focus?4:p->role,f->light);
    nc_fill(b.x,b.y,b.w,b.h,nc_pixel(ink.bg));
    /* Fit cramped buttons with the selected face at a smaller pixel size.
       No glyph, including a multiline caption, is ever rescaled. */
    int cw=ui.cw,ch=ui.ch;
    void *font=ui.font;
    /* A one-row button already reserves a full row of
       cells. The painted inset must not make its text smaller at high DPI. */
    if (p->lines==1) {
        b=(NcPillBox){p->x*cw,p->y*ch,p->w*cw,p->h*ch};
    }
    int room=b.w;
    if (p->widest*cw>room || p->lines*ch>b.h) {
        for (int px=SDL_min(ui.ch-1,b.h/p->lines)&~1;px>=4;px-=2) {
            int sx,sy;
            void *small=nc_small_face(px,&sx,&sy);
            if (small && sx>0 && sy>0 && p->widest*sx<=room && p->lines*sy<=b.h) {
                font=small; cw=sx; ch=sy;
                break;
            }
        }
    }
    int top=b.y+(b.h-p->lines*ch)/2;
    unsigned fg=nc_pixel(ink.fg);
    int stride=ui.canvas->pitch/4;
    for (int i=0;i<p->lines;i++) {
        const NcCell *cells=f->cells+(p->y+p->first+i)*f->cols+p->x;
        int start=p->w,end=0;
        for (int j=0;j<p->w;j++) if (cells[j].pill==id && cells[j].len) {
            if (start>j) start=j;
            end=j+cells[j].width;
        }
        if (end<=start) continue;
        int left=b.x+(b.w-(end-start)*cw)/2;
        int y=top+i*ch;
        for (int j=start;j<end;j++) if (cells[j].pill==id && cells[j].len) {
            int x=left+(j-start)*cw, width=cells[j].width*cw;
            if (x<0 || y<0 || x+width>ui.px || y+ch>ui.py) continue;
            unsigned *dst=(unsigned *)ui.canvas->pixels+y*stride+x;
            if (!nc_font_draw(font,f->text+cells[j].off,cells[j].len,dst,stride,width,ch,fg))
                nc_font_draw(font,"?",1,dst,stride,width,ch,fg);
        }
    }
}
#endif
