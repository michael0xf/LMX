#ifndef LMX_DOS_MOUSE_H
#define LMX_DOS_MOUSE_H

#include <time.h>

/* Draw the pointer in our own grid. Drivers that know only VGA text modes
   need not write cursor sprites into a banked VESA window. */
static struct {
    int available,x,y,shown,down,previous_side,previous_index;
    int selector,segment;
    unsigned bytes;
    uclock_t when;
} mouse;

static void mouse_save(void) {
    __dpmi_raddr address;
    if (__dpmi_get_real_mode_interrupt_vector(0x33,&address) ||
        (!address.segment && !address.offset16)) return;
    __dpmi_regs r={0};
    r.x.ax=0x15;
    if (__dpmi_int(0x33,&r)) return;
    mouse.available=1;
    if (!r.x.bx) return; /* Driver predates the state API. */
    mouse.bytes=r.x.bx;
    mouse.segment=__dpmi_allocate_dos_memory((mouse.bytes+15)/16,&mouse.selector);
    if (mouse.segment<0) { mouse.available=0; return; }
    r.x.ax=0x16;
    r.x.dx=0;
    r.x.es=mouse.segment;
    if (__dpmi_int(0x33,&r)) {
        __dpmi_free_dos_memory(mouse.selector);
        mouse.segment=mouse.available=0;
    }
}

static void mouse_start(void) {
    __dpmi_regs r={0};
    if (!mouse.available) return;
    if (__dpmi_int(0x33,&r) || r.x.ax!=0xffff) { mouse.available=0; return; }
    for (int i=0;i<2;++i) {
        r.x.ax=7+i;
        r.x.cx=0;
        r.x.dx=(i ? ui.rows : ui.cols)*8-1;
        __dpmi_int(0x33,&r);
    }
    mouse.previous_side=-1;
    mouse.x=mouse.y=-1;
}

static void mouse_restore(void) {
    __dpmi_regs r={0};
    if (mouse.segment>0) {
        r.x.ax=0x17;
        r.x.es=mouse.segment;
        r.x.bx=mouse.bytes;
        __dpmi_int(0x33,&r);
        __dpmi_free_dos_memory(mouse.selector);
    } else if (mouse.available) __dpmi_int(0x33,&r);
    memset(&mouse,0,sizeof mouse);
}

static int hit(int x,int y,int down,uclock_t now,int *side,int *index) {
    int moved=x!=mouse.x || y!=mouse.y;
    int pressed=down && !mouse.down;
    mouse.down=down;
    if (x<0 || y<0 || x>=ui.cols || y>=ui.rows) return -1;
    if (moved && mouse.x>=0) mouse.shown=1;
    mouse.x=x;
    mouse.y=y;
    if (!pressed || y<1 || y>=ui.rows-1) return moved && mouse.shown ? 0 : -1;
    int w=ui.cols/2, pane=x>=w, col=x-pane*w;
    *side=pane;
    if (col==0 || col>=w-1 || col==w/2 || y<3 || y>=3+panel_rows()) return 0;
    int i=ui.folder[pane].top+y-3+(col>w/2 ? panel_rows() : 0);
    if (i>=ui.folder[pane].n) return 0;
    *index=i;
    int twice=mouse.previous_side==pane && mouse.previous_index==i &&
        now-mouse.when<UCLOCKS_PER_SEC/2;
    mouse.when=now;
    mouse.previous_side=twice ? -1 : pane;
    mouse.previous_index=i;
    return twice ? 16 : 15;
}

static int mouse_poll(int *side,int *index) {
    if (!mouse.available) return -1;
    __dpmi_regs r={0};
    r.x.ax=3;
    if (__dpmi_int(0x33,&r)) return -1;
    return hit(r.x.cx/8,r.x.dx/8,r.x.bx&1,uclock(),side,index);
}
#endif
