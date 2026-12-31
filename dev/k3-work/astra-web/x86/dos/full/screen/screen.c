/* One LMX translation, two devices. This unit sees the same final NcFrame
   as the VT port, with navigation, text selection and child frames merged. */
#define LMX_DOS_BACKEND
#include "port_console.h"
#include "unicode.h"
#include "font.h"
#include <pc.h>
#include <keys.h>
#include <bios.h>
#include <dpmi.h>
#include <sys/movedata.h>
#include <sys/exceptn.h>
#include <sched.h>
#include <time.h>
#ifdef LMX_DOS_VIDEO
#include "../../video/video.h"
#endif

int nc_raw;
typedef struct { unsigned char glyph,ink; } Cell;
static struct {
    int w,h,ctrl,failed,vga,font866;
    const unsigned short *input;
    unsigned char font[256][16];
    unsigned char colors[256];
    Cell *frame;
#ifndef LMX_DOS_VIDEO
    Cell *original;
    int shape,blink;
    unsigned char blue[3];
#endif
    struct {
        int found,sel,seg,bytes,x,y,rawx,rawy,down,shown,wheel;
    } mouse;
} dos;
#include "drawing.h"
#include "audio/sb.h"
#include "audio/player.h"

/* The default VGA font lacks Cyrillic and many Commander key labels. Save
   the current VGA plane and supplement only the non-ASCII slots we need.
   The VESA renderer captures this same font before switching video modes. */
static unsigned char indexed(int port,int index) {
    outportb(port,index);
    return inportb(port+1);
}
static void font_plane(int restore) {
    unsigned char seq=inportb(0x3c4), gc=inportb(0x3ce);
    unsigned char map=indexed(0x3c4,3),mask=indexed(0x3c4,2),mode=indexed(0x3c4,4);
    unsigned char read=indexed(0x3ce,4),write=indexed(0x3ce,5),misc=indexed(0x3ce,6);
    if (!(map&63)) {
        outportw(0x3c4,0x0402);
        outportw(0x3c4,0x0604);
        outportw(0x3ce,0x0204);
        outportw(0x3ce,0x0005);
        outportw(0x3ce,0x0406);
        for (int i=1;i<256;i++) {
            if (!fallback[i].code || (dos.input==cp866 && i>=128 && i<=241)) continue;
            unsigned long offset=0xa0000UL+(unsigned)i*32;
            if (!restore) dosmemget(offset,16,dos.font[i]);
            dosmemput(restore ? dos.font[i] : fallback[i].glyph,16,offset);
        }
        outportw(0x3ce,(misc<<8)|6);
        outportw(0x3ce,(write<<8)|5);
        outportw(0x3ce,(read<<8)|4);
        outportw(0x3c4,(mode<<8)|4);
        outportw(0x3c4,(mask<<8)|2);
        dos.font866=!restore;
    }
    outportb(0x3c4,seq);
    outportb(0x3ce,gc);
}
static void prepare_font(void) {
    __dpmi_regs r={0};
    dos.input=cp437;
    r.x.ax=0x6601;
    if (!__dpmi_int(0x21,&r) && !(r.x.flags&1) && r.x.bx==866) dos.input=cp866;
    r.x.ax=0x1a00;
    if (__dpmi_int(0x10,&r) || r.h.al!=0x1a || r.h.bl!=8) return;
    r.x.ax=0x0f00;
    if (__dpmi_int(0x10,&r) || (r.h.al&127)!=3) return;
    dos.vga=1;
    unsigned char height[2];
    dosmemget(0x485,2,height);
    if (height[0]==16 && !height[1]) font_plane(0);
}
#ifndef LMX_DOS_VIDEO
static void text_controls(int restore) {
    __dpmi_regs r={0};
    if (!restore) {
        r.x.ax=0x0f00;
        __dpmi_int(0x10,&r);
        r.x.ax=0x0300;
        __dpmi_int(0x10,&r);
        dos.shape=r.x.cx;
    }
    r.x.ax=0x0100;
    r.x.cx=restore?dos.shape:0x2000;
    __dpmi_int(0x10,&r);
    if (!dos.vga) return;
    if (!restore) {
        r.x.ax=0x1015; r.x.bx=1;
        __dpmi_int(0x10,&r);
        dos.blue[0]=r.h.dh; dos.blue[1]=r.h.ch; dos.blue[2]=r.h.cl;
        /* Attribute bit 7 selects a bright background, not blinking text. */
        (void)inportb(0x3da);
        outportb(0x3c0,0x30);
        dos.blink=(inportb(0x3c1)>>3)&1;
        (void)inportb(0x3da);
        outportb(0x3c0,0x20);
    }
    r.x.ax=0x1003; r.x.bx=restore?dos.blink:0;
    __dpmi_int(0x10,&r);
    r.x.ax=0x1010; r.x.bx=1;
    r.h.dh=restore?dos.blue[0]:0; r.h.ch=restore?dos.blue[1]:0;
    r.h.cl=restore?dos.blue[2]:32;
    __dpmi_int(0x10,&r);
}
#endif

