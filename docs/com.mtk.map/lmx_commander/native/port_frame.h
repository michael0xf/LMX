#ifndef NC_PORT_FRAME_H
#define NC_PORT_FRAME_H
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include "port_busy.h"

/* One frame per Commander. Offsets survive arena growth. Empty cells are
   spaces, width zero belongs to the preceding double-width character. */
typedef struct { unsigned off; unsigned short len; unsigned char width, role, start:1, quit:1, padding:1;
    unsigned char attrs;
#if defined(NC_GUI) || defined(NC_MIRROR)
    unsigned short appIcon;
    unsigned pill,itemBox;
    unsigned fg,bg;
#endif
    int trail;
} NcCell;
typedef struct { int x,y,w,h,active,firstRow,focusRow,files; } NcPaneRect;
typedef struct { int x,y,h,top,visible,count,kind; } NcScrollTrack;
enum { NC_SCROLL_TEXT=1596, NC_SCROLL_ABOUT, NC_SCROLL_GRID };
typedef struct { int x,y,w,h,first,lines,widest,role,focus; } NcPill;
/* One box is shared by both rows. Its cells are also the hit map, so a
   modal overlay removes the covered targets through nc_frame_line. */
typedef struct { int pos,w,side,lines,number; char info[64]; } NcItemBox;
typedef struct {
#if defined(NC_GUI) || defined(NC_MIRROR)
    NcPaneRect panes[2],dialog;
    NcScrollTrack scroll[3];
    unsigned dialogPills,dialogList,dialogInput;
    int paneCount,captionCount;
    struct { int x,y,w; char *name; size_t room; } captions[2];
    NcPill *pills;
    unsigned pillCount,pillRoom;
    NcItemBox *items;
    unsigned itemCount,itemRoom;
    unsigned long long serial;
    int imageX,imageY,imageWidth,imageHeight,keypad;
#endif
    NcCell *cells;
    char *text;
    int cols, rows, light, x, y, failed, pos, role, previous;
    size_t capacity, used, room;
} NcFrame;
static NcFrame nc_frame;
static int nc_plain;

/* Standalone console clients and the GUI have no terminal key queue. */
#ifndef NC_TERM_KEYBOARD
static inline int nc_key_pending(char *out) { (void)out; return 0; }
static inline int nc_terminal_key_hit(int x,int y) { (void)x; (void)y; return 1202; }
#endif

static void nc_frame_close(void) {
#if defined(NC_GUI) || defined(NC_MIRROR)
    free(nc_frame.pills);
    free(nc_frame.items);
    for (int i=0;i<2;i++) free(nc_frame.captions[i].name);
#endif
    free(nc_frame.cells);
    free(nc_frame.text);
    memset(&nc_frame,0,sizeof nc_frame);
}
static void nc_frame_begin(int w,int h,int light) {
    NcFrame *f=&nc_frame;
    f->failed=1;
    if (w<1 || h<1 || w>4194304/h) return;
    size_t n=(size_t)w*h;
    if (n>f->capacity) {
        NcCell *p=realloc(f->cells,n*sizeof *p);
        if (!p) return;
        f->cells=p;
        f->capacity=n;
    }
#if defined(NC_GUI) || defined(NC_MIRROR)
    memset(f->scroll,0,sizeof f->scroll);
    f->imageWidth=f->imageHeight=f->keypad=f->paneCount=f->captionCount=0;
    f->pillCount=f->itemCount=f->dialog.w=f->dialogList=f->dialogInput=0;
    ++f->serial;
#endif
    f->cols=w; f->rows=h; f->light=light;
    f->x=f->y=f->previous=-1;
    f->used=0;
    for (size_t i=0;i<n;++i) f->cells[i]=(NcCell){0,0,1,40};
    f->failed=0;
}
/* Each glyph stays in the ordinary text frame for copying, TTY output
   and accessibility. A later overlay clears the covered cells' IDs. */
#ifdef NC_GUI
/* Two panes plus a modal help page. The logical page is authoritative
   for both the position and the visible amount, in rows or whole items. */
