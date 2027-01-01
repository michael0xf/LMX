/* C ABI for the L2 device. The same C99 source is built with Commander
   on all three platforms. SDL and the font backend are separate libraries. */
#define SDL_MAIN_HANDLED
#include <SDL3/SDL.h>
#include <SDL3/SDL_main.h>
#include <locale.h>
#include <signal.h>
#include "../port_frame.h"
#include "../port_busy.h"
#include "../port_wheel.h"
#include "../port_keyboard.h"
#include "font.h"

/* Slots 0 and 1 mean no target and the workspace. Each page, including
   an overlay, may then place its own keyboard, calculator, two Math
   dividers and a pair of file views. Only visible slots accept input. */
enum { NC_OUTER=1, NC_SPLITS=5, NC_TRACKS=2+3*NC_SPLITS };
typedef struct {
    SDL_Rect box;
    int visible,stacked,flipped,origin,span,first,low,high,share;
} NcGrip;

typedef struct {
    SDL_Window *window;
    SDL_Surface *canvas,*window_surface;
    void *font;
    int requested,initial,height,details,cw,ch,px,py,cols,rows,logicalW,logicalH;
    int backW,backH,lastW,lastH;
    struct {
        int width,height,columns,left,scroll,bar,drag,grab,vertical;
        SDL_FingerID finger;
    } view;
    const NcFrame *frame;
    char *input,*editing;
    int offset,editStart,editLength,terminalSelection;
    int keyboard,restoreKeyboard;
    int select,anchor,extent,editor,press;
    int firstCol,lastCol,firstRow,lastRow;
    int divider,reclaimed,stacked,panels,grip,focused,drag,hot;
    NcGrip tracks[NC_TRACKS];
    int held,savedShare;
    SDL_FingerID finger;
    int contact,contactX,contactY;
    SDL_Rect feedback;
    int busy; /* zero when hidden, otherwise the requested phase + 1 */
    int exiting;
    SDL_Cursor *pointer,*ibeam,*ew,*ns;
    SDL_Rect clip;
    int clip_on,window_dirty,canvas_fresh;
} NcGui;
static NcGui ui;
static int nc_visible(int x,int y,int w,int h) {
    if (!ui.clip_on) return 1;
    if (w<=0 || h<=0) return 0;
    return x<ui.clip.x+ui.clip.w && ui.clip.x<x+w &&
           y<ui.clip.y+ui.clip.h && ui.clip.y<y+h;
}
static void nc_clip_span(int *x,int *y,int *w,int *h) {
    int x1,y1;
    if (!ui.clip_on) return;
    x1=*x+*w; y1=*y+*h;
    if (*x<ui.clip.x) *x=ui.clip.x;
    if (*y<ui.clip.y) *y=ui.clip.y;
    if (x1>ui.clip.x+ui.clip.w) x1=ui.clip.x+ui.clip.w;
    if (y1>ui.clip.y+ui.clip.h) y1=ui.clip.y+ui.clip.h;
    *w=x1-*x; *h=y1-*y;
}
#include "picture.h"

/* The panel names positions on a US keyboard, not characters to search
   for in the current keymap (the A position on AZERTY produces Q). */
static SDL_Scancode nc_key_position(int ascii) {
    if (ascii>='a' && ascii<='z') return (SDL_Scancode)(SDL_SCANCODE_A+ascii-'a');
    if (ascii>='1' && ascii<='9') return (SDL_Scancode)(SDL_SCANCODE_1+ascii-'1');
    switch (ascii) {
    case '0': return SDL_SCANCODE_0;
    case ' ': return SDL_SCANCODE_SPACE;
    case '`': return SDL_SCANCODE_GRAVE;
    case '-': return SDL_SCANCODE_MINUS;
    case '=': return SDL_SCANCODE_EQUALS;
    case '[': return SDL_SCANCODE_LEFTBRACKET;
    case ']': return SDL_SCANCODE_RIGHTBRACKET;
    case '\\': return SDL_SCANCODE_BACKSLASH;
    case ';': return SDL_SCANCODE_SEMICOLON;
    case '\'': return SDL_SCANCODE_APOSTROPHE;
    case ',': return SDL_SCANCODE_COMMA;
    case '.': return SDL_SCANCODE_PERIOD;
    case '/': return SDL_SCANCODE_SLASH;
    default: return SDL_SCANCODE_UNKNOWN;
    }
}
#include "key_maps.h"
static int nc_block_screen_keyboard(void) {
#ifdef SDL_PLATFORM_ANDROID
    /* Commander has its own Klava. Keep the Android IME closed for the
       whole run, including when a hardware keyboard is attached. */
    return SDL_SetHintWithPriority(SDL_HINT_ENABLE_SCREEN_KEYBOARD,"0",SDL_HINT_OVERRIDE);
#else
    return 1;
#endif
}
static int nc_start_input(void) {
    if (!nc_block_screen_keyboard()) return 0;
    return SDL_StartTextInput(ui.window);
}
static void nc_hide_keyboard(void) {
    if (!ui.window || !SDL_ScreenKeyboardShown(ui.window)) return;
    /* SDL hides the IME only while auto-show is enabled. Keep text input
       alive afterwards so a hardware keyboard still types. */
    SDL_SetHintWithPriority(SDL_HINT_ENABLE_SCREEN_KEYBOARD,"1",SDL_HINT_OVERRIDE);
    int stopped=SDL_TextInputActive(ui.window)?SDL_StopTextInput(ui.window):1;
    nc_block_screen_keyboard();
    if (stopped) {
        ui.restoreKeyboard=1;
        free(ui.editing); ui.editing=NULL;
        SDL_StartTextInput(ui.window);
    }
#ifndef SDL_PLATFORM_ANDROID
    SDL_ResetHint(SDL_HINT_ENABLE_SCREEN_KEYBOARD);
#endif
}
void nc_keyboard_active(int on) {
    if (!ui.window || ui.keyboard==!!on) return;
    ui.keyboard=!!on;
    nc_key_invalidate();
    nc_hide_keyboard();
    if (!on && ui.restoreKeyboard) {
        nc_start_input();
        ui.restoreKeyboard=0;
    }
}

#ifdef NC_SDL_TEST
/* The dummy display has no DPI setting. Exercise the real font picker
   and draw a full-resolution canvas for high-density screenshots. */
