#ifndef NC_PORT_SDL_H
#define NC_PORT_SDL_H
/* The platform owns the window. L2 supplies the font list in document order. */
static inline void nc_key_frame(void) { nc_frame.keypad=1; }
#include "../port_navigation.h"
#include "font.h"
#define NC_GUI_FONT 1291
int nc_gui_pixels(int height);
int nc_gui_use_font(void *face,int w,int h);
int nc_gui_open(int height);
void nc_gui_columns(int columns);
void nc_gui_details(int height);
void nc_gui_close(void);
void nc_gui_editor(int editor);
void nc_gui_panels(int panels);
int nc_gui_prompt_span(int pane,int *width,int keypad);
void nc_panel_grid(int stacked,int edge,int reclaimed);
int nc_panel_split(int page,int kind,int x,int y,int w,int h,int stacked,int min_first,int min_second,int flipped);
void nc_panel_grip(int shown,int focused,int dragging);
#define nc_panel_press(x,y) 1210
int nc_gui_geometry(int *w,int *h,int *px,int *py);
int nc_gui_width_mm(void);
int nc_gui_orient(void);
int nc_gui_key_at(int x,int y);
int nc_gui_contact(int *x,int *y,uint64_t *id,int *line,int *direct);
int nc_gui_pointer(int action,int px,int py,int *x,int *y);
void nc_gui_feedback(int x,int y);
void nc_gui_busy(int phase);
int nc_gui_loading(void);
int nc_gui_event(int wait,char *text,int *x,int *y);
int nc_picture_active(void);
int nc_picture_name(const char *path);
void nc_picture_close(void);
int nc_picture_draining(void);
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
