#ifndef NC_PORT_SDL_H
#define NC_PORT_SDL_H
/* The platform owns the window. L2 supplies the font list in document order. */
static inline void nc_key_frame(void) { nc_frame.keypad=1; }
/* IDs come from the same layout document as the desktop viewer.
   Keep both query and cursor out of the shell command / editor text. */
#define NC_NAV 60
#define NC_NAV_OFF 70
#define NC_NAV_FOCUS 85
#define NC_NAV_HINT 86
#define NC_NAV_MISS 87
#define NC_NAV_MATCH 4
#define NC_NAV_SELECTED 8
#define NC_NAV_TOP 90
#define NC_NAV_TAP 1540
static inline int nc_nav_field(int role) {
    return role==NC_NAV+5 || role==NC_NAV_HINT || role==NC_NAV_MISS ||
           role==NC_NAV_OFF+5 || role==NC_NAV_FOCUS;
}
/* Query padding, text, and the empty part of a focused field may have
   different roles. Use their actual contiguous cells after layout. */
static inline int nc_nav_field_width(int x,int y,int *left) {
    const NcFrame *f=&nc_frame;
    if (f->failed || x<0 || y<0 || x>=f->cols || y>=f->rows) return 0;
    const NcCell *row=f->cells+y*f->cols;
    if (!nc_nav_field(row[x].role)) return 0;
    int start=x,end=x+1;
    while (start>0 && nc_nav_field(row[start-1].role)) --start;
    while (end<f->cols && nc_nav_field(row[end].role)) ++end;
    *left=start;
    return end-start;
}
static inline int nc_nav_action(const char *id) {
    static const char *const names[]={"prev-page","half-page-up","find-up","search-all",
                                      "find-input","find-down","half-page-down","next-page"};
    for (int i=0;i<8;i++) if (!strcmp(id,names[i])) return i+1;
    return 0;
}
static inline char *nc_nav_query(int slot) {
    static char queries[3][4096];
    return queries[slot];
}
/* Local screen search has no access to the child process. Match complete
   UTF-8 cells and keep the terminal's own colours and attributes intact. */
static int nc_nav_match[3]={-1,-1,-1};
static inline int nc_nav_visible(int slot,int x,int from,int w,int limit,int direction) {
    NcFrame *f=&nc_frame;
    const char *query=nc_nav_query(slot);
    if (f->failed || !*query || x<0 || w<=0 || x+w>f->cols ||
        from<0 || from>=limit || limit>f->rows) return 0;
    int total=w*(limit-from),pos=nc_nav_match[slot];
    if (pos<0 || pos>=total) pos=direction<0?0:total-1;
    int count=direction?total:1;
    size_t length=strlen(query);
    while (count--) {
        pos=(pos+direction+total)%total;
        int col=pos%w;
        NcCell *line=f->cells+(from+pos/w)*f->cols+x;
        if (!line[col].width) continue;
        size_t bytes=0;
        int end=col;
        while (end<w && bytes<length) {
            NcCell *cell=line+end;
            const char *s=cell->len?f->text+cell->off:" ";
            size_t n=cell->len?cell->len:1;
            if (n>length-bytes || memcmp(query+bytes,s,n)) break;
            bytes+=n;
            end+=cell->width?cell->width:1;
        }
        if (bytes==length) {
            nc_nav_match[slot]=pos;
            for (int i=col;i<end && i<w;i++) line[i].attrs|=NC_NAV_MATCH;
            return 1;
        }
    }
    nc_nav_match[slot]=-1;
    return 0;
}
static inline void nc_nav_reset(int slot) { nc_nav_match[slot]=-1; }
static inline int nc_nav_bind(int slot,int context) {
    static int last[3];
    if (last[slot]==context) return 0;
    last[slot]=context;
    nc_nav_reset(slot);
    *nc_nav_query(slot)=0;
    return 1;
}
/* Keep the action for hit testing. Mark the full span so partial
   repaints cover both the old and new focus, including the top row. */