static inline void nc_scroll_track(int index,int x,int y,int h,int top,int visible,int count,int kind) {
    NcFrame *f=&nc_frame;
    if (f->failed || index<0 || index>2 || x<0 || x>=f->cols || y<0 ||
        h<1 || h>f->rows-y || visible<1 || count<=visible) return;
    if (top<0) top=0;
    if (top>count-visible) top=count-visible;
    f->scroll[index]=(NcScrollTrack){x,y,h,top,visible,count,kind};
}
static inline void nc_frame_dialog(int x,int y,int w,int h) {
    NcFrame *f=&nc_frame;
    if (f->failed || x<0 || y<0 || w<=0 || h<=0 || w>f->cols-x || h>f->rows-y) return;
    f->dialog=(NcPaneRect){x,y,w,h};
    f->dialogPills=f->pillCount;
    f->dialogInput=0;
}
static inline void nc_dialog_list(void) { nc_frame.dialogList=1; }
static inline void nc_dialog_input(void) { nc_frame.dialogInput=1; }
static inline void nc_frame_pill(int x,int y,int w,int h,int first,int lines,int widest,int ink) {
    NcFrame *f=&nc_frame;
    if (f->failed || x<0 || y<0 || w<=0 || h<=0 || w>f->cols-x || h>f->rows-y) return;
    if (f->pillCount==f->pillRoom) {
        if (f->pillRoom>=4194304U) return;
        unsigned room=f->pillRoom?f->pillRoom*2:64;
        NcPill *next=realloc(f->pills,room*sizeof *next);
        if (!next) return;
        f->pills=next;
        f->pillRoom=room;
    }
    f->pills[f->pillCount++]=(NcPill){x,y,w,h,first,lines,widest,ink%100,ink>=100};
    for (int i=0;i<h;i++)
        for (int j=0;j<w;j++) f->cells[(y+i)*f->cols+x+j].pill=f->pillCount;
}
#else
#define nc_scroll_track(index,x,y,h,top,visible,count,kind) ((void)0)
#define nc_dialog_list() ((void)0)
#define nc_dialog_input() ((void)0)
#define nc_frame_dialog(x,y,w,h) ((void)0)
#define nc_frame_pill(x,y,w,h,first,lines,widest,ink) ((void)0)
#endif
static inline void nc_frame_ink(int role) { nc_frame.role=role; }
/* Mark the cells that actually show a history label. The token travels
   with the title when SDL lifts it and is cleared by any later repaint.
   Zero is inert, including spaces between links and in modal overlays. */
static inline void nc_frame_trail(int y,int x,int width,int side,int index) {
    NcFrame *f=&nc_frame;
    if (f->failed || x<0 || x>=f->cols || y<0 || y>=f->rows || index<0) return;
    if (width>f->cols-x) width=f->cols-x;
    NcCell *cell=f->cells+y*f->cols+x;
    for (int i=0;i<width;i++) cell[i].trail=1+2*index+side;
}
/* Mark the actual painted Quit button. Covering cells with a prompt
   clears this flag through nc_frame_line just like history links. */
static inline void nc_frame_quit(int y,int x,int width) {
    NcFrame *f=&nc_frame;
    if (f->failed || x<0 || x>=f->cols || y<0 || y>=f->rows) return;
    if (width>f->cols-x) width=f->cols-x;
    for (int i=0;i<width;i++) f->cells[y*f->cols+x+i].quit=1;
}
/* A short label has a second hit row. It should not contribute an
   extra newline to the clipboard. A real empty document line still does. */