static int nc_test_density(void) {
    const char *high=getenv("LMX_SDL_HIDPI");
    return high && !strcmp(high,"1") && !strcmp(SDL_GetCurrentVideoDriver(),"dummy") ? 2 : 1;
}
#endif
void nc_gui_details(int height) {
    ui.details=SDL_clamp(height,4,48);
}
int nc_gui_pixels(int height) {
    if (!height) height=ui.requested;
    float scale=SDL_GetWindowDisplayScale(ui.window);
    if (!(scale>0 && scale<=8)) scale=1;
#ifdef NC_SDL_TEST
    scale*=nc_test_density();
#endif
    return SDL_max(1,(int)(height*scale+.5f));
}
#include "screen_view.h"
static void nc_close_labels(void);
static void nc_close_small_faces(void);
int nc_gui_use_font(void *face,int w,int h) {
    int oldw=ui.cw,oldh=ui.ch;
    ui.cw=w; ui.ch=h;
    if (w<1 || h<1 || w>1024 || h>1024 || !nc_size()) {
        ui.cw=oldw; ui.ch=oldh;
        nc_font_close(face);
        fprintf(stderr,"LMX Commander: invalid window or font size (%d x %d)\n",w,h);
        return 0;
    }
    nc_close_labels();
    nc_close_small_faces();
    if (ui.font) nc_font_close(ui.font);
    ui.font=face; ui.height=ui.requested;
    ui.canvas_fresh=ui.window_dirty=1;
    return 1;
}
int nc_gui_geometry(int *w,int *h,int *px,int *py) {
    *w=ui.cols; *h=ui.rows; *px=ui.px; *py=ui.py;
    return 1;
}
#include "display_size.h"
int nc_gui_width_mm(void) {
    if (!ui.window || ui.px<=0 || ui.logicalW<=0) return 0;
#ifdef SDL_PLATFORM_ANDROID
    return nc_mm_from_dpi(ui.px,nc_android_xdpi());
#else
    const char *driver=SDL_GetCurrentVideoDriver();
    if (!driver || !strcmp(driver,"dummy") || !strcmp(driver,"offscreen")) return 0;
    SDL_Rect bounds;
    SDL_DisplayID id=SDL_GetDisplayForWindow(ui.window);
    if (id && SDL_GetDisplayBounds(id,&bounds) && bounds.w>0 && bounds.h>0) {
        /* Window and monitor bounds use the same units, including Retina points. */
        double mm=nc_monitor_mm(&bounds);
        if (mm>=10 && mm<=10000) return (int)(mm*ui.logicalW/bounds.w*ui.px/ui.view.width+0.5);
    }
    /* No physical dimensions. Approximate a desktop inch by 96 scaled pixels. */
    return nc_mm_from_dpi(ui.px,96.0*SDL_GetWindowDisplayScale(ui.window));
#endif
}
void nc_math_close(void);
static void nc_icons_close(void);
static void nc_damage_close(void);
void nc_gui_close(void) {
    nc_math_close();
    nc_paint_end();
    SDL_assert(!nc_gui_loading());
    nc_picture_close();
    nc_icons_close();
    nc_damage_close();
    if (ui.window) SDL_StopTextInput(ui.window);
    nc_close_labels();
    nc_close_small_faces();
    if (ui.font) nc_font_close(ui.font);
    if (ui.canvas) SDL_DestroySurface(ui.canvas);
    if (ui.ew) SDL_DestroyCursor(ui.ew);
    if (ui.ns) SDL_DestroyCursor(ui.ns);
    if (ui.pointer) SDL_DestroyCursor(ui.pointer);
    if (ui.ibeam) SDL_DestroyCursor(ui.ibeam);
    if (ui.window) SDL_DestroyWindow(ui.window);
    free(ui.editing); free(ui.input);
    SDL_Quit();
    memset(&ui,0,sizeof ui);
}
int nc_gui_open(int height) {
#ifndef _WIN32
    if (!setlocale(LC_CTYPE,"") || MB_CUR_MAX<4) setlocale(LC_CTYPE,"C.UTF-8");
#ifdef __APPLE__
    if (MB_CUR_MAX<4) setlocale(LC_CTYPE,"UTF-8");
#endif
    signal(SIGPIPE,SIG_IGN);
#endif
#ifdef NC_SDL_TEST
    /* Coordinate fixtures can request either of the two reference grids. */
    const char *test_height=getenv("LMX_SDL_TEST_FONT");
    if (test_height && !strcmp(test_height,"20")) height=20;
    if (test_height && !strcmp(test_height,"16")) height=16;
#endif
    ui.requested=ui.initial=height>=8 && height<=48?height:20;
    SDL_SetMainReady();
    /* Touch is a first-class pointer on phones and on desktop touch screens.
       Finger events are translated below; do not also synthesize a second mouse. */
    SDL_SetHint(SDL_HINT_TOUCH_MOUSE_EVENTS,"0");
    nc_block_screen_keyboard();
#ifdef SDL_PLATFORM_ANDROID
    /* SDL also chooses an orientation on window creation. A fixed hint
       keeps the manifest's initial axis even with auto-rotate enabled. */
    SDL_SetHintWithPriority(SDL_HINT_ORIENTATIONS,"Portrait",SDL_HINT_OVERRIDE);
#endif
#ifdef LMX_BUNDLED_MUSL
    /* Use the supplied X11 software path on desktops with XWayland.
       An explicit driver always wins, including the SDL test driver. */
    const char *display=getenv("DISPLAY");
    if (display && *display && !getenv("SDL_VIDEO_DRIVER") && !getenv("SDL_VIDEODRIVER"))
        SDL_SetHintWithPriority(SDL_HINT_VIDEO_DRIVER,"x11",SDL_HINT_DEFAULT);
#endif
    int video=SDL_Init(SDL_INIT_VIDEO);
    if (video) {
#if defined(__linux__) && !defined(NC_SDL_TEST)
        const char *driver=SDL_GetCurrentVideoDriver();
        if (driver && (!strcmp(driver,"dummy") || !strcmp(driver,"offscreen")))
            fprintf(stderr,"LMX Commander: SDL driver '%s' has no visible window. Unset SDL_VIDEO_DRIVER and SDL_VIDEODRIVER to use your desktop.\n",driver);
#endif
        /* A window is measured in pixels on Windows and X11: without the display's content scale it opens
           half as large on a 200 % screen. On macOS the scale is 1 here. It never exceeds the usable area. */
        SDL_DisplayID display=SDL_GetPrimaryDisplay();
        float scale=SDL_GetDisplayContentScale(display);
        SDL_Rect usable;
        if (!(scale>=1)) scale=1;
        int width=(int)(1152*scale),height_px=(int)(720*scale);
        if (SDL_GetDisplayUsableBounds(display,&usable)) {
            if (width>usable.w) width=usable.w;
            if (height_px>usable.h) height_px=usable.h;
        }
#ifdef NC_SDL_TEST
        width*=nc_test_density();
        height_px*=nc_test_density();
#endif
        ui.window=SDL_CreateWindow("LMX Commander",width,height_px,
#ifdef SDL_PLATFORM_ANDROID
            SDL_WINDOW_FULLSCREEN|SDL_WINDOW_HIGH_PIXEL_DENSITY);
#else
            SDL_WINDOW_RESIZABLE|SDL_WINDOW_HIGH_PIXEL_DENSITY);
#endif
        if (ui.window && SDL_GetWindowSurface(ui.window) && nc_start_input()) {
            ui.ew=SDL_CreateSystemCursor(SDL_SYSTEM_CURSOR_EW_RESIZE);
            ui.ns=SDL_CreateSystemCursor(SDL_SYSTEM_CURSOR_NS_RESIZE);
            ui.pointer=SDL_CreateSystemCursor(SDL_SYSTEM_CURSOR_POINTER);
            ui.ibeam=SDL_CreateSystemCursor(SDL_SYSTEM_CURSOR_TEXT);
            return 1;
        }
    }
    fprintf(stderr,"SDL3: %s\n",SDL_GetError());
#ifdef __linux__
    if (!video) fputs("LMX Commander: open a graphical session or run ./terminal/lmx from the package directory.\n",stderr);
#endif
    nc_gui_close();
    return 0;
}
static unsigned nc_pixel(unsigned c) {
    static const unsigned ega[]={0,0xaa0000,0x00aa00,0xaa5500,0x0000aa,0xaa00aa,0x00aaaa,0xaaaaaa,
        0x555555,0xff5555,0x55ff55,0xffff55,0x5555ff,0xff55ff,0x55ffff,0xffffff};
    return 0xff000000u|(c>=NC_INDEX?ega[c&15]:c);
}
/* The terminal mirror paints the TTY frame at its exact cell positions. */
#ifdef NC_MIRROR
static const int nc_window_chrome=0;
#else
static const int nc_window_chrome=1;
#endif
static NcInk nc_window_ink(const NcFrame *f,int i) {
    const NcCell *p=f->cells+i;
    NcInk ink=nc_cell_ink(p,f->light);
    if (!nc_window_chrome || p->role==NC_VT || f->light) return ink;
    int row=i/f->cols,x=i%f->cols;
    for (int j=0;j<f->paneCount;j++) {
        const NcPaneRect *pane=&f->panes[j];
        if (row<pane->y || row>=pane->y+pane->h ||
            x<pane->x || x>=pane->x+pane->w) continue;
        int col=x-pane->x;
        if (row==pane->y && p->role<10) {
            if (p->role==1 && p->len) return nc_ink(41,0);
            return nc_ink(p->role==6?6:40,0);
        }
        if (row>=pane->firstRow && row<pane->y+pane->h-1) {
            if (p->role==2 || (pane->focusRow>=0 && col<3 &&
                (p->role==40 || p->role==42 || p->role==44))) ink.fg=NC_GRAY;
            /* Only the active pane has a selection bar. */
            if (row==pane->focusRow && !pane->active && col<3 &&
                (p->role==40 || p->role==42)) ink.fg=NC_WHITE;
        }
        if (p->role==46 && row==pane->y+pane->h-1 && p->len) {
            const NcCell *first=p-col;
            /* The file status separates the counter, title and shortcuts
               with two spaces. Other views can have a free-form status. */
            if (first->len && f->text[first->off]==' ' && pane->w>1 && first[1].len &&
                f->text[first[1].off]>='0' && f->text[first[1].off]<='9') {
                int field=0,space=0;
                for (int j=0;j<col && field<2;j++) {
                    int blank=first[j].len && f->text[first[j].off]==' ';
                    if (space && blank) ++field;
                    space=blank;
                }
                if (field!=1) ink.fg=NC_YELLOW;
            }
        }
        break;
    }
    return ink;
}
static void nc_fill(int x,int y,int width,int height,unsigned pixel) {
    SDL_Rect r={x,y,width,height};
    SDL_FillSurfaceRect(ui.canvas,&r,pixel);
}
#include "paint.h"
#include "app_icons.h"
#include "math_plot.h"
static void nc_draw(int x,int y,int w,const char *s,int len,unsigned fg) {
    if (x<0 || y<0 || x+w>ui.px || y+ui.ch>ui.py || !len || (len==1 && *s==' ')) return;
    if (!nc_visible(x,y,w,ui.ch)) return;
    int stride=ui.canvas->pitch/4;
    unsigned *dst=(unsigned *)ui.canvas->pixels+y*stride+x;
    if (!nc_font_draw(ui.font,s,len,dst,stride,w,ui.ch,fg))
        nc_font_draw(ui.font,"?",1,dst,stride,w,ui.ch,fg);
}
static int nc_utf8(const char *s) {
    unsigned c=(unsigned char)*s;
    int n=c<128?1:c>=194 && c<=223?2:c>=224 && c<=239?3:c>=240 && c<=244?4:0;
    for (int k=1;k<n;++k) if ((s[k]&192)!=128) return 0;
    return n;
}
/* Use the width table of the same bundled libvterm that draws the PTY.
   SDL reports cursor and selection in characters, not UTF-8 bytes. */
