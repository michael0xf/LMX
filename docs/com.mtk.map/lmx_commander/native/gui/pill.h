#ifndef NC_PILL_H
#define NC_PILL_H

/* A short ClearShell label gets a circle. A longer or multiline label
   stretches the middle, never the radius of either end. Pixel centres
   are in doubled units so an even diameter has exact mirror symmetry. */
typedef struct { int x,y,w,h; } NcPillBox;

static NcPillBox nc_pill_box(const NcPill *b) {
    int w=b->w*ui.cw, h=b->h*ui.ch;
    int pad=SDL_min(w,h)/26;
    int width=w-2*pad,height=h-2*pad;
    if (b->lines==1 && b->widest<4) {
        int d=SDL_min(width,height);
        if (d>=b->widest*ui.cw || d==width) width=height=d;
    }
    int x=b->x*ui.cw+(w-width)/2;
    int y=b->y*ui.ch+(h-height)/2;
    return (NcPillBox){x,y,width,height};
}
static int nc_pill_inside(NcPillBox b,int x,int y) {
    int diameter=SDL_min(b.w,b.h);
    if (x<b.x || x>=b.x+b.w || y<b.y || y>=b.y+b.h) return 0;
    int dx=abs(2*(x-b.x)+1-b.w)-(b.w-diameter);
    int dy=abs(2*(y-b.y)+1-b.h)-(b.h-diameter);
    return dx<=0 || dy<=0 || (int64_t)dx*dx+(int64_t)dy*dy<=(int64_t)diameter*diameter;
}
static void nc_pill_fill(NcPillBox b,unsigned pixel) {
    /* Mirror each scanline about both axes. Use the pointer predicate
       itself to choose the first painted pixel, including the half-caps. */
    int inset=b.w/2;
    for (int i=0;i<(b.h+1)/2;i++) {
        while (inset && nc_pill_inside(b,b.x+inset-1,b.y+i)) --inset;
        nc_fill(b.x+inset,b.y+i,b.w-2*inset,1,pixel);
        int mirror=b.h-i-1;
        if (mirror!=i) nc_fill(b.x+inset,b.y+mirror,b.w-2*inset,1,pixel);
    }
}
static void nc_pill_draw(const NcFrame *f,unsigned id) {
    const NcPill *p=f->pills+id-1;
    NcPillBox b=nc_pill_box(p);
    NcInk ink=nc_ink(p->role,f->light);
    if (p->focus) {
        int thickness=SDL_min(b.h,b.w)/14+1;
        nc_pill_fill(b,nc_pixel(NC_YELLOW));
        b.x+=thickness; b.w-=2*thickness;
        b.y+=thickness; b.h-=2*thickness;
        ink=(NcInk){NC_WHITE,NC_RED};
    }
    nc_pill_fill(b,nc_pixel(ink.bg));
    /* Fit cramped buttons with the selected face at a smaller pixel size.
       No glyph, including a multiline caption, is ever rescaled. */
    int cw=ui.cw,ch=ui.ch;
    void *font=ui.font;
    int room=b.w-SDL_min(b.w,b.h)/5;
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