static inline void nc_frame_padding(int y,int x,int width) {
    NcFrame *f=&nc_frame;
    if (f->failed || x<0 || x>=f->cols || y<0 || y>=f->rows) return;
    if (width>f->cols-x) width=f->cols-x;
    for (int i=0;i<width;i++) f->cells[y*f->cols+x+i].padding=1;
}
static inline int nc_frame_trail_at(int x,int y) {
    const NcFrame *f=&nc_frame;
    if (f->failed || x<0 || x>=f->cols || y<0 || y>=f->rows) return -1;
    return f->cells[y*f->cols+x].trail-1;
}
#if defined(NC_GUI) && defined(__ANDROID__)
#define nc_android_icons 1
#else
#define nc_android_icons 0
#endif
#ifdef NC_GUI
#define nc_app_graphics 1
int nc_item_cells(int width);
int nc_item_tail(int width,const char *info);
static inline void nc_frame_caption(int y,int x,int w,const char *name) {
    NcFrame *f=&nc_frame;
    int i=f->captionCount;
    if (f->failed || i>=2 || x<0 || w<=0 || w>f->cols-x || y<0 || y>=f->rows || !name) return;
    size_t n=strlen(name)+1;
    if (n>f->captions[i].room) {
        char *next=realloc(f->captions[i].name,n);
        if (!next) return;
        f->captions[i].name=next;
        f->captions[i].room=n;
    }
    memcpy(f->captions[i].name,name,n);
    f->captions[i].x=x; f->captions[i].y=y; f->captions[i].w=w;
    f->captionCount++;
}
static inline void nc_frame_item(int y,int x,int w,int side,int lines,int number,const char *info) {
    NcFrame *f=&nc_frame;
    if (f->failed || x<0 || y<0 || side<1 || w<=3*side || w>f->cols-x || y>=f->rows-1) return;
    if (f->itemCount==f->itemRoom) {
        unsigned room=f->itemRoom?f->itemRoom*2:64;
        NcItemBox *next=realloc(f->items,room*sizeof *next);
        if (!next) return;
        f->items=next; f->itemRoom=room;
    }
    int pos=y*f->cols+x;
    NcItemBox *box=&f->items[f->itemCount++];
    *box=(NcItemBox){pos,w,side,lines,number};
    if (info) snprintf(box->info,sizeof box->info,"%s",info);
    for (int row=0;row<2;row++) {
        NcCell *cells=f->cells+pos+row*f->cols;
        for (int j=0;j<w;j++) cells[j].itemBox=f->itemCount;
    }
}
static inline int nc_item_part(int x,int y) {
    const NcFrame *f=&nc_frame;
    if (f->failed || x<0 || y<0 || x>=f->cols || y>=f->rows) return 0;
    unsigned id=f->cells[y*f->cols+x].itemBox;
    if (!id || id>f->itemCount) return 0;
    const NcItemBox *box=&f->items[id-1];
    int i=x-box->pos%f->cols;
    return i<box->side?1:i<2*box->side?2:i>=box->w-box->side?3:4;
}
int nc_gui_cached_icon(NcFrame *f,int y,int x,const char *path);
static inline int nc_cached_icon(int y,int x,const char *path) {
    return nc_gui_cached_icon(&nc_frame,y,x,path);
}
void nc_gui_builtin_icon(NcFrame *f,int y,int x,const char *key);
static inline void nc_builtin_icon(int y,int x,const char *key) {
    nc_gui_builtin_icon(&nc_frame,y,x,key);
}
int nc_gui_app_icon(NcFrame *f,int y,int x,int width,const char *path,const char *name);
void nc_gui_file_icon(NcFrame *f,int y,int x,int width,const char *path,int folder,unsigned revision);
void nc_app_png(const char *data,size_t size);
static inline int nc_app_icon(int y,int x,int width,const char *path,const char *name) {
    return nc_gui_app_icon(&nc_frame,y,x,width,path,name);
}
static inline void nc_file_icon(int y,int x,int width,const char *path,int folder,unsigned revision) {
    nc_gui_file_icon(&nc_frame,y,x,width,path,folder,revision);
}
#else
#define nc_app_graphics 0
#define nc_frame_caption(y,x,w,name) ((void)0)
#define nc_item_cells(width) 0
#define nc_item_tail(width,info) (width)
#define nc_frame_item(y,x,w,side,lines,number,info) ((void)0)
#define nc_item_part(x,y) 0
#define nc_cached_icon(y,x,path) 0
#define nc_builtin_icon(y,x,key) ((void)0)
#define nc_app_icon(y,x,width,path,name) 1
#define nc_app_png(data,size) ((void)0)
#define nc_file_icon(y,x,width,path,folder,revision) ((void)0)
#endif
static int nc_frame_line(int y,int x,int width,int role) {
    NcFrame *f=&nc_frame;
    if (f->failed || x<0 || x>=f->cols || y<0 || y>=f->rows || width<=0) return 0;
    if (width>f->cols-x) width=f->cols-x;
    f->pos=y*f->cols+x; f->role=role; f->previous=-1;
    NcCell *p=f->cells+f->pos;
    /* Clear the other half as well when only part of a wide glyph is covered. */
    if (x && p->width==0) { p[-1].width=1; p[-1].len=0; }
    if (x+width<f->cols && p[width].width==0) p[width].width=1;
    for (int i=0;i<width;++i) p[i]=(NcCell){0,0,1,role,i==0};
    return width;
}
static void nc_frame_glyph(const char *text,size_t n,int width) {
    NcFrame *f=&nc_frame;
    if (f->failed || (width==0 && f->previous<0)) return;
    if (width<0 || width>2 || n>4 || f->used+n>64u*1024*1024 ||
        f->pos+width>f->cols*f->rows) { f->failed=1; return; }
    if (f->room<f->used+n) {
        size_t room=f->room?f->room*2:8192;
        char *p=realloc(f->text,room);
        if (!p) { f->failed=1; return; }
        f->text=p; f->room=room;
    }
    if (width) {
        f->previous=f->pos;
        f->cells[f->pos]=(NcCell){(unsigned)f->used,0,width,f->role,f->cells[f->pos].start};
        if (width==2) f->cells[f->pos+1].width=0;
        f->pos+=width;
    }
    NcCell *p=&f->cells[f->previous];
    if (p->len+n>65535) { f->failed=1; return; }
    memcpy(f->text+f->used,text,n);
    f->used+=n; p->len+=n;
}
/* Highlight a peer's caret without replacing a wide glyph or its accents. */
static void nc_frame_caret(int y,int x,int role) {
    NcFrame *f=&nc_frame;
    if (f->failed || x<0 || x>=f->cols || y<0 || y>=f->rows) return;
    NcCell *p=f->cells+y*f->cols+x;
    if (!p->width && x>0) --p;
    p->role=role;
    if (p->width==2) p[1].role=role;
}
/* Palette indices 0..15 above the RGB range keep the terminal's own
   colours. Source roles match html/viewer.css. */
