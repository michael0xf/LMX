#ifndef NC_DIVIDER_H
#define NC_DIVIDER_H
/* The workspace reserves an entire character cell between the two panes.
   This band, not the internal file-column rules, is the resize target. */
static SDL_Rect nc_grip_track(void) {
    if (ui.stacked) return (SDL_Rect){0,(ui.divider+2)*ui.ch,ui.cols*ui.cw,ui.ch};
    return (SDL_Rect){(ui.divider-1)*ui.cw,2*ui.ch,ui.cw,(ui.rows-3)*ui.ch};
}

void nc_panel_grip(int shown,int focused,int dragging) {
    if (!shown || dragging) ui.hot=0;
    if (ui.drag && !dragging) {
        SDL_CaptureMouse(false);
        SDL_SetCursor(SDL_GetDefaultCursor());
    }
    ui.grip=shown;
    ui.focused=focused;
    ui.drag=dragging;
}

/* A high-contrast, permanently visible thumb and the resize cursor make
   the whole track usable even between two keyboards or two canvases. */
static void nc_grip_draw(void) {
    if (!ui.grip || !nc_window_chrome) return;
    SDL_Rect box=nc_grip_track();
    int hot=ui.hot || ui.drag || ui.focused;
    unsigned accent=nc_pixel(hot?NC_YELLOW:NC_BRIGHT_CYAN);
    unsigned ink=nc_pixel(NC_BLACK),thumb=nc_pixel(hot?NC_WHITE:NC_YELLOW);
    int unit=SDL_max(1,ui.cw/8);
    int midx=box.x+box.w/2,midy=box.y+box.h/2;
    nc_fill(box.x,box.y,box.w,box.h,nc_pixel(NC_BLUE));
    if (ui.stacked) {
        nc_fill(box.x,midy-unit,box.w,2*unit,accent);
        nc_fill(midx-3*ui.cw,box.y+unit,6*ui.cw,box.h-2*unit,thumb);
        for (int i=1;i<=2;i++) for (int s=-1;s<=1;s+=2)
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
    if (!hot) return;
    /* This transient label sits next to the handle, never over its hit box. */
    char tip[80];
    int span=ui.stacked?ui.rows-5:ui.cols;
    int percent=ui.divider==span/2?50:(100*ui.divider+span/2)/span;
    if (ui.drag) snprintf(tip,sizeof tip," %d%% | %d%% ",percent,100-percent);
    else if (ui.focused) snprintf(tip,sizeof tip," %s  Enter 50/50 ",ui.stacked?"↑ ↓":"← →");
    else snprintf(tip,sizeof tip," Тяните · 2× 50/50 ");
    int chars=0;
    for (char *t=tip;*t;t+=nc_utf8(t)) ++chars;
    int width=chars*ui.cw;
    if (width>ui.cols*ui.cw) return;
    int x=midx-width/2,y=box.y+box.h+unit;
    if (!ui.stacked) {
        x=box.x+box.w+unit;
        if (x+width>ui.cols*ui.cw) x=box.x-unit-width;
        if (x<0) return;
        y=midy-ui.ch/2;
    }
    nc_fill(x,y,width,ui.ch,nc_pixel(NC_YELLOW));
    for (char *t=tip;*t;x+=ui.cw) {
        int count=nc_utf8(t);
        nc_draw(x,y,ui.cw,t,count,ink);
        t+=count;
    }
}

/* Test unadjusted pixel coordinates before wide glyphs, toolbars, canvas
   tools or text selection handle the event. Keep tracking outside the
   original strip and clamp at the window edge while captured. */
static int nc_grip_event(const SDL_Event *e,int *col,int *row) {
    int motion=e->type==SDL_EVENT_MOUSE_MOTION;
    int down=e->type==SDL_EVENT_MOUSE_BUTTON_DOWN;
    if (!ui.grip || (!motion && !down && e->type!=SDL_EVENT_MOUSE_BUTTON_UP)) return -1;
    if (!motion && e->button.button!=SDL_BUTTON_LEFT) return -1;
    int x=(int)((motion?e->motion.x:e->button.x)*ui.px/ui.logicalW);
    int y=(int)((motion?e->motion.y:e->button.y)*ui.py/ui.logicalH);
    SDL_Rect box=nc_grip_track();
    int inside=x>=box.x && x<box.x+box.w && y>=box.y && y<box.y+box.h;
    if (ui.drag) {
        *col=SDL_clamp(x/ui.cw,0,ui.cols-1);
        *row=SDL_clamp(y/ui.ch,0,ui.rows-1);
        if (!motion || !(e->motion.state&SDL_BUTTON_LMASK)) return 1212;
        if ((ui.stacked?*row-2:*col+1)==ui.divider) return 0;
        return 1211;
    }
    if (motion && !e->motion.state && !ui.press && ui.select!=1) {
        if (ui.hot!=inside) {
            ui.hot=inside;
            nc_repaint();
            if (!inside) SDL_SetCursor(SDL_GetDefaultCursor());
        }
        if (!inside) return -1;
        SDL_SetCursor(ui.stacked?ui.ns:ui.ew);
        return 0;
    }
    if (!inside || !down) return -1;
    ui.press=ui.select=ui.hot=0;
    if (e->button.clicks>=2) return 1213;
    SDL_SetCursor(ui.stacked?ui.ns:ui.ew);
    SDL_CaptureMouse(true);
    return 1210;
}
#endif