extern int vterm_unicode_width(uint32_t cp);
static int nc_preedit(int x,int y,int right) {
    const char *s=ui.editing;
    int caret=-1,index=0;
    while (s && *s) {
        const char *first=s;
        int begin=index++,span=vterm_unicode_width(SDL_StepUTF8(&s,NULL));
        if (span<1) span=1;
        while (*s) {
            const char *next=s;
            if (vterm_unicode_width(SDL_StepUTF8(&next,NULL))!=0) break;
            s=next; ++index;
        }
        if (ui.editStart>=begin && ui.editStart<index) caret=x;
        int w=span*ui.cw;
        if (x+w>right) break;
        int chosen=ui.editStart>=0 && index>ui.editStart &&
                   begin-ui.editStart<ui.editLength && ui.editLength>0;
        nc_fill(x,y,w,ui.ch,nc_pixel(chosen?NC_CYAN:NC_BLUE));
        nc_draw(x,y,w,first,(int)(s-first),0xffffffff);
        nc_fill(x,y+ui.ch-2,w,1,0xffffffff);
        x+=w;
    }
    if (caret<0) caret=x;
    return caret+ui.cw>right?right-ui.cw:caret;
}
static int nc_nav_extra(const NcFrame *f,int i) {
    if (i<f->cols) return 0;
    int above=f->cells[i-f->cols].role;
    return above==NC_NAV_TOP || above==NC_TRAIL_TOP ? ui.ch : 0;
}
static int nc_dialog_contains(const NcFrame *f,int col,int row) {
    const NcPaneRect *d=&f->dialog;
    return col>=d->x && col<d->x+d->w && row>=d->y && row<d->y+d->h;
}
static void nc_caret(const NcFrame *f) {
    if (f->y<0 || f->x<0) return;
    int x=f->x*ui.cw,y=f->y*ui.ch;
    int at=f->y*f->cols+f->x;
    if (f->cells[at].role==NC_NAV_FOCUS) y-=nc_nav_extra(f,at)/2;
    if (ui.editing && *ui.editing) {
        int right=f->cols;
        const NcCell *row=f->cells+f->y*f->cols;
        if (f->dialog.w && f->dialogInput) right=f->dialog.x+f->dialog.w-1;
        else if (row[f->x].role==NC_VT) {
            right=f->x;
            while (right<f->cols && row[right].role==NC_VT) ++right;
        }
        x=nc_preedit(x,y,right*ui.cw);
    }
    if (nc_visible(x,y,ui.cw,ui.ch) || (ui.editing && *ui.editing)) {
        if (f->y==2 && !ui.editing && !f->cells[at].len)
            nc_fill(x,y,ui.cw,ui.ch,nc_pixel(NC_YELLOW));
        else nc_fill(x,y+ui.ch-2,ui.cw,2,nc_pixel(NC_YELLOW));
    }
    SDL_Rect r={(int)nc_window_x(x),(int)nc_window_y(y),
        ui.cw*ui.logicalW/ui.view.width,ui.ch*ui.logicalH/ui.view.height};
    SDL_SetTextInputArea(ui.window,&r,0);
}
#include "item_faces.h"
#include "key_faces.h"
static void nc_repaint(void);
#include "divider.h"
#include "pill.h"
#include "nav_faces.h"
/* Linear selections span whole intervening rows. Two NC_VT rectangles
   can now share a row or column, so also clip to the anchor's pane. */
static int nc_same_terminal(const NcFrame *f,int anchor,int i) {
    if (f->cells[i].role!=NC_VT) return 0;
    if (!ui.panels) return 1;
    if (ui.stacked) return (anchor/f->cols<ui.divider+2)==(i/f->cols<ui.divider+2);
    return (anchor%f->cols<ui.divider)==(i%f->cols<ui.divider);
}
/* One selection for every text-producing view. Limit a linear range to
   the pane and list column it started in, even across a vertical split. */
static void nc_select_start(const NcFrame *f,int x,int y) {
    ui.anchor=ui.extent=y*f->cols+x;
    ui.terminalSelection=f->cells[ui.anchor].role==NC_VT;
    ui.firstCol=0; ui.lastCol=f->cols; ui.firstRow=y; ui.lastRow=y+1;
    for(int n=0;n<f->paneCount;n++) {
        const NcPaneRect *p=&f->panes[n];
        if (x<p->x || x>=p->x+p->w || y<p->y || y>=p->y+p->h) continue;
        ui.firstCol=p->x; ui.lastCol=p->x+p->w;
        ui.firstRow=p->y; ui.lastRow=p->y+p->h;
        for(int j=p->x;j<p->x+p->w;j++) {
            const NcCell *c=f->cells+y*f->cols+j;
            if (c->len==3 && !memcmp(f->text+c->off,"│",3) && c->role==40) {
                if(j<x)ui.firstCol=j+1;
                if(j>x){ui.lastCol=j;break;}
            }
        }
        break;
    }
    if (ui.terminalSelection && !f->paneCount) {ui.firstRow=0;ui.lastRow=f->rows;}
}
static int nc_selection_contains(const NcFrame *f,int i) {
    if (ui.anchor<0 || ui.anchor>=f->rows*f->cols) return 0;
    int x=i%f->cols,y=i/f->cols;
    return x>=ui.firstCol && x<ui.lastCol && y>=ui.firstRow && y<ui.lastRow &&
           (!ui.terminalSelection || nc_same_terminal(f,ui.anchor,i));
}
/* The QR panel owns this rectangle until the next publish or close. Only
   the cells still belonging to it may be blitted, never over a popup. */
static struct {
    const unsigned *pixels;
    int x,y,w,h,cw,ch;
} qrLayer;
int nc_qr_cw(void) { return ui.cw; }
int nc_qr_ch(void) { return ui.ch; }
void nc_qr_pixels(const unsigned *p,int x,int y,int w,int h) {
    qrLayer.pixels=p;
    qrLayer.x=x; qrLayer.y=y; qrLayer.w=w; qrLayer.h=h;
    qrLayer.cw=ui.cw; qrLayer.ch=ui.ch;
}
static void nc_qr_span(int x,int y,int cells) {
    int col=x-qrLayer.x, row=y-qrLayer.y;
    if (!qrLayer.pixels || ui.cw!=qrLayer.cw || ui.ch!=qrLayer.ch ||
        col<0 || row<0 || row>=qrLayer.h || col+cells>qrLayer.w ||
        (x+cells)*ui.cw>ui.px || (y+1)*ui.ch>ui.py) return;
    int stride=qrLayer.w*ui.cw;
    int dx=x*ui.cw,dy=y*ui.ch,dw=cells*ui.cw,dh=ui.ch,sx=0,sy=0;
    nc_clip_span(&dx,&dy,&dw,&dh);
    if (dw<=0 || dh<=0) return;
    sx=dx-x*ui.cw; sy=dy-y*ui.ch;
    const unsigned *source=qrLayer.pixels+(row*ui.ch+sy)*stride+col*ui.cw+sx;
    unsigned *dest=(unsigned *)ui.canvas->pixels+dy*(ui.canvas->pitch/4)+dx;
    for (int j=0;j<dh;j++)
        memcpy(dest+j*(ui.canvas->pitch/4),source+j*stride,(size_t)dw*4);
}

/* Clipboard requests can arrive after QR has closed or the source changed.
   Publish an independent snapshot, released by SDL on ownership change. */
typedef struct { size_t bytes; unsigned char png[]; } NcQrClip;
static const void *SDLCALL nc_qr_ask(void *owner,const char *mime,size_t *size) {
    const NcQrClip *clip=owner;
    if (!mime || strcmp(mime,"image/png")) { *size=0; return NULL; }
    *size=clip->bytes;
    return clip->png;
}
static void SDLCALL nc_qr_drop(void *owner) { free(owner); }
int nc_qr_clip(const unsigned char *png,int n) {
    static const char *const mime[]={"image/png"};
    if (!ui.window || !png || n<=0) return 0;
    NcQrClip *clip=malloc(sizeof(*clip)+(size_t)n);
    if (!clip) return 0;
    clip->bytes=(size_t)n;
    memcpy(clip->png,png,clip->bytes);
    /* SDL installs the cleanup before calling its platform backend. */
    return SDL_SetClipboardData(nc_qr_ask,nc_qr_drop,clip,mime,1);
}

/* Leave a gap in both rules for the actual title / totals. Width-zero
   trailing cells of wide characters are part of the caption as well. */
static void nc_file_rule(const NcFrame *f,const NcPaneRect *pane,int row,int y,int unit,unsigned edge) {
    const NcCell *cells=f->cells+row*f->cols+pane->x;
    int first=pane->w,end=0;
    for (int col=0;col<pane->w;col++) {
        const NcCell *p=cells+col;
        if (!p->len || (p->len==1 && f->text[p->off]==' ')) continue;
        if (first>col) first=col;
        end=col+p->width;
    }
    int start=pane->x*ui.cw,limit=start+pane->w*ui.cw;
    int before=end?start+first*ui.cw-ui.cw/2:limit;
    int after=end?start+end*ui.cw+ui.cw/2:limit;
    for (int d=0;d<=2*unit;d+=2*unit) {
        int pad=row==pane->y?d:2*unit-d;
        int x=start+pad,stop=limit-pad;
        if (before>x) nc_fill(x,y+d,SDL_min(before,stop)-x,unit,edge);
        if (after<stop) nc_fill(after,y+d,stop-after,unit,edge);
    }
}
static void nc_file_outline(const NcFrame *f,const NcPaneRect *p,unsigned edge) {
    int u=nc_gui_pixels(1),left=p->x*ui.cw,right=left+p->w*ui.cw;
    int top=p->y*ui.ch+(ui.ch-3*u)/2;
    int bottom=(p->y+p->h-1)*ui.ch+(ui.ch-3*u)/2;
    nc_file_rule(f,p,p->y,top,u,edge);
    nc_file_rule(f,p,p->y+p->h-1,bottom,u,edge);
    for (int d=0;d<=2*u;d+=2*u) {
        nc_fill(left+d,top+d,u,bottom-top+3*u-2*d,edge);
        nc_fill(right-u-d,top+d,u,bottom-top+3*u-2*d,edge);
    }
    /* The L2 file layout emits the separator only in two-column mode. */
    int info=p->y+p->h-2;
    if (info>p->firstRow) nc_fill(left+2*u,info*ui.ch,right-left-4*u,u,edge);
}
static int nc_file_divider(const NcFrame *f,int i,int x,int y) {
    const NcCell *cell=f->cells+i;
    if (cell->role!=40 || cell->len!=3 || memcmp(f->text+cell->off,"│",3)) return 0;
    for (int j=0;j<f->paneCount;j++) {
        const NcPaneRect *p=&f->panes[j];
        if (p->files && i%f->cols==p->x+p->w/2 && i/f->cols>=p->firstRow &&
            i/f->cols<p->y+p->h-2) {
            int u=nc_gui_pixels(1);
            nc_fill(x+(ui.cw-u)/2,y,u,ui.ch,nc_pixel(p->active?NC_BRIGHT_CYAN:NC_CYAN));
            return 1;
        }
    }
    return 0;
}
/* Use the rectangles of this frame, including when the keyboard has
   taken half of a pane. The initial frame precedes the first SDL event. */