/* A visible launcher owns its entire five-cell touch target. The frame
   keeps the text label even when the SDL port draws the icon. */
#define NC_KEY_BUTTON 49
#define NC_KEY_BUTTON_WIDTH 5
#define NC_INDEX 0x1000000u
typedef struct { unsigned fg,bg; } NcInk;
/* Use exact RGB values in both front ends. An ANSI index alone can
   select a different colour in each terminal emulator's local theme. */
enum {
    NC_BLACK=0x000000, NC_BLUE=0x010180, NC_RED=0xaa0000, NC_CYAN=0x00aaaa,
    NC_GRAY=0xaaaaaa, NC_BRIGHT_BLUE=0x5555ff, NC_BRIGHT_CYAN=0x55ffff,
    NC_YELLOW=0xffff55, NC_WHITE=0xffffff
};
/* All action surfaces use the Commander palette. The role retains a
   button's function, including emphasis and keyboard focus. */
static inline NcInk nc_button_ink(int role,int light) {
    if (role==4 || role==39) return (NcInk){NC_BLACK,NC_YELLOW};
    if (light) return (NcInk){0x122c56,0xc4e0fa};
    return (NcInk){NC_BLACK,role==30 || role==31 || role==38 ? NC_BRIGHT_CYAN : NC_CYAN};
}
static NcInk nc_ink(int role,int light) {
    if (role==37) return (NcInk){NC_WHITE,NC_BLUE};
    if (role>=30 && role<40) return nc_button_ink(role,light);
    /* Source roles are assigned by NcWindow.palette in window.lm2.
       Keep these in sync with the .lmx-token-* rules in html/viewer.css. */
    static const unsigned source[]={
        [10]=0x55ffff, /* name */
        [12]=0xffff55, /* call */
        [13]=0xffffff, /* punctuation */
        [15]=0xff5555, /* operator */
        [16]=0xaaaaaa, /* comment */
        [17]=0x55ff55, /* head, signature */
        [19]=0xff55ff, /* number */
        [22]=0xffaa00, /* string */
        [29]=0xaa55ff  /* foreign name */
    };
    if (role>=10 && role<=29 && source[role])
        return (NcInk){source[role],NC_BLUE};
    if (light) {
        static const unsigned char fg[]={14,0,11,15,0,15,8,10,15,13};
        static const unsigned char bg[]={4,6,4,0,3,1,4,4,6,4};
        if (role>=40) {
            if (role==41) return (NcInk){0x02143b,0x92dfeb};
            unsigned front=role==44?0x753300:role==46?0x0a4161:0x081d47;
            return (NcInk){front,role==48?0x92dfeb:0xdcf8ff};
        }
        if (role<0 || role>=10) role=0;
        return (NcInk){NC_INDEX+fg[role],NC_INDEX+bg[role]};
    }
    switch (role) {
        case 1: case 41: return (NcInk){NC_BLACK,NC_CYAN};  /* focus */
        case 2: case 44: return (NcInk){NC_YELLOW,NC_BLUE}; /* marked */
        case 3: case 42: return (NcInk){NC_WHITE,NC_BLUE};
        case 4: return (NcInk){NC_BLACK,NC_YELLOW};
        case 5: return (NcInk){NC_WHITE,NC_RED};
        case 6: return (NcInk){NC_GRAY,NC_BLUE};
        case 7: return (NcInk){0x55ff55,NC_BLUE};
        case 8: case 48: return (NcInk){NC_WHITE,NC_CYAN};
        case 9: return (NcInk){0xff55ff,NC_BLUE};
        default: return (NcInk){NC_BRIGHT_CYAN,NC_BLUE};
    }
}
#ifdef NC_GUI
#include "gui/port_vterm.h"
#include "gui/port_sdl.h"
#else
#include "port_navigation.h"
#define nc_panel_grid(stacked,edge,reclaimed) ((void)0)
#define nc_panel_split(page,kind,x,y,w,h,stacked,first,second,flipped) 0
#define nc_panel_grip(shown,focused,dragging) ((void)0)
#include <time.h>
static inline int nc_panel_press(int x,int y) {
    static int last_x=-1,last_y=-1;
    static uint64_t last;
#ifdef _WIN32
    uint64_t at=(uint64_t)clock()*1000/CLOCKS_PER_SEC;
#else
    struct timespec now;
    if (clock_gettime(CLOCK_MONOTONIC,&now)) return 1210;
    uint64_t at=(uint64_t)now.tv_sec*1000+now.tv_nsec/1000000;
#endif
    if (x==last_x && y==last_y && at-last<=400) { last_x=-1; return 1213; }
    last_x=x; last_y=y; last=at;
    return 1210;
}
#ifdef NC_FRAME_OUTPUT
#include NC_FRAME_OUTPUT
#else
#ifdef NC_COMPARE
#include "tests/compare_frame.h"
#else
#define nc_observe(bytes,n) ((void)0)
#endif
static void nc_emit(const char *bytes,int n) {
    nc_observe(bytes,n);
    fwrite(bytes,1,n,stdout);
}
static void nc_sgr(int role,int light) {
    NcInk ink=nc_ink(role,light);
    unsigned f=ink.fg,b=ink.bg;
    char buf[80];
    if (b<NC_INDEX)
        snprintf(buf,sizeof buf,"\033[48;2;%u;%u;%u;38;2;%u;%u;%um",
            b>>16,(b>>8)&255,b&255,f>>16,(f>>8)&255,f&255);
    else if (f<NC_INDEX)
        snprintf(buf,sizeof buf,"\033[38;2;%u;%u;%u;44m",f>>16,(f>>8)&255,f&255);
    else
        snprintf(buf,sizeof buf,"\033[%u;%um",(f&8?90:30)+(f&7),40+(b&7));
    nc_emit(buf,(int)strlen(buf));
}
/* TERM=dumb has no cursor addressing or colour. Keep both panels and
   mark the active selection in the padding of its numbered row. */
