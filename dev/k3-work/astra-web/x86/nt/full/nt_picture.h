#ifndef NT_PICTURE_H
#define NT_PICTURE_H
#include <windows.h>

int nc_picture_name(const char *path);
int nc_picture_active(void);
int nc_picture_ready(void);
void nc_picture_load(int fd,long long size);
void nc_picture_memory(void *data,int bytes);
void nc_picture_close(void);
void nc_picture_move(int key);
int nc_picture_page(int step);
void nc_picture_rect(int x,int y,int w,int h);
char *nc_picture_status(void);
int nt_gdi(void);
int nt_picture_tick(int *wait);
int nt_picture_mouse(UINT msg,int x,int y,WPARAM buttons);
void nt_picture_draw(HDC dc,int cw,int ch);
HWND nt_window(void);

#define nc_image_window() (nt_window()!=NULL)
#define nc_image_file(path) nc_picture_name(path)
#define nc_image_viewing() nc_picture_active()
#define nc_image_begin(data,size) nc_picture_memory(data,size)
#define nc_image_end() nc_picture_close()
#define nc_image_place(x,y,w,h) nc_picture_rect(x,y,w,h)
#define nc_image_state() nc_picture_status()
#endif
