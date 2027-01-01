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
    /* The inset separates faces. Text still has two full rows of the
       normal font, with one line centred between them for short names. */
    int cw=ui.cw,ch=ui.ch;
    b=(NcPillBox){p->x*cw,p->y*ch,p->w*cw,p->h*ch};
    int top=b.y+(b.h-p->lines*ch)/2;
    unsigned fg=nc_pixel(ink.fg);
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
        /* Preserve Commander's highlighted shortcut even when the
           action wraps to a second line. */
        int shortcut=i==0 && p->y+p->h==f->rows && p->h==2 &&
            (p->role==1 || p->role==4) && start+1<end &&
            cells[start].len==1 && f->text[cells[start].off]=='F';
        for (int j=start;j<end;j++) if (cells[j].pill==id && cells[j].len) {
            int x=left+(j-start)*cw, width=cells[j].width*cw;
            if (x<0 || y<0 || x+width>ui.px || y+ch>ui.py) continue;
            unsigned colour=fg;
            if (shortcut && j<start+2) {
                nc_fill(x,y,width,ch,nc_pixel(NC_BLUE));
                colour=nc_pixel(NC_YELLOW);
            }
            nc_draw(x,y,width,f->text+cells[j].off,cells[j].len,colour);
        }
    }
}
#endif
