#ifndef NC_DIVIDER_H
#define NC_DIVIDER_H
/* Use the same one-cell band and pointer handling at every depth. The
   workspace owns its ratio in L2. The per-page slots remember a share
   of usable cells, excluding the separator, even after rotation or ⇄. */
static SDL_Rect nc_grip_band(int x,int y,int w,int h,int stacked,int edge) {
    if (stacked) return (SDL_Rect){x*ui.cw,(y+edge)*ui.ch,w*ui.cw,ui.ch};
    return (SDL_Rect){(x+edge)*ui.cw,y*ui.ch,ui.cw,h*ui.ch};
}

void nc_panel_grip(int shown,int focused,int dragging) {
    if ((!shown || dragging) && ui.hot==NC_OUTER) ui.hot=0;
    if (ui.drag && !dragging) {
        SDL_CaptureMouse(false);
        SDL_SetCursor(SDL_GetDefaultCursor());
    }
    ui.grip=shown;
    ui.focused=focused;
    ui.drag=dragging;
    for (int i=NC_OUTER;i<NC_TRACKS;i++) ui.tracks[i].visible=0;
    if (shown) {
        NcGrip *g=&ui.tracks[NC_OUTER];
        g->visible=1;
        g->stacked=ui.stacked;
        g->span=ui.stacked?ui.rows-5+ui.reclaimed:ui.cols;
        g->first=ui.divider;
        g->box=nc_grip_band(0,2,ui.cols,ui.rows-3+ui.reclaimed,ui.stacked,ui.divider-!ui.stacked);
    }
}

int nc_panel_split(int page,int kind,int x,int y,int w,int h,int stacked,int min_first,int min_second,int flipped) {
    int span=(stacked?h:w)-1;
    if (page<0 || page>=3 || kind<1 || kind>NC_SPLITS ||
        w<1 || h<1 || min_first<1 || min_second<1 || span<min_first+min_second) return 0;
    NcGrip *g=&ui.tracks[NC_OUTER+page*NC_SPLITS+kind];
    int share=g->share?g->share:5000;
    int first=share==5000?span/2:(span*share+5000)/10000;
    first=SDL_clamp(first,min_first,span-min_second);
    g->visible=1;
    g->stacked=stacked;
    g->flipped=flipped;
    g->origin=stacked?y:x;
    g->span=span;
    g->low=min_first;
    g->high=span-min_second;
    g->first=flipped?span-first:first;
    g->box=nc_grip_band(x,y,w,h,stacked,g->first);
    return first;
}

static void nc_grip_release(int cancel) {
    if (cancel) ui.tracks[ui.held].share=ui.savedShare;
    ui.held=0;
    SDL_CaptureMouse(false);
    SDL_SetCursor(SDL_GetDefaultCursor());
}

/* Cyan identifies the whole handle. Reserve yellow for a selected grip. */
static void nc_grip_paint(int id) {
    const NcGrip *g=&ui.tracks[id];
    SDL_Rect box=g->box;
    int drag=id==NC_OUTER?ui.drag:id==ui.held;
    int focused=id==NC_OUTER && ui.focused;
    unsigned accent=nc_pixel(drag || focused?NC_YELLOW:NC_BRIGHT_CYAN);
    unsigned ink=nc_pixel(NC_BLACK),thumb=id==ui.hot?nc_pixel(NC_WHITE):accent;
    int unit=SDL_max(1,ui.cw/8);
    int midx=box.x+box.w/2,midy=box.y+box.h/2;
    nc_fill(box.x,box.y,box.w,box.h,nc_pixel(NC_BLUE));
    if (g->stacked) {
        int size=SDL_min(box.w,6*ui.cw);
        nc_fill(box.x,midy-unit,box.w,2*unit,accent);
        nc_fill(midx-size/2,box.y+unit,size,box.h-2*unit,thumb);
        if (size>=5*ui.cw) for (int i=1;i<=2;i++) for (int s=-1;s<=1;s+=2)
            nc_fill(midx+s*(i*ui.cw)-unit,midy-unit,2*unit,2*unit,ink);
        nc_draw(midx-ui.cw/2,box.y,ui.cw,"↕",3,ink);
    } else {
        int size=SDL_min(box.h,3*ui.ch);
        nc_fill(midx-unit,box.y,2*unit,box.h,accent);
        nc_fill(box.x,midy-size/2,box.w,size,thumb);
        for (int i=1;i<=2;i++) for (int s=-1;s<=1;s+=2)
            nc_fill(midx-unit,midy+s*(i+1)*size/8-unit,2*unit,2*unit,ink);
        nc_draw(box.x,midy-ui.ch/2,ui.cw,"↔",3,ink);
    }
    if (!drag && !focused && id!=ui.hot) return;
    char tip[80];
    int percent=g->first==g->span/2?50:(100*g->first+g->span/2)/g->span;
    if (drag) snprintf(tip,sizeof tip," %d%% | %d%% ",percent,100-percent);
    else if (focused) snprintf(tip,sizeof tip," %s  Enter 50/50 ",g->stacked?"↑ ↓":"← →");
    else snprintf(tip,sizeof tip," Тяните · 2× 50/50 ");
    int chars=0;
    for (char *t=tip;*t;t+=nc_utf8(t)) ++chars;
    int width=chars*ui.cw;
    if (width>ui.cols*ui.cw) return;
    int x=midx-width/2,y=box.y+box.h+unit;
    if (g->stacked) {
        if (width>box.w) return;
        if (y+ui.ch>ui.py) y=box.y-unit-ui.ch;
    } else {
        x=box.x+box.w+unit;
        if (x+width>ui.cols*ui.cw) x=box.x-unit-width;
        if (x<0) return;
        y=midy-ui.ch/2;
    }
    nc_fill(x,y,width,ui.ch,thumb);
    for (char *t=tip;*t;x+=ui.cw) {
        int count=nc_utf8(t);
        nc_draw(x,y,ui.cw,t,count,ink);
        t+=count;
    }
}

