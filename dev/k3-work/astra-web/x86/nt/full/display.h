#ifndef NT4_DISPLAY_H
#define NT4_DISPLAY_H
#include <windows.h>
typedef struct { WCHAR ch; unsigned fg,bg; } NtCell;
int nc_capture(void);
void nc_restore(void);
int nc_geometry(int *width,int *height);
int nt_input(int timeout,INPUT_RECORD *record);
void nt_show(const NtCell *cells,int cols,int rows,int cx,int cy);
#endif