static void nc_present_plain(const NcFrame *f) {
    for (int y=0;y<f->rows;++y) {
        const NcCell *row=f->cells+y*f->cols;
        int end=f->cols;
        while (end>0 && !row[end-1].len) --end;
        if (!end) continue;
        for (int x=0;x<end;++x) {
            const NcCell *p=row+x;
            if (!p->width) continue;
            if (p->start && p->role==41) {
                putchar('>');
                if (p->len==1 && f->text[p->off]==' ') continue;
            }
            if (p->len) fwrite(f->text+p->off,1,p->len,stdout);
            else putchar(' ');
        }
        putchar('\n');
    }
    fflush(stdout);
}
static void nc_present(const NcFrame *f) {
    char seq[64];
    if (nc_plain) { nc_present_plain(f); return; }
#ifdef NC_COMPARE
    nc_compare_begin(f);
#endif
    nc_emit("\033[?25l",6);
    nc_sgr(40,f->light);
    nc_emit("\033[H\033[2J",7);
    const NcCell *p=f->cells;
    for (int y=0;y<f->rows;++y) {
        const NcCell *row=p,*end=row+f->cols;
        while (p<end) {
            if (p->role==40 && !p->len) { ++p; continue; }
            int role=nc_nav_ink(p);
            int len=snprintf(seq,sizeof seq,"\033[%d;%dH",y+1,(int)(p-row)+1);
            nc_emit(seq,len);
            nc_sgr(role,f->light);
            do {
                if (p->len) nc_emit(f->text+p->off,p->len);
                else nc_emit(" ",1);
                p+=p->width;
            } while (p<end && !p->start && nc_nav_ink(p)==role);
        }
    }
    if (f->y>=0) {
        int len=snprintf(seq,sizeof seq,"\033[%d;%dH\033[?25h",f->y+1,f->x+1);
        nc_emit(seq,len);
    }
    fflush(stdout);
#ifdef NC_COMPARE
    nc_compare_end(f);
#endif
}
#endif
#endif
/* Android can take over animation. Other windows prepare the backdrop
   and keep the native clock for the first frame and subsequent ticks. */