static void nc_workspace_outline(const NcFrame *f) {
    if (f->light) return;
    for (int i=0;i<f->paneCount;i++) {
        const NcPaneRect *p=&f->panes[i];
        int l=p->x*ui.cw,t=p->y*ui.ch,pw=p->w*ui.cw,ph=p->h*ui.ch;
        unsigned edge=nc_pixel(p->active?NC_BRIGHT_CYAN:NC_CYAN);
        if (p->files) {
            nc_file_outline(f,p,edge);
            continue;
        }
        nc_fill(l,t,pw,1,edge);
        nc_fill(l,t+ph-1,pw,1,edge);
        nc_fill(l,t,1,ph,edge);
        nc_fill(l+pw-1,t,1,ph,edge);
        /* The calculator and its alphabetic keyboard share the lower
           slot. Keep the border on the seam, clear of the last key row. */
        int line=t+ph-ui.ch;
        if (f->keypad && ui.keyboard && l==pad.x && pw==pad.w &&
            line>=pad.y && line<pad.y+pad.h) line=pad.y;
        nc_fill(l+1,line,pw-2,1,edge);
    }
}

/* Each menu item already has its own hit rectangle. Centre the text
   inside that rectangle and highlight the shortcut on the bottom bar. */
static int nc_menu_item(const NcFrame *f,int i,int x,int y) {
    const NcCell *p=f->cells+i;
    int span=1,used=0;
    while (i%f->cols+span<f->cols && !p[span].start && p[span].role==p->role) span++;
    for (int j=0;j<span;j++) if (p[j].len) used=j+p[j].width;
    NcInk ink=nc_button_ink(p->role,f->light);
    nc_fill(x,y,span*ui.cw,ui.ch,nc_pixel(ink.bg));
    x+=(span-used)*ui.cw/2;
    int number=y!=0;
    for (int j=0;j<span;j++) {
        if (!p[j].len) continue;
        const char *s=f->text+p[j].off;
        int greek=p[j].len==2 && (!memcmp(s,"α",2) || !memcmp(s,"β",2) || !memcmp(s,"γ",2));
        if ((*s<'0' || *s>'9') && !(j==0 && *s=='F') && !(j==1 && greek)) number=0;
        int left=x+j*ui.cw,width=p[j].width*ui.cw;
        if (number) nc_fill(left,y,width,ui.ch,nc_pixel(NC_BLUE));
        nc_draw(left,y,width,s,p[j].len,nc_pixel(number?NC_YELLOW:ink.fg));
    }
    return span;
}
/* Pixel layers (images, keycaps, pane borders and grips) are painted
   after the text grid. Composite the modal part of that same grid last. */
static void nc_present_dialog(const NcFrame *f) {
    const NcPaneRect *d=&f->dialog;
    if (!nc_visible(d->x*ui.cw,d->y*ui.ch,d->w*ui.cw,d->h*ui.ch)) return;
    nc_fill(d->x*ui.cw,d->y*ui.ch,d->w*ui.cw,d->h*ui.ch,nc_pixel(nc_ink(40,f->light).bg));
    for (int row=d->y;row<d->y+d->h;row++) {
        for (int col=d->x;col<d->x+d->w;col++) {
            const NcCell *p=f->cells+row*f->cols+col;
            if (!p->width || p->pill) continue;
            int x=col*ui.cw,y=row*ui.ch,w=p->width*ui.cw;
            if (!nc_visible(x,y,w,ui.ch)) continue;
            NcInk ink=nc_ink(p->role,f->light);
            nc_fill(x,y,w,ui.ch,nc_pixel(ink.bg));
            if (p->len) nc_draw(x,y,w,f->text+p->off,p->len,nc_pixel(ink.fg));
        }
    }
    if (!ui.select) nc_draw_items(f,1);
    for (unsigned id=f->dialogPills+1;id<=f->pillCount;id++) nc_pill_draw(f,id);
}
#include "damage.h"
#include "motion.h"
static void nc_paint_scene(const NcFrame *f) {
    int lo=ui.anchor<ui.extent?ui.anchor:ui.extent;
    int hi=ui.anchor>ui.extent?ui.anchor:ui.extent;
    unsigned pills=f->dialog.w?f->dialogPills:f->pillCount;
    for (unsigned id=1;id<=pills;id++) nc_pill_draw(f,id);
    for (int i=0;i<f->cols*f->rows;++i) {
        const NcCell *p=f->cells+i;
        if (!p->width || p->pill) continue;
        int x=(i%f->cols)*ui.cw,y=(i/f->cols)*ui.ch,w=p->width*ui.cw;
        if (nc_window_chrome && ui.panels && !f->light && (p->role==1 || p->role==4) && p->start && !ui.select &&
            (i<f->cols || i/f->cols>=f->rows-1-ui.stacked)) {
            int span=1;
            while (i%f->cols+span<f->cols && !p[span].start && p[span].role==p->role) span++;
            if (!nc_visible(x,y,span*ui.cw,ui.ch)) { i+=span-1; continue; }
            i+=nc_menu_item(f,i,x,y)-1;
            continue;
        }
        if (p->role==91) {
            int span=1;
            while (i%f->cols+span<f->cols && p[span].role==91) ++span;
            if (nc_visible(x,y,span*ui.cw,ui.ch)) nc_qr_span(i%f->cols,i/f->cols,span);
            i+=span-1;
            continue;
        }
        if (p->role==NC_KEY_BUTTON && nc_launcher_at(f,i%f->cols,i/f->cols)) {
            int extra=nc_nav_extra(f,i);
            int width=NC_KEY_BUTTON_WIDTH*ui.cw;
            if (!nc_visible(x,y-extra,width,ui.ch+extra)) { i+=NC_KEY_BUTTON_WIDTH-1; continue; }
            unsigned ink=nc_nav_button(x,y-extra,width,ui.ch+extra,f->light,1,p->attrs&NC_NAV_SELECTED);
            nc_draw(x,y-extra/2,width,"⌨",3,ink);
            i+=NC_KEY_BUTTON_WIDTH-1;
            continue;
        }
        if (p->role>NC_NAV && p->role<=NC_NAV_OFF+8 && p->role%10!=5) {
            int span=1;
            while (i%f->cols+span<f->cols && p[span].role==p->role && !p[span].start) span++;
            int extra=nc_nav_extra(f,i);
            if (!nc_visible(x,y-extra,span*ui.cw,ui.ch+extra)) { i+=span-1; continue; }
            nc_draw_nav(f,i,span,x,y-extra,ui.ch+extra);
            i+=span-1;
            continue;
        }
        {
            int extra=nc_nav_extra(f,i);
            int wide=!p->itemBox && p->appIcon && i%f->cols+1<f->cols && p[1].appIcon==p->appIcon?2*ui.cw:w;
            if (!nc_visible(x,y-extra,wide,ui.ch+extra)) {
                if (wide>w) ++i;
                continue;
            }
        }
        NcInk ink=nc_window_ink(f,i);
        int extra=nc_nav_extra(f,i);
        if (nc_nav_field(p->role)) {
            ink.bg=f->light?0xf4fbff:NC_BLUE;
            if (!f->light) ink.fg=NC_WHITE;
            if (p->role==NC_NAV_MISS) ink.fg=f->light?0x8c131e:0xff5555;
            if (p->role==NC_NAV_OFF+5 || p->role==NC_NAV_HINT) ink.fg=f->light?0x517284:NC_GRAY;
        }
        if (p->attrs&NC_NAV_MATCH) ink=(NcInk){NC_BLACK,NC_YELLOW};
        if (ui.select && i>=lo && i<=hi && nc_selection_contains(f,i)) ink=(NcInk){NC_BLACK,NC_BRIGHT_CYAN};
        if (p->itemBox && !ui.select) {
            nc_fill(x,y,w,ui.ch,nc_pixel(ink.bg));
            continue;
        }
        if (!p->itemBox && p->appIcon && i%f->cols+1<f->cols && p[1].appIcon==p->appIcon) {
            nc_fill(x,y,2*ui.cw,ui.ch,nc_pixel(ink.bg));
            nc_draw_icon(p->appIcon,x,y,nc_pixel(ink.fg));
            ++i;
            continue;
        }
        nc_fill(x,y-extra,w,ui.ch+extra,nc_pixel(ink.bg));
        if (!f->light && nc_nav_field(p->role)) {
            int top=y-extra,height=ui.ch+extra;
            nc_fill(x,top,w,1,nc_pixel(NC_BLUE));
            nc_fill(x,top+1,w,1,nc_pixel(NC_CYAN));
            nc_fill(x,top+height-2,w,1,nc_pixel(NC_CYAN));
            nc_fill(x,top+height-1,w,1,nc_pixel(NC_BLUE));
            if (!(i%f->cols) || !nc_nav_field(p[-1].role))
                nc_fill(x,top+2,1,height-4,nc_pixel(NC_CYAN));
            if (i%f->cols+p->width>=f->cols || !nc_nav_field(p[p->width].role))
                nc_fill(x+w-1,top+2,1,height-4,nc_pixel(NC_CYAN));
        }
        if (p->len && (f->light || !nc_file_divider(f,i,x,y)))
            nc_draw(x,y-extra/2,w,f->text+p->off,p->len,nc_pixel(ink.fg));
        if (p->role==NC_NAV_FOCUS) nc_fill(x,y+ui.ch-1,w,1,nc_pixel(NC_BRIGHT_CYAN));
        if (p->attrs&NC_UNDERLINE) nc_fill(x,y+ui.ch-2,w,1,nc_pixel(ink.fg));
        if (p->attrs&NC_STRIKE) nc_fill(x,y+ui.ch/2,w,1,nc_pixel(ink.fg));
    }
    if (!ui.select) nc_draw_items(f,0);
    nc_caption_draw(f);
    if (brush.active) nc_blit_paint(f);
    else nc_blit_picture(f);
    nc_math_blit();
    if (f->keypad && ui.keyboard) nc_draw_keys(f->light);
    nc_workspace_outline(f);
    nc_grip_draw();
    if (f->dialog.w) nc_present_dialog(f);
    if (!f->dialog.w || (f->dialogInput && nc_dialog_contains(f,f->x,f->y))) nc_caret(f);
    nc_view_pages(f);
}
/* Draw on the presentation surface only. The cached scene and its damage
   history stay intact, including when the tapped control opens a new view. */
