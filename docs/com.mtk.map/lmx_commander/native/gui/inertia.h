#ifndef NC_INERTIA_H
#define NC_INERTIA_H

/* LMX decides whether a movement is a key, a drag, a tap or a scroll.
   Measure velocity in window pixels, before the moving canvas offset is
   applied. Keep the original canvas cell for the whole vertical gesture. */
typedef struct {
    SDL_FingerID finger;
    int tracking,stopping,released,axis,kind,slot,col,row;
    int x,y,previousItem;
    Uint64 start,sample,lastX,lastY,tick;
    double vx,vy,speed,carry;
} NcFling;
static NcFling fling;
#ifdef NC_SDL_TEST
static Uint64 nc_fling_clock;
#endif
static Uint64 nc_fling_now(void) {
#ifdef NC_SDL_TEST
    if (nc_fling_clock) return nc_fling_clock;
#endif
    return SDL_GetTicks();
}
static void nc_fling_stop(void) { fling=(NcFling){0}; }

/* A reader's existing scrollbar supplies its logical owner, including
   when the other pane has focus. A file pane has no scrollbar and uses
   the same column-aware wheel operation as a mouse. */
enum { NC_FLING_FILES=-1 };
static int nc_fling_owner(int col,int row,int *slot) {
    const NcFrame *f=ui.frame;
    if (!f || f->failed || col<0 || row<0 || col>=f->cols || row>=f->rows) return 0;
    for (int i=2;i>=0;i--) {
        const NcScrollTrack *t=f->scroll+i;
        if (!nc_page_enabled(f,i) || row<t->y || row>=t->y+t->h || col>=t->x) continue;
        if (i==2) {
            if (!nc_dialog_contains(f,col,row)) continue;
        } else {
            int found=0;
            for (int j=0;j<f->paneCount;j++) {
                const NcPaneRect *p=f->panes+j;
                if (col>=p->x && t->x<p->x+p->w && t->x>=p->x) found=1;
            }
            if (!found) continue;
        }
        *slot=i;
        return t->kind;
    }
    if (!f->dialog.w) for (int i=0;i<f->paneCount;i++) {
        const NcPaneRect *p=f->panes+i;
        if (p->files && col>=p->x && col<p->x+p->w &&
            row>=p->firstRow && row<p->y+p->h-1) {
            *slot=i;
            return NC_FLING_FILES;
        }
    }
    return 0;
}
static int nc_fling_card(void) {
    const NcFrame *f=ui.frame;
    const NcPaneRect *p=f->panes+fling.slot;
    for (unsigned i=0;i<f->itemCount;i++) {
        int x=f->items[i].pos%f->cols;
        if (x>=p->x && x<p->x+p->w) return f->items[i].number;
    }
    return 0;
}
static int nc_fling_vertical(int lines,int *x,int *y) {
    int slot=-1;
    if (nc_fling_owner(fling.col,fling.row,&slot)!=fling.kind || slot!=fling.slot) {
        nc_fling_stop();
        return 0;
    }
    if (fling.kind==NC_FLING_FILES) {
        int first=nc_fling_card();
        if (first && first==fling.previousItem) {
            nc_fling_stop();
            return 0;
        }
        fling.previousItem=first;
        *x=fling.col; *y=fling.row;
        return nc_wheel_key(-lines);
    }
    const NcScrollTrack *t=ui.frame->scroll+slot;
    int limit=t->count-t->visible;
    *x=slot;
    *y=(int)SDL_clamp((int64_t)t->top+lines,0,limit);
    int code=*y==t->top?0:t->kind;
    if (*y==0 || *y==limit) fling.speed=0;
    return code;
}