#ifdef NC_GUI
int nc_busy_exit(void);
#else
#define nc_busy_exit() 0
#endif
/* Busy is a presentation overlay, never a replacement for the frame's
   text, cursor, colours or hit targets. Use two text columns per step. */
#ifdef NC_GUI
#define nc_busy_phase(phase) nc_gui_busy(phase)
#define nc_busy_loading() nc_gui_loading()
#else
#define nc_busy_loading() 0
static int nc_terminal_phase=-1;
#ifndef NC_FRAME_OUTPUT
static void nc_busy_overlay(const NcFrame *f) {
    NcBusyCell cells[8];
    int count=nc_busy_cells(nc_terminal_phase,f->cols,f->rows,cells);
    if (nc_plain || !count) return;
    fputs("\0337",stdout);
    for (int i=0;i<count;i++) {
        unsigned ink=cells[i].ink;
        fprintf(stdout,"\033[%d;%dH\033[44;38;2;%u;%u;%um●",
                1+cells[i].y,1+cells[i].x,
                ink>>16,(ink>>8)&255,ink&255);
    }
    fputs("\0338",stdout);
    fflush(stdout);
}
#endif
static inline void nc_busy_phase(int phase) {
    if (nc_terminal_phase==phase) return;
    nc_terminal_phase=phase;
    if (nc_plain || !nc_frame.cells || nc_frame.failed) return;
#ifdef NC_FRAME_OUTPUT
    nc_device_busy(phase);
#else
    if (phase<0) nc_present(&nc_frame);
    else nc_busy_overlay(&nc_frame);
#endif
}
#endif
static void nc_frame_finish(int y,int x) {
    NcFrame *f=&nc_frame;
    if (f->failed || !f->cells) return;
    if (y>=0 && y<f->rows && x>=0 && x<f->cols) { f->y=y; f->x=x; }
    nc_present(f);
#if !defined(NC_GUI) && !defined(NC_FRAME_OUTPUT)
    nc_busy_overlay(f);
#endif
}
#endif
