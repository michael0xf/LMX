#ifndef NC_DISPLAY_SIZE_H
#define NC_DISPLAY_SIZE_H

/* Query on geometry changes. A cached primary display would give the wrong
   width after moving a window, rotating a tablet or changing the UI scale. */
static int nc_mm_from_dpi(int pixels,double dpi) {
    if (!(dpi>=30 && dpi<=1600)) return 0;
    return (int)(pixels*25.4/dpi+0.5);
}

#if !defined(SDL_PLATFORM_ANDROID)
/* A resizable host exchanges its client axes, constrained by the current
   monitor. Remember the unscaled pair so a return trip does not shrink it. */
int nc_gui_orient(void) {
    int portrait=ui.view.width>=ui.view.height;
    int w,h;
    if (!SDL_GetWindowSize(ui.window,&w,&h) || w<1 || h<1) return 0;
    if (SDL_GetWindowFlags(ui.window)&SDL_WINDOW_MAXIMIZED) SDL_RestoreWindow(ui.window);
    int turnW=h,turnH=w;
    int restore=w==ui.lastW && h==ui.lastH && (ui.backH>ui.backW)==portrait;
    if (restore) {
        turnW=ui.backW;
        turnH=ui.backH;
    } else if (w==h) turnW=3*w/4;
    SDL_Rect bounds;
    if (!restore && SDL_GetDisplayUsableBounds(SDL_GetDisplayForWindow(ui.window),&bounds)) {
        if (turnW>bounds.w) { turnH=turnH*bounds.w/turnW; turnW=bounds.w; }
        if (turnH>bounds.h) { turnW=turnW*bounds.h/turnH; turnH=bounds.h; }
    }
    if (!SDL_SetWindowSize(ui.window,turnW,turnH)) return 0;
    ui.backW=w; ui.backH=h;
    ui.lastW=turnW; ui.lastH=turnH;
    return 1;
}
#endif

#if defined(SDL_PLATFORM_ANDROID)
#include <jni.h>
int nc_gui_orient(void) {
    int portrait=ui.view.width>=ui.view.height;
    JNIEnv *env=(JNIEnv *)SDL_GetAndroidJNIEnv();
    if (!env || (*env)->ExceptionCheck(env)) return 0;
    jobject activity=(jobject)SDL_GetAndroidActivity();
    jclass cls=activity?(*env)->GetObjectClass(env,activity):NULL;
    jmethodID set=cls?(*env)->GetMethodID(env,cls,"lmxSetPortrait","(Z)V"):NULL;
    if (set) (*env)->CallVoidMethod(env,activity,set,portrait?JNI_TRUE:JNI_FALSE);
    int ok=set && !(*env)->ExceptionCheck(env);
    if ((*env)->ExceptionCheck(env)) (*env)->ExceptionClear(env);
    if (cls) (*env)->DeleteLocalRef(env,cls);
    if (activity) (*env)->DeleteLocalRef(env,activity);
    return ok;
}
static float nc_android_xdpi(void) {
    JNIEnv *env=(JNIEnv *)SDL_GetAndroidJNIEnv();
    if (!env || (*env)->ExceptionCheck(env)) return 0;
    jobject activity=(jobject)SDL_GetAndroidActivity();
    jclass cls=activity?(*env)->GetObjectClass(env,activity):NULL;
    jmethodID method=cls?(*env)->GetMethodID(env,cls,"lmxHorizontalDpi","()F"):NULL;
    float dpi=method?(*env)->CallFloatMethod(env,activity,method):0;
    if ((*env)->ExceptionCheck(env)) {
        (*env)->ExceptionClear(env);
        dpi=0;
    }
    if (cls) (*env)->DeleteLocalRef(env,cls);
    if (activity) (*env)->DeleteLocalRef(env,activity);
    return dpi;
}
#elif defined(SDL_PLATFORM_WIN32) && !defined(__TINYC__)
static double nc_monitor_mm(const SDL_Rect *b) {
    /* SDL loads Shcore on supported Windows versions. MDT_RAW_DPI (2)
       gives the panel density independent of the user's desktop scaling. */
    HMODULE lib=GetModuleHandleW(L"shcore.dll");
    typedef HRESULT (WINAPI *DpiFn)(HMONITOR,int,UINT *,UINT *);
    DpiFn dpi=lib?(DpiFn)(void *)GetProcAddress(lib,"GetDpiForMonitor"):NULL;
    POINT center={b->x+b->w/2,b->y+b->h/2};
    HMONITOR monitor=MonitorFromPoint(center,MONITOR_DEFAULTTONULL);
    UINT x,y;
    if (monitor && dpi && SUCCEEDED(dpi(monitor,2,&x,&y)) && x)
        return b->w*25.4/x;
    return 0;
}
#elif defined(SDL_PLATFORM_MACOS) && defined(__clang__)
#include <CoreGraphics/CoreGraphics.h>
static double nc_monitor_mm(const SDL_Rect *b) {
    CGDirectDisplayID id;
    uint32_t count=0;
    CGPoint center=CGPointMake(b->x+b->w/2,b->y+b->h/2);
    if (CGGetDisplaysWithPoint(center,1,&id,&count)!=kCGErrorSuccess || !count) return 0;
    CGSize size=CGDisplayScreenSize(id);
    return (b->w>b->h)==(size.width>size.height)?size.width:size.height;
}
#elif defined(SDL_PLATFORM_LINUX)
/* Use RandR 1.5 only when available on SDL's existing X11 connection.
   Match the actual monitor, since the X11 root may span several screens. */
static double nc_monitor_mm(const SDL_Rect *b) {
    if (strcmp(SDL_GetCurrentVideoDriver(),"x11")) return 0;
    void *display=SDL_GetPointerProperty(SDL_GetWindowProperties(ui.window),
                                         SDL_PROP_WINDOW_X11_DISPLAY_POINTER,NULL);
    if (!display) return 0;
    SDL_SharedObject *lib=SDL_LoadObject("libXrandr.so.2");
    if (!lib) return 0;
    /* XRRMonitorInfo ABI. No extra headers or link-time dependency. */
    typedef struct {
        unsigned long name;
        int primary,automatic,noutput,x,y,width,height,mwidth,mheight;
        unsigned long *outputs;
    } Monitor;
#define NC_RR(name,ret,args) ret (*name) args=(ret (*) args)SDL_LoadFunction(lib,#name)
    NC_RR(XDefaultRootWindow,unsigned long,(void *));
    NC_RR(XRRQueryVersion,int,(void *,int *,int *));
    NC_RR(XRRGetMonitors,Monitor *,(void *,unsigned long,int,int *));
    NC_RR(XRRFreeMonitors,void,(Monitor *));
#undef NC_RR
    int major,minor,n=0,mm=0;
    if (XDefaultRootWindow && XRRQueryVersion && XRRGetMonitors && XRRFreeMonitors &&
        XRRQueryVersion(display,&major,&minor) && (major>1 || (major==1 && minor>=5))) {
        Monitor *list=XRRGetMonitors(display,XDefaultRootWindow(display),1,&n);
        for (int i=0;list && i<n;i++) {
            const Monitor *m=list+i;
            if (b->x==m->x && b->y==m->y && b->w==m->width && b->h==m->height) {
                mm=(b->w>b->h)==(m->mwidth>m->mheight)?m->mwidth:m->mheight;
                break;
            }
        }
        if (list) XRRFreeMonitors(list);
    }
    SDL_UnloadObject(lib);
    return mm;
}
#else
static double nc_monitor_mm(const SDL_Rect *b) { (void)b; return 0; }
#endif
#endif