static void nc_fling_sample(int phase,int px,int py,Uint64 stamp) {
    Uint64 now=stamp/1000000;
#ifdef NC_SDL_TEST
    if (nc_fling_clock) now=nc_fling_clock;
#endif
    if (!now) now=nc_fling_now();
    if (phase==1) {
        int stopping=fling.speed!=0;
        int other=fling.tracking;
        nc_fling_stop();
        if (other || ui.contactX<0 || ui.contactY<0 || ui.cw<1 || ui.ch<1) return;
        fling.stopping=stopping;
        fling.tracking=1; fling.finger=ui.finger;
        fling.col=ui.contactX/ui.cw; fling.row=ui.contactY/ui.ch;
        fling.kind=nc_fling_owner(fling.col,fling.row,&fling.slot);
        fling.start=fling.sample=now;
        fling.x=px; fling.y=py;
        return;
    }
    if (!fling.tracking || ui.finger!=fling.finger || phase==4) {
        nc_fling_stop();
        return;
    }
    if (now>fling.sample && (px!=fling.x || py!=fling.y)) {
        Uint64 dt=now-fling.sample;
        /* Filter event jitter over about two frames. After a stationary
           hold, start a fresh estimate instead of replaying the flick. */
        double mix=fling.sample==fling.start || dt>70 ? 1.0 : dt/(dt+24.0);
        double rate=1000.0/(ui.ch*dt);
        fling.vx+=mix*((fling.x-px)*rate-fling.vx);
        fling.vy+=mix*((fling.y-py)*rate-fling.vy);
        if (fling.x!=px) fling.lastX=now;
        if (fling.y!=py) fling.lastY=now;
        fling.sample=now; fling.x=px; fling.y=py;
    }
    if (phase==3) {
        fling.tracking=0;
        fling.released=1;
        if (now<fling.start+12 || now>fling.lastX+70) fling.vx=0;
        if (now<fling.start+12 || now>fling.lastY+70) fling.vy=0;
    }
}

/* Start on the next event-loop pass, after gesture.step has classified
   the release (including the last move coalesced into a finger-up). */
static void nc_fling_wait(int *wait) {
    Uint64 now=nc_fling_now();
    if (fling.released) {
        fling.released=fling.stopping=0;
        double v=fling.axis==1?fling.vx:fling.axis==2 && fling.kind?fling.vy:0;
        if (fling.axis==1 && ((v<0 && !ui.view.scroll) ||
            (v>0 && ui.view.scroll==nc_view_limit()))) v=0;
        if (v<=-6 || v>=6) {
            fling.speed=SDL_clamp(v,-75.0,75.0);
            fling.tick=now;
        }
    }
    if (fling.speed) {
        int delay=now>=fling.tick+16?0:(int)(fling.tick+16-now);
        if (*wait<0 || delay<*wait) *wait=delay;
    }
}
static int nc_fling_tick(int *x,int *y) {
    if (!fling.speed) return 0;
    Uint64 now=nc_fling_now();
    if (now<fling.tick+16) return 0;
    /* Constant deceleration in text rows per second squared, independent
       of display density. Don't jump to catch up after a suspended app. */
    if (now-fling.tick>160) { nc_fling_stop(); return 0; }
    double dt=(now-fling.tick)/1000.0, v=fling.speed;
    fling.tick=now;
    double sign=v<0?-1:1;
    dt=SDL_min(dt,sign*v/80.0);
    fling.carry+=(v-sign*40.0*dt)*dt;
    fling.speed=v-sign*80.0*dt;
    if (sign*fling.speed<1.0) fling.speed=0;
    if (fling.axis==1) {
        int pixels=(int)(fling.carry*ui.ch);
        fling.carry-=(double)pixels/ui.ch;
        nc_view_scroll(ui.view.scroll+pixels,0);
        if (!ui.view.scroll || ui.view.scroll==nc_view_limit()) fling.speed=0;
        return 0;
    }
    int lines=(int)fling.carry;
    if (fling.kind==NC_FLING_FILES) lines=lines>=3?3:lines<=-3?-3:0;
    if (!lines) return 0;
    fling.carry-=lines;
    return nc_fling_vertical(lines,x,y);
}
#endif