static int glyph(NcRune u) {
    if (u<128) return u<32?' ':u;
    if (dos.font866) {
        if (u>=0x410 && u<0x440) return 128+u-0x410;
        if (u>=0x440 && u<0x450) return 224+u-0x440;
        if (u==0x401 || u==0x451) return 240+(u==0x451);
        for (int i=1;i<32;i++) if (fallback[i].code==u) return i;
        for (int i=242;i<256;i++) if (fallback[i].code==u) return i;
        for (int i=176;i<224;i++) if (cp866[i-128]==u) return i;
    } else {
        for (int i=0;i<128;i++) if (dos.input[i]==u) return i+128;
    }
    switch (u) {
    case 0x25b6: return 16;
    case 0x25c0: return 17;
    case 0x2191: return 24;
    case 0x2193: return 25;
    case 0x2192: return 26;
    case 0x2190: return 27;
    case 0x23b5: case 0x2423: case 0x25ad: return '_';
    case 0x2397: case 0x21de: case 0x00ab: return '<';
    case 0x2398: case 0x21df: case 0x00bb: return '>';
    case 0x1f50d: case 0x1f50e: case 0x2315: return dos.font866?248:'?';
    case 0x1f4c1: return '+';
    case 0x1f4f7: return '@';
    case 0x1f514: return '!';
    case 0x2699: return '*';
    case 0x2013: case 0x2014: case 0x2212: return '-';
    case 0xa0: return ' ';
    case 0x2026: return '.';
    }
    /* Accent fallback only affects the visible label. Typed and selected
       text keeps every byte, including combining marks. */
    if (u>=192 && u<256)
        return "AAAAAAACEEEEIIIIDNOOOOOxOUUUUYPSaaaaaaaceeeeiiiidnooooo/ouuuuypy"[u-192];
    return '?';
}
static int colour(unsigned rgb) {
    static const unsigned char ansi[]={0,4,2,6,1,5,3,7,8,12,10,14,9,13,11,15};
    if (rgb>=NC_INDEX) return ansi[rgb&15];
    if (rgb==NC_BLUE) return 1;
    if (rgb==0xffaa00) return 6;
    if (rgb==0xaa55ff) return 13;
    unsigned r=rgb>>16,g=(rgb>>8)&255,b=rgb&255;
    if (r==g && g==b) return r<64?0:r<128?8:r<224?7:15;
    return (r>=128?4:0)|(g>=128?2:0)|(b>=128?1:0)|
           (r>=221 || g>=221 || b>=221?8:0);
}
static unsigned char attribute(int role,int light) {
    NcInk ink=nc_ink(role,light);
    int fg=colour(ink.fg),bg=colour(ink.bg);
#ifndef LMX_DOS_VIDEO
    if (!dos.vga) bg&=7;
#endif
    if (fg==bg) fg=bg&8?0:15;
    return (unsigned char)(fg|(bg<<4));
}

/* Preserve any resident mouse driver before changing screen modes.
   The program draws its own cursor. It never asks a text-only mouse
   driver to write a sprite into a VBE bank. */
