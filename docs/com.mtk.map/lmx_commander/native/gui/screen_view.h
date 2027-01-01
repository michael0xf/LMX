#ifndef NC_SCREEN_VIEW_H
#define NC_SCREEN_VIEW_H

/* The SDL window is a viewport over one Commander canvas.
   Only this boundary deals with SDL points or the horizontal offset.
   Layout, pointer capture and damage rectangles use canvas pixels. */
static void nc_blit_window(SDL_Surface *dest,const SDL_Rect *rects,int count);
void nc_gui_columns(int columns) {
#ifdef NC_SDL_TEST
    const char *test=getenv("LMX_SDL_COLS");
    if (test && *test) columns=atoi(test);
#endif
    ui.view.columns=columns>=32 && columns<=512?columns:80;
}
static int nc_view_limit(void) {
    return SDL_max(0,ui.px-ui.view.width);
}
static int nc_view_origin(void) {
    return ui.view.left-ui.view.scroll;
}
static float nc_window_x(float x) {
    return (x+nc_view_origin())*ui.logicalW/ui.view.width;
}
static float nc_window_y(float y) {
    return y*ui.logicalH/ui.view.height;
}
#ifdef SDL_PLATFORM_ANDROID
#include <jni.h>
#endif
static int nc_display_filled(void) {
#ifdef NC_SDL_TEST
    const char *mode=getenv("LMX_SDL_FULLSCREEN");
    if (mode) return !strcmp(mode,"1");
#endif
    return !!(SDL_GetWindowFlags(ui.window)&(SDL_WINDOW_FULLSCREEN|SDL_WINDOW_MAXIMIZED));
}
static int nc_fullscreen_touch(void) {
#ifdef NC_SDL_TEST
    const char *mode=getenv("LMX_SDL_FULLSCREEN");
    if (mode) {
        const char *touch=getenv("LMX_SDL_TOUCH");
        return !strcmp(mode,"1") && (!touch || !strcmp(touch,"1"));
    }
#endif
    if (!(SDL_GetWindowFlags(ui.window)&SDL_WINDOW_FULLSCREEN)) return 0;
#ifdef SDL_PLATFORM_ANDROID
    /* SDL may also register virtual input devices as direct touch. */
    JNIEnv *env=(JNIEnv *)SDL_GetAndroidJNIEnv();
    if (!env || (*env)->ExceptionCheck(env)) return 0;
    jobject activity=(jobject)SDL_GetAndroidActivity();
    jclass cls=activity?(*env)->GetObjectClass(env,activity):NULL;
    jmethodID method=cls?(*env)->GetMethodID(env,cls,"lmxHasTouchscreen","()Z"):NULL;
    int direct=method && (*env)->CallBooleanMethod(env,activity,method);
    if ((*env)->ExceptionCheck(env)) {
        (*env)->ExceptionClear(env);
        direct=0;
    }
    if (cls) (*env)->DeleteLocalRef(env,cls);
    if (activity) (*env)->DeleteLocalRef(env,activity);
#else
    int count=0,direct=0;
    SDL_TouchID *devices=SDL_GetTouchDevices(&count);
    for (int i=0;devices && i<count;i++) {
        if (devices[i]!=SDL_MOUSE_TOUCHID && SDL_GetTouchDeviceType(devices[i])==SDL_TOUCH_DEVICE_DIRECT) {
            direct=1;
            break;
        }
    }
    SDL_free(devices);
#endif
    return direct;
}
static struct { int from,to,active,last,keyboard; Uint64 start; } glide;
static int nc_size(void) {
    int w,h,lw,lh;
    if (!SDL_GetWindowSize(ui.window,&lw,&lh) || !SDL_GetWindowSizeInPixels(ui.window,&w,&h) ||
        w<=0 || h<=0 || w>33554432/h || lw<=0 || lh<=0 || ui.cw<1 || ui.ch<1) return 0;
    if (!ui.view.columns) nc_gui_columns(80);
    /* ui.ch and ui.cw are measured at the chosen line height. A filled
       display uses every full column. Only extend a narrow screen. */
    int filled=nc_display_filled();
    int columns=filled?SDL_max(80,w/ui.cw):ui.view.columns;
    int cap=(int)((int64_t)w*19/10);
    columns=SDL_min(columns,cap/ui.cw);
    if (columns<1) return 0;
    int width=columns*ui.cw;
    if (filled && width<w) width=w;
    int bar=width>w && !nc_fullscreen_touch()?SDL_min(h/3,SDL_max(10,ui.ch*7/10)):0;
    int height=h-bar;
    if (height<1 || width>33554432/height) return 0;
    int oldLimit=nc_view_limit();
    if (width!=ui.px || height!=ui.py) {
        SDL_Surface *next=SDL_CreateSurface(width,height,SDL_PIXELFORMAT_ARGB8888);
        if (!next) return 0;
        if (ui.canvas) SDL_DestroySurface(ui.canvas);
        ui.canvas=next; ui.px=width; ui.py=height;
        ui.canvas_fresh=1;
    }
    ui.logicalW=lw; ui.logicalH=lh;
    ui.view.width=w; ui.view.height=h; ui.view.bar=bar;
    ui.view.left=SDL_max(0,(w-width)/2);
    int limit=nc_view_limit();
    ui.view.scroll=oldLimit && ui.view.scroll==oldLimit?limit:SDL_min(ui.view.scroll,limit);
    ui.view.drag=0;
    ui.cols=columns;
    glide.active=0;
    glide.last=-1;
    ui.rows=SDL_max(1,height/ui.ch);
    ui.press=ui.select=0;
    ui.window_dirty=1;
    return 1;
}

