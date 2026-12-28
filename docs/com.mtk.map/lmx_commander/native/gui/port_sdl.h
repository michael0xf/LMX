#ifndef NC_PORT_SDL_H
#define NC_PORT_SDL_H
/* The platform owns the window. L2 supplies the font list in document order. */
/* Decorate the existing cells, so a dialog that overwrites them also
   removes the key. The terminal still sees the same ordinary labels. */
enum { NC_KEY_FACE=128, NC_KEY_L=1, NC_KEY_R=2, NC_KEY_T=4, NC_KEY_B=8,
       NC_KEY_DX=16, NC_KEY_DY=32 };
static inline void nc_keycap(int x,int y,int w,int h,int label) {
    NcFrame *f=&nc_frame;
    if (f->failed || x<0 || y<0 || w<1 || h<1 || w>f->cols-x || h>f->rows-y) return;
    int center=(((w-label)&1)?NC_KEY_DX:0)|((h&1)?0:NC_KEY_DY);
    for (int j=0;j<h;++j) for (int i=0;i<w;++i) {
        NcCell *c=f->cells+(y+j)*f->cols+x+i;
        c->attrs=NC_KEY_FACE|center|(i==0?NC_KEY_L:0)|(i+c->width==w?NC_KEY_R:0)|
                 (j==0?NC_KEY_T:0)|(j==h-1?NC_KEY_B:0);
    }
}
#define NC_KEY_PIXELS 1
void nc_gui_family(const char *family);
int nc_gui_open(int height);
void nc_gui_close(void);
void nc_gui_modes(int editor,int panels);
int nc_gui_part(int side,int total,int stacked,int extent);
#define nc_start_at(i,n,s) nc_gui_part(i,n,s,0)
#define nc_part_size(i,n,s) nc_gui_part(i,n,s,1)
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
void nc_paint_saved(void);
char *nc_paint_info(int line);
int nc_math_begin(int left,int refresh);
void nc_math_dot(double x,double y,int size,int color);
void nc_math_line(double x0,double y0,double x1,double y1,int color);
void nc_math_close(void);
void nc_present(const NcFrame *frame);
#endif