static void save_mouse(void) {
    __dpmi_raddr addr;
    if (__dpmi_get_real_mode_interrupt_vector(0x33,&addr) ||
        (!addr.segment && !addr.offset16)) return;
    __dpmi_regs r={0};
    r.x.ax=0x15;
    if (__dpmi_int(0x33,&r)) return;
    dos.mouse.found=1;
    if (!r.x.bx) return;
    dos.mouse.bytes=r.x.bx;
    dos.mouse.seg=__dpmi_allocate_dos_memory((r.x.bx+15)/16,&dos.mouse.sel);
    if (dos.mouse.seg<0) { dos.mouse.found=0; return; }
    r.x.ax=0x16;
    r.x.es=dos.mouse.seg;
    r.x.dx=0;
    if (__dpmi_int(0x33,&r)) {
        __dpmi_free_dos_memory(dos.mouse.sel);
        dos.mouse.seg=dos.mouse.found=0;
    }
}
static void start_mouse(void) {
    __dpmi_regs r={0};
    dos.mouse.x=dos.mouse.y=-1;
    if (!dos.mouse.found) return;
    if (__dpmi_int(0x33,&r) || r.x.ax!=0xffff) { dos.mouse.found=0; return; }
    /* CuteMouse WheelAPI: only interpret BH after a positive capability check. */
    r.x.ax=0x11;
    dos.mouse.wheel=!__dpmi_int(0x33,&r) && r.x.ax==0x574d && (r.x.cx&1);
    for (int axis=0;axis<2;axis++) {
        r.x.ax=7+axis;
        r.x.cx=0;
        r.x.dx=axis?dos.h*DOS_CH-1:dos.w*DOS_CW-1;
#ifndef LMX_DOS_VIDEO
        r.x.dx=(axis?dos.h:dos.w)*8-1;
#endif
        __dpmi_int(0x33,&r);
    }
}
static void restore_mouse(void) {
    __dpmi_regs r={0};
    if (dos.mouse.seg>0) {
        r.x.ax=0x17;
        r.x.es=dos.mouse.seg;
        r.x.bx=dos.mouse.bytes;
        __dpmi_int(0x33,&r);
        __dpmi_free_dos_memory(dos.mouse.sel);
    } else if (dos.mouse.found) __dpmi_int(0x33,&r);
}
static int dos_phase=-1;
static void show(void) {
    NcBusyCell dots[8];
    int count=nc_busy_cells(dos_phase,dos.w,dos.h,dots);
#ifndef LMX_DOS_VIDEO
    Cell save[8];
    for (int i=0;i<count;i++) {
        int at=dots[i].y*dos.w+dots[i].x;
        save[i]=dos.frame[at];
        dos.frame[at]=(Cell){7,0x10|colour(dots[i].ink)};
    }
#endif
    Cell *p=dos.mouse.shown ? dos.frame+dos.mouse.y*dos.w+dos.mouse.x : NULL;
    if (p) p->ink^=0x77;
#ifdef LMX_DOS_VIDEO
    for (int y=0;y<dos.h;y++) for (int x=0;x<dos.w;x++) {
        Cell cell=dos.frame[y*dos.w+x];
        lmx_video_cell(x,y,cell.glyph,cell.ink);
    }
    overlays();
    for (int i=0;i<count;i++)
        lmx_video_cell(dots[i].x,dots[i].y,7,0x10|colour(dots[i].ink));
    if (!lmx_video_present()) dos.failed=1;
#else
    ScreenUpdate(dos.frame);
#endif
    if (p) p->ink^=0x77;
#ifndef LMX_DOS_VIDEO
    for (int i=0;i<count;i++) dos.frame[dots[i].y*dos.w+dots[i].x]=save[i];
#endif
}
void nc_dos_busy(int phase) {
    dos_phase=phase;
    if (nc_raw && dos.frame) show();
}
void nc_dos_present(const NcFrame *f) {
    if (!nc_raw || f->failed || !f->cells || f->cols!=dos.w || f->rows!=dos.h) return;
    for (int i=0;i<dos.w*dos.h;i++) {
        const NcCell *p=&f->cells[i];
        NcRune u=' ';
        if (p->len && p->width && nc_decode(&u,f->text+p->off,p->len,NULL)>4) u='?';
        unsigned char role=nc_nav_ink(p);
        unsigned char ink=f->light?attribute(role,1):dos.colors[role];
        if (f->y>=0 && f->x>=0 && i==f->y*dos.w+f->x) ink=0xe0;
        dos.frame[i]=(Cell){glyph(u),ink};
    }
    drawn=pending;
    pending=(DosViews){0};
#ifndef LMX_DOS_VIDEO
    overlays();
#endif
    show();
}
int nc_geometry(int *width,int *height) {
    if (!nc_raw) return 0;
    *width=dos.w; *height=dos.h;
    return 1;
}
void nc_restore(void) {
    if (!nc_raw) return;
    nc_raw=0;
    /* COMSPEC and external programs borrow the display. Release the
       physical ports, but leave open documents and the undo buffer alone. */
    sb_shutdown();
    pending=drawn=(DosViews){0};
    brush.stroke=brush.pan=0;
#ifdef LMX_DOS_VIDEO
    lmx_video_close();
#else
    if (dos.original) {
        ScreenUpdate(dos.original);
        text_controls(1);
        free(dos.original);
    }
#endif
    if (dos.font866) font_plane(1);
    restore_mouse();
    __djgpp_set_ctrl_c(dos.ctrl);
    free(dos.frame);
    memset(&dos,0,sizeof dos);
}
static void finish_console(void) {
    nc_restore();
    nc_paint_end();
    nc_picture_close();
    nc_math_close();
}
int nc_capture(void) {
    static int registered;
    if (nc_raw) return 0;
    if (!registered && atexit(finish_console)) return 0;
    registered=1;
    nc_raw=1;
    dos.ctrl=__djgpp_set_ctrl_c(0);
    save_mouse();
    prepare_font();
#ifdef LMX_DOS_VIDEO
    if (!lmx_video_open(0,0)) goto failed;
    dos.w=(int)lmx_video_cols();
    dos.h=(int)lmx_video_rows();
#else
    dos.w=ScreenCols();
    dos.h=ScreenRows();
#endif
    if (dos.w<40 || dos.w>256 || dos.h<12 || dos.h>100) goto failed;
    size_t bytes=(size_t)dos.w*dos.h*sizeof(Cell);
    dos.frame=calloc(1,bytes);
    if (!dos.frame) goto failed;
#ifndef LMX_DOS_VIDEO
    dos.original=malloc(bytes);
    if (!dos.original) goto failed;
    ScreenRetrieve(dos.original);
    text_controls(0);
#endif
    for (int i=0;i<256;i++) dos.colors[i]=attribute(i,0);
    start_mouse();
    return 1;
failed:
    nc_restore();
    return 0;
}

