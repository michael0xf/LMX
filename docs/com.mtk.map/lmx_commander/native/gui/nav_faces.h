#ifndef NC_NAV_FACES_H
#define NC_NAV_FACES_H
static unsigned nc_nav_button(int x,int y,int w,int h,int light,int enabled,int focused) {
    unsigned edge=light?0xff8ccada:nc_pixel(NC_CYAN);
    unsigned face=light?0xffb8ecf3:nc_pixel(NC_BLUE);
    unsigned ink=light?0xff063059:nc_pixel(NC_BRIGHT_CYAN);
    if (!enabled) ink=light?0xff65869b:nc_pixel(NC_GRAY);
    if (enabled && focused) {
        NcInk selected=nc_button_ink(4,light);
        face=nc_pixel(selected.bg);
        ink=nc_pixel(selected.fg);
    }
    nc_fill(x,y,w,h,light?0xffdcf8ff:nc_pixel(NC_BLUE));
    if (w>=7 && h>=9) {
        nc_fill(x+2,y+1,w-4,h-2,edge);
        nc_fill(x+1,y+3,w-2,h-6,edge);
        nc_fill(x+3,y+2,w-6,h-4,face);
        nc_fill(x+2,y+4,w-4,h-8,face);
    }
    return ink;
}
/* layout.lmx supplies the actual UTF-8 captions. Keep a cluster together
   so the ordinary text renderer can select the system fallback face. */
static void nc_draw_nav(const NcFrame *f,int i,int span,int x,int y,int h) {
    const NcCell *p=f->cells+i;
    int w=span*ui.cw,light=f->light;
    unsigned ink=nc_nav_button(x,y,w,h,light,p->role<NC_NAV_OFF,p->attrs&NC_NAV_SELECTED);
    int used=0,count=0;
    for (int j=0;j<span;j++) if (p[j].len) {
        used+=p[j].width;
        count++;
    }
    if (!used) return;
    /* Allow a single page symbol to use the whole button. */
    int step=count==1?w/used:ui.cw;
    x+=(w-step*used)/2;
    for (int j=0;j<span;j++) if (p[j].len) {
        int width=step*p[j].width;
        nc_draw(x,y+(h-ui.ch)/2,width,f->text+p[j].off,p[j].len,ink);
        x+=width;
    }
}
#endif