static void nc_feedback_draw(SDL_Surface *dest) {
    SDL_Rect r=ui.feedback;
    r.x+=nc_view_origin();
    if (!r.w || !r.h) return;
    int line=SDL_clamp(ui.ch/12,1,4);
    for (int i=0;i<2;i++) {
        if (r.w<2*line || r.h<2*line) break;
        Uint32 ink=i?SDL_MapSurfaceRGB(dest,255,235,92):SDL_MapSurfaceRGB(dest,10,28,66);
        SDL_Rect sides[]={{r.x,r.y,r.w,line},{r.x,r.y+r.h-line,r.w,line},
                          {r.x,r.y,line,r.h},{r.x+r.w-line,r.y,line,r.h}};
        SDL_FillSurfaceRects(dest,sides,4,ink);
        r.x+=line; r.y+=line; r.w-=2*line; r.h-=2*line;
    }
}
/* Both overlays belong to the presentation surface. The cached canvas
   supplies the original pixels for every phase and for erasing the ring. */
static int nc_busy_radius(void) { return SDL_clamp(3*ui.ch/4,10,48); }
static int nc_busy_extent(int r) {
    return ui.exiting ? 3*r/2 : r+r/4+SDL_max(1,r/16);
}
#if defined(NC_GUI) && !defined(__ANDROID__)
int nc_busy_exit(void) {
    ui.exiting=1;
    ui.busy=0; /* Redraw even if a previous operation was also at phase 0. */
    return 0;
}
#endif
static void nc_busy_dot(SDL_Surface *dest,int x,int y,int r,Uint32 color) {
    for (int dy=-r;dy<=r;++dy) {
        int dx=r;
        while (dx*dx+dy*dy>r*r) --dx;
        SDL_Rect line={x-dx,y+dy,2*dx+1,1};
        SDL_FillSurfaceRect(dest,&line,color);
    }
}
static void nc_overlays(SDL_Surface *dest) {
    nc_feedback_draw(dest);
    if (!ui.busy) return;
    int r=nc_busy_radius(),phase=ui.busy-1;
    Uint32 edge=SDL_MapSurfaceRGB(dest,10,28,66);
    /* Keep the centre divider and its bright grip out of the exit ring. */
    if (ui.exiting) nc_busy_dot(dest,ui.view.width/2,ui.py/2,nc_busy_extent(r),edge);
    for (int i=0;i<8;++i) {
        int x=nc_busy_x(i),y=nc_busy_y(i),d=(x && y)?(707*r+500)/1000:r;
        int px=ui.view.width/2+x*d,py=ui.py/2+y*d;
        int age=(phase+8-i)%8,dot=SDL_max(2,r*(12-age)/48);
        unsigned rgb=nc_busy_rgb(phase,i);
        Uint32 ink=SDL_MapSurfaceRGB(dest,rgb>>16,(rgb>>8)&255,rgb&255);
        nc_busy_dot(dest,px,py,dot+SDL_max(1,r/16),edge);
        nc_busy_dot(dest,px,py,dot,ink);
    }
}
static void nc_blit_window(SDL_Surface *dest,const SDL_Rect *rects,int count) {
    if (!dest) return;
    SDL_Rect visible={ui.view.scroll,0,SDL_min(ui.view.width,ui.px),ui.py};
    int origin=nc_view_origin();
    if (!rects || count<1 || count>NC_DAMAGE_MAX) {
        SDL_Rect to={ui.view.left,0,visible.w,visible.h};
        if (visible.w<dest->w)
            SDL_FillSurfaceRect(dest,NULL,SDL_MapSurfaceRGB(dest,0,0,44));
        if (SDL_BlitSurface(ui.canvas,&visible,dest,&to)) {
            nc_overlays(dest);
            nc_view_draw(dest);
            SDL_UpdateWindowSurface(ui.window);
        }
        return;
    }
    SDL_Rect dirty[NC_DAMAGE_MAX];
    int n=0;
    for (int i=0;i<count;i++) {
        SDL_Rect src;
        if (!SDL_GetRectIntersection(rects+i,&visible,&src)) continue;
        SDL_Rect to=src;
        to.x+=origin;
        if (SDL_BlitSurface(ui.canvas,&src,dest,&to)) dirty[n++]=to;
    }
    if (n) {
        nc_overlays(dest);
        SDL_UpdateWindowSurfaceRects(ui.window,dirty,n);
    }
}
int nc_gui_loading(void) { return photo.worker!=NULL; }
void nc_gui_busy(int phase) {
    int busy=phase<0?0:1+phase%8;
    if (ui.busy==busy) return;
    ui.busy=busy;
    if (!ui.window || !ui.canvas || ui.canvas_fresh) return;
    SDL_Surface *dest=SDL_GetWindowSurface(ui.window);
    if (!dest || dest!=ui.window_surface) {
        ui.window_dirty=1;
        return;
    }
    int half=nc_busy_extent(nc_busy_radius());
    SDL_Rect box={ui.view.width/2-nc_view_origin()-half,ui.py/2-half,2*half+1,2*half+1};
    SDL_Rect bounds={0,0,ui.px,ui.py},dirty;
    if (SDL_GetRectIntersection(&box,&bounds,&dirty)) nc_blit_window(dest,&dirty,1);
}
void nc_present(const NcFrame *f) {
    SDL_Surface *dest;
    unsigned bg;
    int i;
    ui.frame=f;
    dest=SDL_GetWindowSurface(ui.window);
    if (!dest || !ui.canvas) return;
    /* Android recreates the window surface after another app covers us.
       The new surface starts empty, so the next present must paint and blit
       the whole canvas even when the frame itself did not change. */
    if (dest!=ui.window_surface) {
        ui.window_surface=dest;
        ui.canvas_fresh=ui.window_dirty=1;
    }
    nc_preview_schedule(f);
    nc_damage_collect(f);
    nc_follow(f,SDL_GetTicks());
    nc_caption_update(f,SDL_GetTicks());
    if (!nc_damage_n && nc_seen.valid && !ui.canvas_fresh) {
        if (ui.window_dirty) nc_blit_window(dest,NULL,0);
        ui.window_dirty=0;
        nc_damage_save(f);
        return;
    }
    if (!nc_damage_n) nc_damage_all_screen();
    bg=nc_pixel(nc_ink(40,f->light).bg);
    for (i=0;i<nc_damage_n;i++) {
        ui.clip=nc_damage[i];
        ui.clip_on=1;
        SDL_SetSurfaceClipRect(ui.canvas,&ui.clip);
        nc_fill(ui.clip.x,ui.clip.y,ui.clip.w,ui.clip.h,bg);
        nc_paint_scene(f);
    }
    ui.clip_on=0;
    SDL_SetSurfaceClipRect(ui.canvas,NULL);
    ui.canvas_fresh=0;
    if (ui.window_dirty || nc_damage_all) nc_blit_window(dest,NULL,0);
    else nc_blit_window(dest,nc_damage,nc_damage_n);
    ui.window_dirty=0;
    nc_damage_save(f);
}

/* Copy plain UTF-8 from the frame. Ctrl+Insert copies the cursor line if
   nothing is selected. Shift+drag selects without invoking the file action. */