/* Enhanced BIOS keys use a prefix distinct from their numeric keypad
   counterparts. After normalisation both carry the same Commander event. */
static int translate(int key,int flags,char *text) {
    int shift=flags&3,ctrl=flags&4;
    if (key>=0x200 && key<=0x2ff) key-=0x100;
    if (key>=K_F1 && key<=K_F10) return 1001+key-K_F1;
    if (key==K_F11 || key==K_F12) return 1011+key-K_F11;
    if (key==K_Alt_F1 || key==K_Alt_F2) return 1501+key-K_Alt_F1;
    if (key==K_Shift_F10) return 1513;
    if (key>=K_Alt_Q && key<=K_Alt_P) return 1300+"qwertyuiop"[key-K_Alt_Q];
    if (key>=K_Alt_A && key<=K_Alt_L) return 1300+"asdfghjkl"[key-K_Alt_A];
    if (key>=K_Alt_Z && key<=K_Alt_M) return 1300+"zxcvbnm"[key-K_Alt_Z];
    int move=0;
    switch (key) {
        case 0x194: return shift?1512:1511; /* Ctrl+Tab */
        case K_BackTab: return ctrl?1512:1111;
        case K_Tab: return ctrl?(shift?1512:1511):(shift?1111:9);
        case K_Alt_Return: case K_Alt_Enter: return 1510;
        case K_Return: case K_LineFeed:
            if (ctrl || key==K_LineFeed) return shift?1534:1533;
            return shift?1813:13;
        case K_Control_Backspace: return 8;
        case K_Control_Up: return 1215;
        case K_Control_Down: return 1216;
        case K_Control_Left: return 1217;
        case K_Control_Right: return 1218;
        case K_Control_Home: return 1112;
        case K_Control_End: return 1113;
        case K_Control_Insert: return shift?1532:1531;
        case K_Control_PageUp: return 1538;
        case K_Control_PageDown: return 1539;
        case K_Up: move=1101; break;
        case K_Down: move=1102; break;
        case K_PageUp: move=1103; break;
        case K_PageDown: move=1104; break;
        case K_Home: move=1105; break;
        case K_End: move=1106; break;
        case K_Left: move=1107; break;
        case K_Right: move=1108; break;
        case K_Insert: return shift?22:1109;
        case K_Delete: return 1110;
        case K_Control_F: return shift?1535:6;
        case K_Control_LBracket: return ctrl?1536:27;
        case K_Control_RBracket: return ctrl?1537:29;
    }
    if (move) return move+(shift?700:0);
    if (key<0 || key>255) return 0;
    if (key<32) return key;
    NcRune rune=key<128?(unsigned)key:dos.input[key-128];
    size_t n=nc_encode(text,rune,NULL);
    if (n>4) return 0;
    text[n]=0;
    return 2000;
}
static int pointer(int *x,int *y) {
    if (!dos.mouse.found) return 0;
    __dpmi_regs r={0};
    r.x.ax=3;
    if (__dpmi_int(0x33,&r)) return 0;
    int rawx=r.x.cx,rawy=r.x.dx;
#ifndef LMX_DOS_VIDEO
    rawx/=8; rawy/=4;
#endif
    int px=rawx/DOS_CW,py=rawy/DOS_CH,down=r.x.bx&7;
    if (px>=dos.w || py>=dos.h) return 0;
    int moved=dos.mouse.x!=px || dos.mouse.y!=py;
    int prev=dos.mouse.down;
    dos.mouse.down=down;
    if (moved && dos.mouse.x>=0) dos.mouse.shown=1;
    int motion=dos.mouse.rawx!=rawx || dos.mouse.rawy!=rawy;
    dos.mouse.x=px; dos.mouse.y=py;
    dos.mouse.rawx=rawx; dos.mouse.rawy=rawy;
    int wheel=dos.mouse.wheel?-(signed char)r.h.bh:0;
    int paint=paint_event(rawx,rawy,down,prev,motion,wheel);
    if (paint>=0) { *x=px; *y=py; return paint; }
    if (wheel) { *x=px; *y=py; return nc_wheel_key(wheel); }
    if (drawn.image.w || drawn.graph.w) moved=motion;
    if (!down && !prev) {
        if (moved && dos.mouse.shown) show();
        return 0;
    }
    *x=px; *y=py;
    dos.mouse.shown=1;
    if ((prev&1) && !(down&1)) return 1212;
    if ((down&2) && !(prev&2)) return 1513;
    if ((down&1) && !(prev&1)) return 1202;
    return (down&1) && moved?1211:0;
}
int nc_dos_event(int wait,char *text,int *x,int *y) {
    if (nc_paint_tick(&wait)) return 1205;
    uclock_t started=uclock();
    uclock_t limit=wait>0?((uclock_t)wait*UCLOCKS_PER_SEC+999)/1000:0;
    for (;;) {
        if (!nc_raw || dos.failed) return -1;
        if (kbhit()) {
            int flags=bioskey(2);
            int key=getxkey();
            dos.mouse.shown=0;
            int result=translate(key,flags,text);
            if (result) return result;
        }
        int action=pointer(x,y);
        if (action) return action;
        uclock_t now=uclock();
        if (wait>=0 && (now<started || now-started>=limit)) return 0;
        sched_yield();
    }
}