static inline void nc_nav_select(int x,int y,int width) {
    NcFrame *f=&nc_frame;
    if (f->failed || x<0 || x>=f->cols || y<0 || y>=f->rows) return;
    if (width>f->cols-x) width=f->cols-x;
    NcCell *p=f->cells+y*f->cols+x;
    for (int i=0;i<width;i++) p[i].attrs|=NC_NAV_SELECTED;
}
static inline void nc_nav_double(int x,int y,int w) {
    nc_frame_line(y-1,x,w,NC_NAV_TOP);
}
/* The body and all its existing mouse handlers use y+1. Only the title
   is drawn one row higher to free a line for the document's header. */
static inline void nc_nav_lift(int x,int y,int w,int rows,int height,int active,int focus,int files) {
    NcFrame *f=&nc_frame;
    if (!f->failed && y>=rows && y<f->rows && x>=0 && w>0 && x+w<=f->cols) {
        if (rows>0) {
            NcCell *row=f->cells+y*f->cols+x;
            memcpy(row-rows*f->cols,row,(size_t)w*sizeof *row);
            nc_frame_line(y,x,w,40);
        }
        if (f->paneCount<2 && height>0 && height<=f->rows-y)
            f->panes[f->paneCount++]=(NcPaneRect){x,y-rows,w,height+rows,active,
                y+1,focus>=0 && focus<height-2?y+1+focus:-1,files};
    }
}
#include "font.h"
#define NC_GUI_FONT 1291
int nc_gui_pixels(int height);
int nc_gui_use_font(void *face,int w,int h);
int nc_gui_open(int height);
void nc_gui_close(void);
void nc_gui_editor(int editor);
void nc_gui_panels(int panels);
void nc_panel_grid(int stacked,int edge,int reclaimed);
int nc_panel_split(int page,int kind,int x,int y,int w,int h,int stacked,int min_first,int min_second,int flipped);
void nc_panel_grip(int shown,int focused,int dragging);
#define nc_panel_press(x,y) 1210
int nc_gui_geometry(int *w,int *h,int *px,int *py);
int nc_gui_event(int wait,char *text,int *x,int *y);
int nc_picture_active(void);
int nc_picture_name(const char *path);
void nc_picture_close(void);
void nc_picture_load(int fd,long long size);
void nc_picture_move(int key);
char *nc_picture_status(void);
int nc_picture_ready(void);
int nc_picture_page(int step);
static void nc_picture_rect(int x,int y,int w,int h) {
    nc_frame.imageX=x; nc_frame.imageY=y;
    nc_frame.imageWidth=w; nc_frame.imageHeight=h;
}
int nc_paint_active(void);
int nc_paint_begin(int blank);
int nc_paint_ready(void);
int nc_paint_dirty(void);
int nc_paint_frames(void);
int nc_paint_frame(void);
void nc_paint_strip(int on);
int nc_paint_delay(int value);
int nc_paint_seek(int to,int move);
int nc_paint_duplicate(void);
int nc_paint_remove(void);
int nc_paint_play(int on);
void nc_paint_end(void);
void nc_paint_move(int dx,int dy);
void nc_paint_zoom(int dir);
void nc_paint_pick(void);
void nc_paint_ink(int r,int g,int b,int a);
int nc_paint_put(void);
int nc_paint_undo(void);
int nc_paint_resize(int w,int h,int image,int keep,int anchor);
void nc_paint_name(char *line,const char *source);
int nc_paint_format(char *line,int step);
int nc_paint_encode(const char *line);
char *nc_paint_data(void);
void nc_paint_dispose(void);
int nc_paint_saved(const char *path);
char *nc_paint_info(int line);
int nc_math_begin(int x,int y,int w,int h,unsigned long long serial,int refresh);
static inline int nc_math_region(int x,int y,int w,int h,int refresh) {
    return nc_math_begin(x,y,w,h,nc_frame.serial,refresh);
}
void nc_math_dot(double x,double y,int size,int color);
void nc_math_line(double x0,double y0,double x1,double y1,int color);
void nc_math_close(void);
void nc_present(const NcFrame *frame);
#endif