/* One mapping in both directions for the screen and reading pages.
   Products use 64 bits so even a large document reaches both endpoints. */
typedef struct { int size,at,travel,limit; } NcThumb;
static NcThumb nc_view_thumb(int span,int minimum,int visible,int total,int top) {
    int size=SDL_min(span,SDL_max(minimum,(int)((int64_t)span*visible/total)));
    int limit=total-visible,travel=span-size;
    int at=limit>0?(int)(((int64_t)top*travel+limit/2)/limit):0;
    return (NcThumb){size,at,travel,limit};
}
static int nc_thumb_seek(NcThumb thumb,int px,int current) {
    int d=SDL_clamp(px-ui.view.grab,0,thumb.travel);
    if (px<ui.view.grab) return 0;
    if (px-ui.view.grab>thumb.travel) return thumb.limit;
    if (d==thumb.at) return current;
    return thumb.travel?(int)(((int64_t)d*thumb.limit+thumb.travel/2)/thumb.travel):current;
}
static NcThumb nc_page_thumb(const NcScrollTrack *t) {
    return nc_view_thumb(t->h*ui.ch,ui.ch,t->visible,t->count,t->top);
}
static int nc_page_enabled(const NcFrame *f,int i) {
    return f && !f->failed && f->scroll[i].h && (!f->dialog.w || i==2);
}
static void nc_fill(int x,int y,int width,int height,unsigned pixel);
static void nc_view_pages(const NcFrame *f) {
    for (int i=0;i<3;i++) {
        if (!nc_page_enabled(f,i)) continue;
        const NcScrollTrack *t=f->scroll+i;
        NcThumb thumb=nc_page_thumb(t);
        int x=t->x*ui.cw,y=t->y*ui.ch;
        int edge=SDL_max(1,ui.cw/6),width=SDL_max(1,ui.cw-2*edge);
        nc_fill(x+edge,y,width,t->h*ui.ch,0xff003664);
        nc_fill(x+edge,y+thumb.at,width,thumb.size,0xff00aaaa);
        nc_fill(x+edge,y+thumb.at,edge,thumb.size,0xff55ffff);
    }
}
static void nc_view_draw(SDL_Surface *surface) {
    if (!ui.view.bar) return;
    NcThumb t=nc_view_thumb(ui.view.width,2*ui.view.bar,ui.view.width,ui.px,ui.view.scroll);
    SDL_Rect track={0,ui.py,ui.view.width,ui.view.bar},thumb={t.at,ui.py,t.size,ui.view.bar};
    Uint32 rail=SDL_MapSurfaceRGB(surface,0,54,100);
    Uint32 bright=SDL_MapSurfaceRGB(surface,85,255,255);
    Uint32 cyan=SDL_MapSurfaceRGB(surface,0,170,170);
    SDL_FillSurfaceRect(surface,&track,rail);
    SDL_FillSurfaceRect(surface,&thumb,ui.view.drag && !ui.view.vertical?bright:cyan);
    int u=SDL_max(1,thumb.h/10);
    SDL_Rect top={thumb.x,thumb.y,thumb.w,u};
    SDL_FillSurfaceRect(surface,&top,bright);
    for (int i=-1;i<=1;i++) {
        SDL_Rect notch={thumb.x+thumb.w/2+3*i*u,thumb.y+thumb.h/4,u,thumb.h/2};
        SDL_FillSurfaceRect(surface,&notch,rail);
    }
}
static void nc_view_move(int position,int refresh) {
    int next=SDL_clamp(position,0,nc_view_limit());
    if (next==ui.view.scroll && !refresh) return;
    ui.view.scroll=next;
    ui.feedback=(SDL_Rect){0};
    SDL_Surface *dest=SDL_GetWindowSurface(ui.window);
    if (!dest || dest!=ui.window_surface || ui.canvas_fresh) ui.window_dirty=1;
    else nc_blit_window(dest,NULL,0);
}

