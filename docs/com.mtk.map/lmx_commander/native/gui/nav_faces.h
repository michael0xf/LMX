#ifndef NC_NAV_FACES_H
#define NC_NAV_FACES_H
static unsigned nc_nav_button(int x,int y,int w,int h,int light,int enabled) {
    NcInk ink=nc_button_ink(34,light);
    nc_fill(x,y,w,h,light?0xffdcf8ff:nc_pixel(NC_BLUE));
    if (enabled && w>2 && h>2)
        nc_pill_fill((NcPillBox){x+1,y+1,w-2,h-2},nc_pixel(ink.bg));
    return nc_pixel(ink.fg);
}
/* layout.lmx supplies the actual UTF-8 captions. Keep a cluster together
   so the ordinary text renderer can select the system fallback face. */
static void nc_draw_nav(const NcFrame *f,int i,int span,int x,int y,int h) {
    const NcCell *p=f->cells+i;
    int w=span*ui.cw,light=f->light;
    unsigned ink=nc_nav_button(x,y,w,h,light,p->role<NC_NAV_OFF);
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
