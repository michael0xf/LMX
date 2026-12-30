#ifndef NC_NAV_FACES_H
#define NC_NAV_FACES_H
/* The page and search glyphs in layout.lmx are missing in many monospace
   fonts. Draw them at the current cell height, including on narrow panes. */
static void nc_nav_arrow(int x,int y,int length,int across,int forward,unsigned ink) {
    int head=SDL_max(2,(length+1)/3),stem=SDL_max(1,length/5);
    for (int i=0;i<length;i++) {
        int span=i<head?2*i+1:stem;
        int at=forward?length-1-i:i;
        if (across) nc_fill(x+at,y-span/2,1,span,ink);
        else nc_fill(x-span/2,y+at,span,1,ink);
    }
}

static void nc_nav_lens(int x,int y,int size,int stroke,int right,unsigned ink) {
    int radius=size*3/8;
    int cx=right?x+radius:x+size-1-radius,cy=y+radius;
    int inner=radius-stroke;
    for (int j=-radius;j<=radius;j++) {
        int outer=radius,hole=SDL_max(0,inner);
        while (outer*outer+j*j>radius*(radius+1)) --outer;
        while (hole && hole*hole+j*j>inner*(inner+1)) --hole;
        if (!hole) nc_fill(cx-outer,cy+j,2*outer+1,1,ink);
        else {
            nc_fill(cx-outer,cy+j,outer-hole,1,ink);
            nc_fill(cx+hole+1,cy+j,outer-hole,1,ink);
        }
    }
    for (int i=radius*2/3;i<size-radius-stroke;i++)
        nc_fill(right?cx+i:cx-i-stroke+1,cy+i,stroke,stroke,ink);
}

static void nc_draw_nav(int x,int y,int w,int h,int action,int enabled,int light) {
    unsigned edge=light?0xff8ccada:0xff0a686a;
    unsigned face=light?0xffb8ecf3:0xff101316;
    unsigned ink=light?0xff063059:0xff60ffff;
    if (!enabled) {
        face=light?0xffd4ebf3:0xff0d1821;
        ink=light?0xff65869b:0xff7295b6;
    }
    /* The narrow gutters and rounded corners match the original toolbar.
       The whole cell span still owns the hit test. */
    unsigned backdrop=light?0xffdcf8ff:0xff020c20;
    nc_fill(x,y,w,h,backdrop);
    if (w<7 || h<9) {
        nc_fill(x,y,w,h,edge);
        return;
    }
    nc_fill(x+2,y+1,w-4,h-2,edge);
    nc_fill(x+1,y+3,w-2,h-6,edge);
    nc_fill(x+3,y+2,w-6,h-4,face);
    nc_fill(x+2,y+4,w-4,h-8,face);
    if (action==4) {
        /* Each font backend accepts one cluster, including the bitmap port. */
        int step=SDL_min(ui.cw,(w-2)/3);
        if (step>0) for (int i=0;i<3;i++)
            nc_draw(x+(w-3*step)/2+i*step,y+(h-ui.ch)/2,step,&"all"[i],1,ink);
        return;
    }
    int next=action>=6;
    int size=SDL_min(SDL_min(h*7/10,ui.ch+2),w-2);
    if (size<4) return;
    if (action==1 || action==8) {
        int left=x+(w-size)/2,top=y+(h-size)/2,stroke=SDL_max(1,size/8);
        int offset=size/4,side=left+(next?0:offset);
        nc_fill(side,top,size-offset,size,ink);
        nc_fill(side+stroke,top+stroke,size-offset-2*stroke,size-2*stroke,face);
        nc_fill(next?left+size-offset-stroke:left,y+h/2-size/4,offset+stroke,size/2,face);
        nc_nav_arrow(left+(next?offset:0),y+h/2,size-offset,1,next,ink);
        return;
    }
    /* Up arrows precede their icons. Down arrows follow them. */
    size=SDL_min(size,SDL_max(4,(w-2)*6/11));
    int arrow=2*SDL_max(2,(size+1)/3)-1,gap=SDL_max(1,size/6);
    if (size+gap+arrow>w) {
        nc_nav_arrow(x+w/2,y+(h-size)/2,size,0,next,ink);
        return;
    }
    int left=x+(w-size-gap-arrow)/2,top=y+(h-size)/2;
    int symbol=left+(next?0:arrow+gap),stroke=SDL_max(1,(size+2)/8);
    nc_nav_arrow(left+(next?size+gap:0)+arrow/2,top,size,0,next,ink);
    if (action==2 || action==7) {
        int screen=size*2/3,sy=y+(h-screen)/2;
        nc_fill(symbol,sy,size,screen,ink);
        nc_fill(symbol+stroke,sy+stroke,size-2*stroke,screen-2*stroke,face);
    } else nc_nav_lens(symbol,top,size,stroke,next,ink);
}
#endif
