#ifndef NC_PORT_SDL_H
#define NC_PORT_SDL_H
/* The platform owns the window. L2 supplies the font list in document order. */
void nc_gui_family(const char *family);
int nc_gui_open(int height);
void nc_gui_close(void);
void nc_gui_modes(int editor,int panels);
int nc_gui_part(int side,int total,int stacked,int extent);
#define nc_start_at(i,n,s) nc_gui_part(i,n,s,0)
#define nc_part_size(i,n,s) nc_gui_part(i,n,s,1)
int nc_gui_geometry(int *w,int *h,int *px,int *py);
int nc_gui_event(int wait,char *text,int *x,int *y);
void nc_present(const NcFrame *frame);
#endif