static void nc_view_scroll(int position,int refresh) {
    glide.active=0;
    nc_view_move(position,refresh);
}

/* Mouse and touch use the same thumb, with capture across the track edges.
   A press outside the thumb jumps to that part of the screen. */
static int nc_view_drag(int phase,int x,int y,int device,SDL_FingerID id,int *slot,int *position) {
    const NcFrame *f=ui.frame;
    if (!ui.view.drag) {
        if (phase!=1) return 0;
        ui.view.vertical=0;
        if (!ui.view.bar || y<ui.py) {
            int col=x-nc_view_origin();
            for (int i=2;i>=0;i--) {
                if (!nc_page_enabled(f,i)) continue;
                const NcScrollTrack *t=f->scroll+i;
                if (col>=t->x*ui.cw && col<(t->x+1)*ui.cw &&
                    y>=t->y*ui.ch && y<(t->y+t->h)*ui.ch) {
                    ui.view.vertical=i+1;
                    break;
                }
            }
            if (!ui.view.vertical) return 0;
        }
        ui.view.drag=device;
        ui.view.finger=id;
        ui.press=0;
        if (ui.view.vertical) ui.select=0;
    } else if (ui.view.drag!=device || (device==2 && ui.view.finger!=id)) return 1;
    int page=ui.view.vertical-1;
    if (phase>=3) ui.view.drag=0;
    if (page>=0 && !nc_page_enabled(f,page)) {
        ui.view.drag=0;
        return 1;
    }
    const NcScrollTrack *t=page<0?NULL:f->scroll+page;
    NcThumb thumb=t?nc_page_thumb(t):
        nc_view_thumb(ui.view.width,2*ui.view.bar,ui.view.width,ui.px,ui.view.scroll);
    int px=t?y-t->y*ui.ch:x;
    if (phase==1) ui.view.grab=px>=thumb.at && px<thumb.at+thumb.size?px-thumb.at:thumb.size/2;
    int current=t?t->top:ui.view.scroll;
    int to=phase==4?current:nc_thumb_seek(thumb,px,current);
    if (t) {
        if (to==current) return 1;
        *slot=page; *position=to;
        return t->kind;
    }
    nc_view_scroll(to,phase!=2);
    return 1;
}

/* Convert native mouse positions exactly once. Synthetic taps from the
   gesture recogniser already refer to the canvas and go straight to dispatch. */
static int nc_view_mouse(SDL_Event *e,int *slot,int *position) {
    float *x,*y;
    int phase=0;
    switch (e->type) {
        case SDL_EVENT_MOUSE_WHEEL:
            x=&e->wheel.mouse_x; y=&e->wheel.mouse_y;
            break;
        case SDL_EVENT_MOUSE_MOTION:
            x=&e->motion.x; y=&e->motion.y;
            phase=2;
            break;
        case SDL_EVENT_MOUSE_BUTTON_DOWN:
        case SDL_EVENT_MOUSE_BUTTON_UP:
            x=&e->button.x; y=&e->button.y;
            if (e->button.button==SDL_BUTTON_LEFT) phase=e->type==SDL_EVENT_MOUSE_BUTTON_DOWN?1:3;
            break;
        default: return 0;
    }
    *x=*x*ui.view.width/ui.logicalW;
    *y=*y*ui.view.height/ui.logicalH;
    if (phase) {
        int captured=nc_view_drag(phase,(int)*x,(int)*y,1,0,slot,position);
        if (captured) return captured;
    }
    if (e->type==SDL_EVENT_MOUSE_WHEEL && nc_view_limit() && !(SDL_GetModState()&SDL_KMOD_CTRL)) {
        float dx=e->wheel.x,dy=e->wheel.y;
        int horizontal=(SDL_GetModState()&SDL_KMOD_SHIFT) || *y>=ui.py;
        if ((dx && (dx<0?-dx:dx)>=(dy<0?-dy:dy)) || horizontal) {
            float amount=dx?dx:-dy;
            if (e->wheel.direction==SDL_MOUSEWHEEL_FLIPPED) amount=-amount;
            nc_view_scroll(ui.view.scroll+(int)(amount*ui.cw*4),0);
            return 1;
        }
    }
    *x-=nc_view_origin();
    return 0;
}
#endif