static void nc_grip_draw(void) {
    if (!nc_window_chrome) return;
    if (ui.held && !ui.tracks[ui.held].visible) nc_grip_release(1);
    if (ui.hot && !ui.tracks[ui.hot].visible) {
        ui.hot=0;
        SDL_SetCursor(SDL_GetDefaultCursor());
    }
    int front=ui.held?ui.held:ui.hot;
    for (int i=NC_OUTER;i<NC_TRACKS;i++)
        if (i!=front && ui.tracks[i].visible) nc_grip_paint(i);
    if (front) nc_grip_paint(front);
}

static int nc_grip_at(int x,int y) {
    int hit=0;
    for (int i=NC_OUTER;i<NC_TRACKS;i++) {
        NcGrip *g=&ui.tracks[i];
        if (g->visible && x>=g->box.x && x<g->box.x+g->box.w &&
            y>=g->box.y && y<g->box.y+g->box.h) { hit=i; break; }
    }
    return hit;
}

/* Hit unadjusted pixels before text selection, painting or keycaps. During
   capture the pointer may leave the pane. Clamp the share, never the app. */
static int nc_grip_event(const SDL_Event *e,int *col,int *row) {
    if (ui.held && e->type==SDL_EVENT_KEY_DOWN && e->key.key==SDLK_ESCAPE) {
        nc_grip_release(1);
        return 1219;
    }
    int motion=e->type==SDL_EVENT_MOUSE_MOTION;
    int down=e->type==SDL_EVENT_MOUSE_BUTTON_DOWN;
    if (!nc_window_chrome || (!motion && !down && e->type!=SDL_EVENT_MOUSE_BUTTON_UP)) return -1;
    if (!motion && e->button.button!=SDL_BUTTON_LEFT) return -1;
    int x=(int)((motion?e->motion.x:e->button.x)*ui.px/ui.logicalW);
    int y=(int)((motion?e->motion.y:e->button.y)*ui.py/ui.logicalH);
    int release=!motion || !(e->motion.state&SDL_BUTTON_LMASK);
    if (ui.drag) {
        *col=SDL_clamp(x/ui.cw,0,ui.cols-1);
        *row=SDL_clamp(y/ui.ch,0,ui.rows-1);
        if (release) return 1212;
        if ((ui.stacked?*row-2:*col+1)==ui.divider) return 0;
        return 1211;
    }
    if (ui.held) {
        NcGrip *g=&ui.tracks[ui.held];
        int edge=(g->stacked?y/ui.ch:x/ui.cw)-g->origin;
        int first=SDL_clamp(g->flipped?g->span-edge:edge,g->low,g->high);
        if ((g->flipped?g->span-first:first)!=g->first)
            g->share=first==g->span/2?5000:(10000*first+g->span/2)/g->span;
        else if (!release) return 0;
        if (release) nc_grip_release(0);
        return 1219;
    }
    int hit=nc_grip_at(x,y);
    NcGrip *target=&ui.tracks[hit];
    if (motion && !e->motion.state && !ui.press && ui.select!=1) {
        if (ui.hot!=hit) {
            ui.hot=hit;
            nc_repaint();
            if (!hit) SDL_SetCursor(SDL_GetDefaultCursor());
        }
        if (!hit) return -1;
        SDL_SetCursor(target->stacked?ui.ns:ui.ew);
        return 0;
    }
    if (!hit || !down) return -1;
    ui.press=ui.select=ui.hot=0;
    if (e->button.clicks>=2) {
        if (hit==NC_OUTER) return 1213;
        target->share=0;
        return 1219;
    }
    SDL_SetCursor(target->stacked?ui.ns:ui.ew);
    SDL_CaptureMouse(true);
    if (hit==NC_OUTER) return 1210;
    ui.held=hit;
    ui.savedShare=target->share;
    return 1219;
}
#endif