static void nc_copy(void) {
    const NcFrame *f=ui.frame;
    if (!f || f->failed) return;
    int start=ui.anchor,end=ui.extent,terminal=ui.terminalSelection;
    if (!ui.select) {
        if (f->y<0) return;
        start=f->y*f->cols; end=start+f->cols-1;
        terminal=f->cells[start+f->x].role==NC_VT;
    }
    int origin=ui.select?ui.anchor:start+f->x;
    if (end<start) { int t=start; start=end; end=t; }
    if (start<0 || end>=f->rows*f->cols) return;
    char *s=malloc(f->used+(size_t)(end-start+1)+f->rows+1);
    if (!s) return;
    size_t at=0;
    int last=-1;
    for (int i=start;i<=end;++i) {
        const NcCell *p=f->cells+i;
        if (ui.select && (p->padding || !nc_selection_contains(f,i))) continue;
        if (!ui.select && terminal && !nc_same_terminal(f,origin,i)) continue;
        int row=i/f->cols;
        if (last>=0 && row!=last) {
            while (at && s[at-1]==' ') --at;
            s[at++]='\n';
        }
        last=row;
        if (p->len) { memcpy(s+at,f->text+p->off,p->len); at+=p->len; }
        else if (p->width) s[at++]=' ';
    }
    while (at && s[at-1]==' ') --at;
    s[at]=0;
    SDL_SetClipboardText(s);
    free(s);
}
static int nc_next_text(char *out) {
    while (ui.input && ui.input[ui.offset]) {
        const char *s=ui.input+ui.offset;
        int n=nc_utf8(s);
        if (ui.editor==1 && (*s=='\n' || *s=='\r')) {
            ui.offset+=(*s=='\r' && s[1]=='\n')?2:1;
            return 13;
        }
        if (!n || (unsigned char)*s<32 || *s==127) { ++ui.offset; continue; }
        memcpy(out,s,n); memset(ui.input+ui.offset,0,n); out[n]=0; ui.offset+=n;
        return 2000;
    }
    free(ui.input); ui.input=NULL; ui.offset=0;
    return 0;
}
static int nc_queue(const char *value,char *out) {
    if (!value || strlen(value)>1024*1024) return 0;
    free(ui.input);
    ui.input=strdup(value); ui.offset=0;
    return nc_next_text(out);
}
int nc_key_text(const char *value,char *out) {
    return nc_queue(value,out);
}
int nc_key_miss(int pending,const char *next,int dead,char *out) {
    char pair[9];
    char *tail=SDL_UCS4ToUTF8((uint32_t)pending,pair);
    if (dead) { *tail=0; strcpy(out,pair); return 2000; }
    strcpy(tail,next);
    return nc_queue(pair,out);
}
static int nc_zoom(int height) {
    ui.requested=SDL_clamp(height,8,48);
    return NC_GUI_FONT;
}
extern int nc_table_active, nc_panel_zoom;
extern int nc_table_clipboard(const char *);
void nc_table_publish(const char *text) { SDL_SetClipboardText(text); }
char *nc_control_paste(void) {
    char *raw=SDL_GetClipboardText();
    char *copy=raw?strdup(raw):NULL;
    SDL_free(raw);
    if (!copy) return NULL;
    char *out=copy;
    for (char *p=copy;*p;++p) {
        if (*p=='\r' && p[1]=='\n') continue;
        *out++=(*p=='\r')?'\n':*p;
    }
    *out=0;
    return copy;
}
extern int nc_ssh_clipboard(const char *);
static int nc_key_event(const SDL_KeyboardEvent *event,char *out) {
    SDL_Keycode k=event->key;
    SDL_Keymod m=event->mod;
    int alt=(m&SDL_KMOD_ALT)!=0,ctrl=(m&SDL_KMOD_CTRL)!=0;
    if (ui.editing && *ui.editing) return 0;
    /* A layout may have translated AltGr + an arrow to a navigation key.
       Keep that result without treating text-level AltGr as Ctrl+Alt. */
    if ((alt && ctrl) || (m&SDL_KMOD_MODE)) {
        if (k==SDLK_DELETE && event->scancode==SDL_SCANCODE_BACKSPACE) return 1110;
        return nc_motion(k);
    }
    if (nc_table_active) {
        if (k==SDLK_RETURN || k==SDLK_KP_ENTER) {
            if (ctrl) return 1814;
            if (m&SDL_KMOD_SHIFT) return 1813;
        }
    }
    if ((nc_table_active || ui.editor==1) && (m&SDL_KMOD_SHIFT)) {
        int nav=nc_motion(k);
        if (nav>=1101 && nav<=1108) return nav+700;
    }
    if (alt && (k==SDLK_RETURN || k==SDLK_KP_ENTER)) return 1510;
    if (ctrl && k==SDLK_TAB) return (m&SDL_KMOD_SHIFT)?1512:1511;
    if (k==SDLK_APPLICATION || (k==SDLK_F10 && (m&SDL_KMOD_SHIFT))) return 1513;
    if (ctrl && !(m&SDL_KMOD_SHIFT) && !ui.editor && !nc_table_active) {
        if (k==SDLK_UP || k==SDLK_DOWN) return 1215+(k==SDLK_DOWN);
        if (k==SDLK_LEFT || k==SDLK_RIGHT) return 1217+(k==SDLK_RIGHT);
    }
    int shift=(m&SDL_KMOD_SHIFT)!=0;
    if (ctrl && (k==SDLK_RETURN || k==SDLK_KP_ENTER)) return shift?1534:1533;
    if (ctrl && shift && event->scancode==SDL_SCANCODE_F) return 1535;
    if (ctrl && k==SDLK_LEFTBRACKET) return 1536;
    if (ctrl && k==SDLK_RIGHTBRACKET) return 1537;
    if (ctrl && k==SDLK_PAGEUP) return 1538;
    if (ctrl && k==SDLK_PAGEDOWN) return 1539;
    if (ctrl && (k==SDLK_EQUALS || k==SDLK_PLUS || k==SDLK_KP_PLUS)) return nc_zoom(ui.height+1);
    if (ctrl && (k==SDLK_MINUS || k==SDLK_KP_MINUS)) return nc_zoom(ui.height-1);
    if (ctrl && k==SDLK_0) return nc_zoom(ui.initial);
    int meta=(m&SDL_KMOD_GUI)!=0;
    if ((ctrl && k==SDLK_INSERT) || ((ctrl || meta) && event->scancode==SDL_SCANCODE_C)) {
        if (ui.select || (ui.editor==2 && (shift || meta || k==SDLK_INSERT))) { nc_copy(); return 0; }
        if (ui.editor==2) return 3;
        if (k==SDLK_INSERT) return shift?1532:1531;
        return 3;
    }
    if (ui.select==2) ui.select=0;
    if ((ctrl && (ui.editor!=2 || shift) && event->scancode==SDL_SCANCODE_V) ||
        (shift && k==SDLK_INSERT) || (meta && event->scancode==SDL_SCANCODE_V)) {
        char *text=SDL_GetClipboardText();
        int code=nc_table_clipboard(text);
        if (!code) code=nc_ssh_clipboard(text);
        if (!code) code=nc_queue(text,out);
        SDL_free(text);
        return code;
    }
    if (k>=SDLK_F1 && k<=SDLK_F12) {
        int modified=alt && (k<=SDLK_F2 || k==SDLK_F5 || k==SDLK_F9);
        return (modified?1501:1001)+(int)(k-SDLK_F1);
    }
    if ((alt || ctrl) && event->scancode>=SDL_SCANCODE_A && event->scancode<=SDL_SCANCODE_Z)
        return (alt?1397:1)+(int)(event->scancode-SDL_SCANCODE_A);
    switch (k) {
    case SDLK_RETURN: case SDLK_KP_ENTER: return 13;
    case SDLK_ESCAPE: return 27;
    case SDLK_BACKSPACE: return 8;
    case SDLK_TAB: return (m&SDL_KMOD_SHIFT)?1111:9;
    case SDLK_HOME: if (ctrl) return 1112; break;
    case SDLK_END: if (ctrl) return 1113; break;
    case SDLK_INSERT: return 1109;
    case SDLK_DELETE: return 1110;
    }
    return nc_motion(k);
}
/* Use the same local dispatch as SDL, including clipboard and zoom.
   No OS input events are posted. */
int nc_key_shortcut(int code,int ascii,int shift,int chord,char *out) {
    SDL_KeyboardEvent key={0};
    key.mod=(shift?SDL_KMOD_LSHIFT:0)|(chord==3002?SDL_KMOD_LCTRL:chord==3003?SDL_KMOD_LALT:0);
    if ((nc_table_active || ui.editor==1) && shift && code>=1101 && code<=1108) return code+700;
    switch (code) {
    case 9: key.key=SDLK_TAB; break;
    case 13: key.key=SDLK_RETURN; break;
    case 1101: key.key=SDLK_UP; break;
    case 1102: key.key=SDLK_DOWN; break;
    case 1103: key.key=SDLK_PAGEUP; break;
    case 1104: key.key=SDLK_PAGEDOWN; break;
    case 1107: key.key=SDLK_LEFT; break;
    case 1108: key.key=SDLK_RIGHT; break;
    case 1105: key.key=SDLK_HOME; break;
    case 1106: key.key=SDLK_END; break;
    case 1109: key.key=SDLK_INSERT; break;
    case 2000:
        key.scancode=nc_key_position(ascii);
        key.key=ascii;
        break;
    default:
        if (code<1001 || code>1012) return code;
        key.key=SDLK_F1+code-1001;
    }
    return nc_key_event(&key,out);
}
static int nc_hit(float x,float y,int *col,int *row) {
    if (x<0 || y<0 || x>=ui.px || y>=ui.py) return 0;
    *col=(int)x/ui.cw;
    *row=(int)y/ui.ch;
    if (*col>=ui.cols || *row>=ui.rows) return 0;
    const NcFrame *f=ui.frame;
    if (f && !f->failed && *row<f->rows && *col<f->cols && *col>0 &&
        f->cells[*row*f->cols+*col].width==0) --*col;
    return 1;
}
void nc_gui_editor(int editor) { ui.editor=editor; }
void nc_gui_panels(int panels) { ui.panels=panels; }
void nc_panel_grid(int stacked,int edge,int reclaimed) {
    ui.divider=edge; ui.stacked=stacked; ui.reclaimed=reclaimed;
}
static SDL_Cursor *nc_hover_cursor(int x,int y) {
    const NcFrame *f=ui.frame;
    if (f && !f->failed && x<f->cols && y<f->rows) {
        const NcCell *p=f->cells+y*f->cols+x;
        if (p->role==NC_NAV_TOP && y+1<f->rows) p+=f->cols;
        if (nc_nav_field(p->role) && p->role!=NC_NAV_OFF+5) return ui.ibeam;
        if (p->pill || p->trail || p->role==NC_KEY_BUTTON ||
            (p->role>NC_NAV && p->role<=NC_NAV+NC_NAV_TURN)) return ui.pointer;
    }
    return SDL_GetDefaultCursor();
}
static void nc_repaint(void) {
    if (ui.frame && !ui.frame->failed) nc_present(ui.frame);
}
#include "inertia.h"
#ifdef NC_SDL_TEST
#include "../tests/sdl_drive.h"
#include "editor_test.h"
#endif
/* SDL supplies normalized contacts. Keep one drawable-pixel coordinate
   system for hit testing, tap tolerance, scroll distance and the outline. */
