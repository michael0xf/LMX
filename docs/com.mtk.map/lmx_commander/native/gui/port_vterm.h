#ifndef NC_PORT_VTERM_H
#define NC_PORT_VTERM_H
#include <vterm.h>

/* A child owns its palette. Resolve indices before the next PTY read.
   Frame cells retain no pointers into VTerm. */
enum { NC_VT=255, NC_UNDERLINE=1, NC_STRIKE=2 };
static unsigned nc_vt_rgb(VTermScreen *screen,VTermColor color) {
    vterm_screen_convert_color_to_rgb(screen,&color);
    return ((unsigned)color.rgb.red<<16) | ((unsigned)color.rgb.green<<8) | color.rgb.blue;
}
static NcInk nc_cell_ink(const NcCell *p,int light) {
    if (p->role==NC_VT) return (NcInk){p->fg,p->bg};
    return nc_ink(p->role,light);
}

static void nc_vt_row(VTerm *vt,int row,int y,int x,int width) {
    width=nc_frame_line(y,x,width,3);
    if (!width || !vt || row<0) return;
    int rows,cols;
    vterm_get_size(vt,&rows,&cols);
    if (row>=rows) return;
    if (width>cols) width=cols;
    VTermScreen *screen=vterm_obtain_screen(vt);
    if (!screen) return;
    for (int col=0;col<width && !nc_frame.failed;) {
        VTermScreenCell cell={0};
        VTermPos pos={row,col};
        if (!vterm_screen_get_cell(screen,pos,&cell)) return;
        int span=cell.width==2?2:1;
        int start=nc_frame.pos;
        if (span>width-col || cell.chars[0]==UINT32_MAX || cell.attrs.conceal || !cell.chars[0]) {
            if (span>width-col) span=1;
            nc_frame.pos+=span;
        } else {
            /* Copy the whole UTF-8 cluster including zero-width marks. */
            char text[4*VTERM_MAX_CHARS_PER_CELL];
            VTermRect rect={row,row+1,col,col+1};
            size_t n=vterm_screen_get_text(screen,text,sizeof text,rect);
            if (!n || n>sizeof text) return;
            for (size_t i=0; i<n; i+=4)
                nc_frame_glyph(text+i,n-i>4?4:n-i,i?0:span);
        }
        /* Only the terminal defaults follow the workspace. A program's
           explicit ANSI, indexed or true-colour requests still win. */
        NcInk base=nc_ink(40,nc_frame.light);
        unsigned fg=VTERM_COLOR_IS_DEFAULT_FG(&cell.fg)?base.fg:nc_vt_rgb(screen,cell.fg);
        unsigned bg=VTERM_COLOR_IS_DEFAULT_BG(&cell.bg)?base.bg:nc_vt_rgb(screen,cell.bg);
        for (int k=0;k<span;++k) {
            NcCell *p=nc_frame.cells+start+k;
            p->role=NC_VT;
            p->fg=cell.attrs.reverse?bg:fg;
            p->bg=cell.attrs.reverse?fg:bg;
            if (!cell.attrs.conceal)
                p->attrs=(cell.attrs.underline?NC_UNDERLINE:0)|(cell.attrs.strike?NC_STRIKE:0);
        }
        col+=span;
    }
}
#endif
