#ifndef NC_PORT_FRAME_H
#define NC_PORT_FRAME_H
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

/* One frame per Commander. Offsets survive arena growth. Empty cells are
   spaces, width zero belongs to the preceding double-width character. */
typedef struct { unsigned off; unsigned short len; unsigned char width, role, start;
#if defined(NC_GUI) || defined(NC_MIRROR)
    unsigned char attrs;
    unsigned fg,bg;
#endif
} NcCell;
typedef struct { int x,y,w,h,active,firstRow,focusRow; } NcPaneRect;
typedef struct {
#if defined(NC_GUI) || defined(NC_MIRROR)
    NcPaneRect panes[2];
    int paneCount;
    int imageX,imageY,imageWidth,imageHeight,keypad;
#endif
    NcCell *cells;
    char *text;
    int cols, rows, light, x, y, failed, pos, role, previous;
    size_t capacity, used, room;
} NcFrame;
static NcFrame nc_frame;
static int nc_plain;

static void nc_frame_close(void) {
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
    f->imageWidth=f->imageHeight=f->keypad=f->paneCount=0;
#endif
    f->cols=w; f->rows=h; f->light=light;
    f->x=f->y=f->previous=-1;
    f->used=0;
    for (size_t i=0;i<n;++i) f->cells[i]=(NcCell){0,0,1,40};
    f->failed=0;
}
static inline void nc_frame_ink(int role) { nc_frame.role=role; }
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
static NcInk nc_ink(int role,int light) {
    static const unsigned char fg[]={14,0,11,15,0,15,8,10,15,13};
    static const unsigned char bg[]={4,6,4,0,3,1,4,4,6,4};
    if (role>=40) {
        unsigned back=light?0xdcf8ff:0x06245c, front=light?0x081d47:0xd2fbff;
        if (role==41) return (NcInk){0x02143b,light?0x92dfeb:0x47d1dd};
        if (role==48) back=light?0x92dfeb:0x164886;
        if (role==44) front=light?0x753300:0xffe26c;
        if (role==46) front=light?0x0a4161:0x76dbfa;
        return (NcInk){front,back};
    }
    static const unsigned rgb[]={0x55ffff,0,0xffff55,0xffffff,0,0xff5555,
        0xaaaaaa,0x55ff55,0,0xff55ff,0,0,0xffaa00,0,0,0,0,0,0,0xaa55ff};
    if (role>=10 && role<=29 && rgb[role-10]) return (NcInk){rgb[role-10],NC_INDEX+4};
    if (role<0 || role>=10) role=0;
    return (NcInk){NC_INDEX+fg[role],NC_INDEX+bg[role]};
}
#ifdef NC_GUI
#include "gui/port_vterm.h"
#include "gui/port_sdl.h"
#else
#define nc_start_at(i,n,s) ((i)*((n)/2))
#define nc_part_size(i,n,s) ((n)/2-!(s))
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
            int role=p->role;
            int len=snprintf(seq,sizeof seq,"\033[%d;%dH",y+1,(int)(p-row)+1);
            nc_emit(seq,len);
            nc_sgr(role,f->light);
            do {
                if (p->len) nc_emit(f->text+p->off,p->len);
                else nc_emit(" ",1);
                p+=p->width;
            } while (p<end && !p->start && p->role==role);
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
static void nc_frame_finish(int y,int x) {
    NcFrame *f=&nc_frame;
    if (f->failed || !f->cells) return;
    if (y>=0 && y<f->rows && x>=0 && x<f->cols) { f->y=y; f->x=x; }
    nc_present(f);
}
#endif