static int nc_finger_pixel(float value,int size) {
    if (size<=1 || !(value>0)) return 0;
    if (value>=1) return size-1;
    return (int)(value*(size-1)+0.5f);
}
int nc_gui_key_at(int x,int y) {
    const NcFrame *f=ui.frame;
    if (fling.stopping && ui.contact==1) return 0;
    if (!f || f->failed || ui.cw<1 || ui.ch<1 ||
        x<0 || y<0 || x>=ui.px || y>=ui.py) return 0;
    /* Touch-down, held-key repeat and mouse clicks all see the same
       canvas pixels. Only exposed keys can type into a modal field. */
    if (f->dialog.w && (!f->dialogInput || nc_dialog_contains(f,x/ui.cw,y/ui.ch))) return 0;
    return nc_key_hit(x,y);
}
static int nc_direct_at(int x,int y) {
    const NcFrame *f=ui.frame;
    if (fling.stopping || !f || f->failed || f->dialog.w) return 0;
    if (nc_window_chrome && nc_grip_at(x,y)) return 1;
    if (brush.active && f->imageHeight && x>=f->imageX*ui.cw && y>=f->imageY*ui.ch &&
        x<(f->imageX+f->imageWidth)*ui.cw && y<(f->imageY+f->imageHeight)*ui.ch) return 1;
    /* Only Audio and GPS consume direct plot drags. Keep the header
       and bottom strip available for a full-screen swipe in either. */
    return nc_table_active && (nc_panel_zoom==11 || nc_panel_zoom==12) &&
           y>=3*ui.ch && y<(f->rows-2)*ui.ch;
}
int nc_gui_contact(int *x,int *y,uint64_t *id,int *line,int *direct) {
    if (!ui.contact) return 0;
    *x=ui.contactX; *y=ui.contactY; *id=ui.finger; *line=ui.ch;
    *direct=ui.contact==1 && nc_direct_at(*x,*y);
    return ui.contact;
}
void nc_gui_feedback(int x,int y) {
    SDL_Rect dirty[2];
    int n=0;
    if (ui.feedback.w) dirty[n++]=ui.feedback;
    ui.feedback=(SDL_Rect){0,0,0,0};
    if (x>=0 && y>=0 && ui.cw>0 && ui.ch>0) {
        int col=x/ui.cw, row=y/ui.ch;
        const NcFrame *f=ui.frame;
        int r=SDL_max(9,ui.ch);
        SDL_Rect box={x-r,y-r,2*r+1,2*r+1};
        if (f && !f->failed && col<f->cols && row<f->rows) {
            unsigned pill=f->cells[row*f->cols+col].pill;
            if (pill && pill<=f->pillCount) {
                NcPillBox b=nc_pill_box(f->pills+pill-1);
                box=(SDL_Rect){b.x,b.y,b.w,b.h};
            }
        }
        SDL_Rect bounds={0,0,ui.px,ui.py};
        if (SDL_GetRectIntersection(&box,&bounds,&ui.feedback)) dirty[n++]=ui.feedback;
    }
    if (!n || !ui.window || !ui.canvas) return;
    SDL_Surface *dest=SDL_GetWindowSurface(ui.window);
    if (dest && dest==ui.window_surface) nc_blit_window(dest,dirty,n);
    else ui.window_dirty=1;
}
static int nc_dispatch(SDL_Event e,char *out,int *x,int *y);
int nc_gui_pointer(int action,int px,int py,int *x,int *y) {
    if (action==1 && fling.stopping) return 0;
    if (action==8) {
        fling.axis=1;
        nc_view_scroll(ui.view.scroll+px,0);
        return 0;
    }
    if (action==2 || action==3) {
        fling.axis=2;
        if (fling.kind>0) return nc_fling_vertical(action==2?-3:3,x,y);
    }
    if (action==7) {
        ui.press=ui.select=brush.stroke=brush.pan=0;
        if (ui.drag) return 1214;
        if (ui.held) { nc_grip_release(1); return 1219; }
        return 0;
    }
    if (ui.px<=0 || ui.py<=0) return 0;
    /* Route a completed finger tap on Quit through the normal close
       request, including unsaved work and SSH guards. Some phone screens
       leave a fraction of a grid cell after the bottom or right edge. */
    const NcFrame *f=ui.frame;
    if (action==1 && f && !f->failed && !f->dialog.w && !ui.keyboard &&
        f->cols==ui.cols && f->rows==ui.rows && ui.cw>0 && ui.ch>0 &&
        px>=0 && px<ui.px && py>=0 && py<ui.py) {
        int col=SDL_min(px/ui.cw,f->cols-1);
        int row=SDL_min(py/ui.ch,f->rows-1);
        if (f->cells[row*f->cols+col].quit) {
            ui.press=ui.select=0;
            *x=col; *y=row;
            return 1521;
        }
    }
    float fx=px+0.5f, fy=py+0.5f;
    SDL_Event e;
    SDL_zero(e);
    if (action==2 || action==3) {
        e.type=SDL_EVENT_MOUSE_WHEEL;
        e.wheel.mouse_x=fx; e.wheel.mouse_y=fy;
        e.wheel.y=action==2?1.f:-1.f;
    } else if (action==5) {
        e.type=SDL_EVENT_MOUSE_MOTION;
        e.motion.x=fx; e.motion.y=fy; e.motion.state=SDL_BUTTON_LMASK;
    } else {
        e.type=action==6?SDL_EVENT_MOUSE_BUTTON_UP:SDL_EVENT_MOUSE_BUTTON_DOWN;
        e.button.button=SDL_BUTTON_LEFT; e.button.down=action!=6;
        e.button.clicks=1; e.button.x=fx; e.button.y=fy;
    }
    char unused[8]={0};
    int key=nc_dispatch(e,unused,x,y);
    /* A confirmed tap goes through the same handlers as one mouse click.
       Cells activate on release, while buttons already consumed the press. */
    if (action==1 && !key && ui.press) {
        e.type=SDL_EVENT_MOUSE_BUTTON_UP;
        e.button.down=false;
        key=nc_dispatch(e,unused,x,y);
    }
    return key;
}
int nc_gui_event(int wait,char *out,int *x,int *y) {
    ui.contact=0;
    if (SDL_GetAtomicInt(&nc_preview.ready)) {
        unsigned id=nc_preview_collect();
        if (id && ui.frame && nc_seen.valid) {
            /* Both cells can occur in either pane. Repaint only these. */
            for (int i=0;i<nc_seen.rows*nc_seen.cols;i++)
                if (nc_seen.cells[i].appIcon==id) nc_seen.cells[i].appIcon=0;
            nc_present(ui.frame);
        } else nc_preview_schedule(ui.frame);
    }
    if (nc_collect_picture()) return 1201;
    if (nc_paint_tick(&wait)) return 1205;
    int next=nc_next_text(out);
    if (next) return next;
    SDL_Event e;
#ifdef NC_SDL_TEST
    if (getenv("LMX_SDL_EDITOR")) nc_test_shared();
    else nc_test_drive();
#endif
    nc_motion_tick(&wait);
    nc_fling_wait(&wait);
    if (!SDL_WaitEventTimeout(&e,wait)) return nc_fling_tick(x,y);
    switch (e.type) {
    case SDL_EVENT_FINGER_DOWN: ui.contact=1; break;
    case SDL_EVENT_FINGER_MOTION: ui.contact=2; break;
    case SDL_EVENT_FINGER_UP: ui.contact=3; break;
    case SDL_EVENT_FINGER_CANCELED: ui.contact=4; break;
    case SDL_EVENT_WINDOW_FOCUS_LOST:
    case SDL_EVENT_WINDOW_RESIZED:
    case SDL_EVENT_WINDOW_PIXEL_SIZE_CHANGED:
        ui.contact=5; break;
    }
    if (ui.contact==5) ui.view.drag=0;
    if (ui.contact==5 || e.type==SDL_EVENT_KEY_DOWN || e.type==SDL_EVENT_TEXT_INPUT ||
        e.type==SDL_EVENT_MOUSE_WHEEL || e.type==SDL_EVENT_MOUSE_BUTTON_DOWN ||
        e.type==SDL_EVENT_WINDOW_HIDDEN || e.type==SDL_EVENT_DID_ENTER_BACKGROUND) {
        int stopClick=fling.speed && e.type==SDL_EVENT_MOUSE_BUTTON_DOWN;
        nc_fling_stop();
        if (stopClick) { ui.press=ui.select=0; return 0; }
    }
    int consumed=nc_view_mouse(&e,x,y);
    if (consumed) {
        nc_fling_stop();
        ui.contact=5;
        return consumed==1?0:consumed;
    }
    /* Physical mouse events still go through nc_dispatch. Expose only
       their hold/release state to the same LMX key timer as finger input. */
    if (e.type==SDL_EVENT_MOUSE_BUTTON_DOWN && e.button.button==SDL_BUTTON_LEFT) {
        ui.contact=6;
        ui.contactX=(int)e.button.x;
        ui.contactY=(int)e.button.y;
    } else if (e.type==SDL_EVENT_MOUSE_MOTION) {
        ui.contact=(e.motion.state&SDL_BUTTON_LMASK)?7:8;
        ui.contactX=(int)e.motion.x;
        ui.contactY=(int)e.motion.y;
    } else if ((e.type==SDL_EVENT_MOUSE_BUTTON_UP && e.button.button==SDL_BUTTON_LEFT) ||
               e.type==SDL_EVENT_WINDOW_MOUSE_LEAVE) ui.contact=8;
    if (ui.contact>0 && ui.contact<5) {
        ui.finger=e.tfinger.fingerID;
        int px=nc_finger_pixel(e.tfinger.x,ui.view.width);
        int py=nc_finger_pixel(e.tfinger.y,ui.view.height);
        /* A braking press can become another drag, never an accidental
           page jump, soft key, file selection or button activation. */
        consumed=ui.contact==1 && fling.speed ? 0 :
            nc_view_drag(ui.contact,px,py,2,ui.finger,x,y);
        if (consumed) {
            nc_fling_stop();
            ui.contact=5;
            return consumed==1?0:consumed;
        }
        ui.contactX=px-nc_view_origin();
        ui.contactY=py;
        nc_fling_sample(ui.contact,px,py,e.tfinger.timestamp);
        return 0;
    }
    return nc_dispatch(e,out,x,y);
}
static int nc_dispatch(SDL_Event e,char *out,int *x,int *y) {
    /* A dialog owns pointer input, even if a calculator key or a
       draggable splitter lies under it. Outside clicks are inert. */
    const NcFrame *modal=ui.frame;
    if (modal && !modal->failed && modal->dialog.w) {
        if (e.type==SDL_EVENT_MOUSE_MOTION || e.type==SDL_EVENT_MOUSE_BUTTON_UP ||
            e.type==SDL_EVENT_MOUSE_WHEEL || e.type==SDL_EVENT_MOUSE_BUTTON_DOWN) {
            ui.select=ui.press=0;
            if (e.type==SDL_EVENT_MOUSE_WHEEL && e.wheel.y) {
                if (modal->dialogInput && (!nc_hit(e.wheel.mouse_x,e.wheel.mouse_y,x,y) ||
                    !nc_dialog_contains(modal,*x,*y))) return 0;
                float dy=e.wheel.direction==SDL_MOUSEWHEEL_FLIPPED?-e.wheel.y:e.wheel.y;
                return nc_wheel_key((dy>0)-(dy<0));
            }
            if (e.type!=SDL_EVENT_MOUSE_BUTTON_DOWN || e.button.button!=SDL_BUTTON_LEFT ||
                !nc_hit(e.button.x,e.button.y,x,y) || *x>=modal->cols || *y>=modal->rows) return 0;
            if (modal->dialogInput) {
                if (nc_dialog_contains(modal,*x,*y)) return 1202;
                int key=nc_gui_key_at((int)e.button.x,(int)e.button.y);
                return key>0?key:0;
            }
            if (modal->dialogList) return 1202;
            unsigned id=modal->cells[*y*modal->cols+*x].pill;
            if (id<=modal->dialogPills || id>modal->pillCount) return 0;
            int px=(int)e.button.x;
            int py=(int)e.button.y;
            return nc_pill_inside(nc_pill_box(modal->pills+id-1),px,py)?1202:0;
        }
    }
    int grip=nc_grip_event(&e,x,y);
    if (grip>=0) return grip;
    if (brush.active && ui.select!=1 && !(SDL_GetModState()&SDL_KMOD_SHIFT) && (e.type==SDL_EVENT_MOUSE_MOTION || e.type==SDL_EVENT_MOUSE_WHEEL ||
                         e.type==SDL_EVENT_MOUSE_BUTTON_DOWN || e.type==SDL_EVENT_MOUSE_BUTTON_UP))
        return nc_paint_mouse(&e,x,y);
    switch (e.type) {
    case SDL_EVENT_QUIT: case SDL_EVENT_WINDOW_CLOSE_REQUESTED: return 1521;
    case SDL_EVENT_KEYMAP_CHANGED: case SDL_EVENT_LOCALE_CHANGED:
    case SDL_EVENT_KEYBOARD_ADDED: case SDL_EVENT_KEYBOARD_REMOVED:
    case SDL_EVENT_WINDOW_FOCUS_GAINED:
        nc_key_invalidate();
        ui.canvas_fresh=ui.window_dirty=1;
        nc_repaint();
        return ui.keyboard?1201:0;
    case SDL_EVENT_WINDOW_SHOWN: case SDL_EVENT_WINDOW_RESTORED:
        ui.canvas_fresh=ui.window_dirty=1;
        nc_repaint();
        break;
    case SDL_EVENT_SCREEN_KEYBOARD_SHOWN:
        /* The Android IME must stay closed: Commander types through Klava. */
        nc_hide_keyboard(); break;
    case SDL_EVENT_WINDOW_DISPLAY_SCALE_CHANGED:
        return nc_zoom(ui.height);
    case SDL_EVENT_DISPLAY_ORIENTATION: case SDL_EVENT_DISPLAY_CURRENT_MODE_CHANGED:
        return e.display.displayID==SDL_GetDisplayForWindow(ui.window)?1201:0;
    case SDL_EVENT_WINDOW_ENTER_FULLSCREEN: case SDL_EVENT_WINDOW_LEAVE_FULLSCREEN:
    case SDL_EVENT_WINDOW_DISPLAY_CHANGED:
    case SDL_EVENT_WINDOW_RESIZED: case SDL_EVENT_WINDOW_PIXEL_SIZE_CHANGED:
        return nc_size()?1201:0;
    case SDL_EVENT_WINDOW_EXPOSED:
        ui.canvas_fresh=ui.window_dirty=1;
        nc_repaint();
        break;
    case SDL_EVENT_WINDOW_MOUSE_LEAVE:
        if (ui.hot) { ui.hot=0; nc_repaint(); }
        break;
    case SDL_EVENT_WINDOW_FOCUS_LOST:
        ui.hot=0;
        if (ui.drag) return 1214;
        if (ui.held) { nc_grip_release(1); return 1219; }
        brush.stroke=brush.pan=0;
        free(ui.editing); ui.editing=NULL;
        ui.press=ui.select=0; SDL_SetCursor(SDL_GetDefaultCursor()); nc_repaint();
        return ui.keyboard?1525:0;
    case SDL_EVENT_KEY_DOWN: return nc_key_event(&e.key,out);
    case SDL_EVENT_TEXT_EDITING:
        free(ui.editing);
        ui.editing=e.edit.text && *e.edit.text?strdup(e.edit.text):NULL;
        ui.editStart=e.edit.start; ui.editLength=e.edit.length;
        ui.press=ui.select=0;
        nc_repaint(); break;
    case SDL_EVENT_TEXT_INPUT:
        free(ui.editing); ui.editing=NULL;
        ui.press=ui.select=0;
        return nc_queue(e.text.text,out);
    case SDL_EVENT_MOUSE_WHEEL: {
        float dy=e.wheel.direction==SDL_MOUSEWHEEL_FLIPPED?-e.wheel.y:e.wheel.y;
        if (!dy || nc_key_hit(e.wheel.mouse_x,e.wheel.mouse_y)) break;
        if (SDL_GetModState()&SDL_KMOD_CTRL) {
            if (nc_panel_zoom && nc_table_active) return dy>0 ? 1821 : 1822;
            return nc_zoom(ui.height+(dy>0?1:-1));
        }
        if (nc_hit(e.wheel.mouse_x,e.wheel.mouse_y,x,y)) return nc_wheel_key((dy>0)-(dy<0));
        break;
    }
    case SDL_EVENT_MOUSE_BUTTON_DOWN:
        if (e.button.button==SDL_BUTTON_RIGHT && ui.panels && !ui.editor &&
            !nc_key_hit(e.button.x,e.button.y) && nc_hit(e.button.x,e.button.y,x,y)) {
            ui.press=ui.select=0;
            return 1568; /* row menu at the pointer, without activating the file */
        }
        if (e.button.button==SDL_BUTTON_LEFT && nc_hit(e.button.x,e.button.y,x,y)) {
            ui.press=ui.select=0;
            if ((SDL_GetModState()&SDL_KMOD_SHIFT) && ui.frame && !ui.frame->failed && ui.frame->cols==ui.cols && *y<ui.frame->rows) {
                nc_select_start(ui.frame,*x,*y);
                ui.select=1;
                nc_repaint();
                break;
            }
            int hit=nc_key_hit(e.button.x,e.button.y);
            if (hit>0) return hit;
            if (hit<0) break;
            if (nc_launcher_at(ui.frame,*x,*y)) { ui.select=0; return 1526; }
            const NcFrame *frame=ui.frame;
            if (frame && !frame->failed && *x<frame->cols && *y<frame->rows) {
                const NcCell *target=frame->cells+*y*frame->cols+*x;
                if (target->pill) {
                    int px=(int)e.button.x;
                    int py=(int)e.button.y;
                    if (!nc_pill_inside(nc_pill_box(frame->pills+target->pill-1),px,py)) break;
                }
                int role=target->role;
                if (role==NC_NAV_TOP && *y+1<frame->rows) {
                    role=frame->cells[(*y+1)*frame->cols+*x].role;
                    if (role==NC_KEY_BUTTON && nc_launcher_at(frame,*x,*y+1)) {
                        ++*y;
                        ui.press=ui.select=0;
                        return 1526;
                    }
                    if (role<NC_NAV || role>NC_NAV_MISS) break;
                    ++*y;
                }
                if (role==NC_NAV_FOCUS || role==NC_NAV_HINT || role==NC_NAV_MISS) role=NC_NAV+5;
                if (role>NC_NAV && role<=NC_NAV_OFF+8) {
                    ui.press=ui.select=0;
                    if (role>=NC_NAV_OFF) break;
                    return NC_NAV_TAP+role-NC_NAV;
                }
            }
            if (nc_table_active && (SDL_GetModState()&SDL_KMOD_CTRL)) return 1817;
            if (nc_table_active && e.button.clicks==2) return 1818;
            if (frame && !frame->failed && frame->cols==ui.cols && *y<frame->rows &&
                !nc_table_active && !frame->cells[*y*frame->cols+*x].pill && e.button.clicks<2) {
                nc_select_start(frame,*x,*y);
                ui.press=1;
                break;
            }
            return 1202;
        }
        break;
    case SDL_EVENT_MOUSE_MOTION:
        if (!nc_hit(e.motion.x,e.motion.y,x,y)) break;
        SDL_SetCursor(nc_hover_cursor(*x,*y));
        if (nc_panel_zoom>=11 && nc_table_active && !ui.select && (e.motion.state & SDL_BUTTON_LMASK)) return 1823;
        if (ui.press && *y*ui.cols+*x!=ui.anchor && (e.motion.state & SDL_BUTTON_LMASK)) {
            ui.press=0; ui.select=1;
        }
        if (ui.select==1) {
            ui.extent=*y*ui.cols+*x;
            nc_repaint();
        }
        break;
    case SDL_EVENT_MOUSE_BUTTON_UP:
        if (ui.press && e.button.button==SDL_BUTTON_LEFT) {
            ui.press=0; *x=ui.anchor%ui.cols; *y=ui.anchor/ui.cols;
            return 1202;
        }
        if (ui.select==1) { ui.select=2; nc_copy(); }
        break;
    }
    return 0;
}
