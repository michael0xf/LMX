/* The NT console has no VT output mode. Preserve the shell's buffer and mode. */
#include "display.h"
#include <stdlib.h>
static HANDLE input, prior, screen;
static DWORD mode;
static SMALL_RECT area;
static volatile LONG stopped;

static BOOL WINAPI interrupt(DWORD event) {
    if(event!=CTRL_C_EVENT && event!=CTRL_BREAK_EVENT) return FALSE;
    InterlockedExchange(&stopped,1);
    return TRUE;
}
int nc_geometry(int *width,int *height) {
    CONSOLE_SCREEN_BUFFER_INFO info;
    if(!GetConsoleScreenBufferInfo(screen,&info)) return 0;
    area=info.srWindow;
    *width=area.Right-area.Left+1;
    *height=area.Bottom-area.Top+1;
    return 1;
}
void nc_restore(void) {
    if(!screen) return;
    SetConsoleActiveScreenBuffer(prior);
    SetConsoleMode(input,mode);
    SetConsoleCtrlHandler(interrupt,FALSE);
    CloseHandle(screen);
    screen=NULL;
}
int nc_capture(void) {
    int w,h;
    input=GetStdHandle(STD_INPUT_HANDLE);
    prior=GetStdHandle(STD_OUTPUT_HANDLE);
    if(!GetConsoleMode(input,&mode)) return 0;
    HANDLE handle=CreateConsoleScreenBuffer(GENERIC_READ|GENERIC_WRITE,
        FILE_SHARE_READ|FILE_SHARE_WRITE,NULL,CONSOLE_TEXTMODE_BUFFER,NULL);
    if(handle==INVALID_HANDLE_VALUE) return 0;
    screen=handle;
    if(!SetConsoleActiveScreenBuffer(handle) || !nc_geometry(&w,&h) ||
       !SetConsoleMode(input,ENABLE_WINDOW_INPUT|ENABLE_MOUSE_INPUT) ||
       !SetConsoleCtrlHandler(interrupt,TRUE)){
        nc_restore(); return 0;
    }
    atexit(nc_restore);
    return 1;
}
int nt_input(int timeout,INPUT_RECORD *rec) {
    DWORD n;
    if(stopped) return -1;
    DWORD status=WaitForSingleObject(input,(DWORD)timeout);
    if(status==WAIT_TIMEOUT) return 0;
    if(status!=WAIT_OBJECT_0 || !ReadConsoleInputW(input,rec,1,&n) || !n) return -1;
    if(rec->EventType==MOUSE_EVENT){
        rec->Event.MouseEvent.dwMousePosition.X-=area.Left;
        rec->Event.MouseEvent.dwMousePosition.Y-=area.Top;
    }
    return 1;
}
static WORD color(unsigned rgb) {
    if(rgb>=0x1000000u) {
        unsigned i=rgb&15;
        return (i&10)|((i&1)<<2)|((i&4)>>2);
    }
    /* libvterm uses 224 for normal and 255 for bright ANSI colours. */
    if(rgb==0x808080) return 8;
    unsigned r=rgb>>16,g=rgb>>8&255,b=rgb&255;
    return (r>=128?4:0)|(g>=128?2:0)|(b>=128?1:0)|
           (r>224 || g>224 || b>224 ? 8:0);
}
void nt_show(const NtCell *cells,int cols,int rows,int cx,int cy) {
    CHAR_INFO *buffer=malloc((size_t)rows*cols*sizeof(*buffer));
    if(!buffer) return;
    for(int i=0;i<rows*cols;i++){
        WORD fg=color(cells[i].fg),bg=color(cells[i].bg);
        if(fg==bg && cells[i].fg!=cells[i].bg) fg=bg==0?15:0;
        buffer[i].Char.UnicodeChar=cells[i].ch;
        buffer[i].Attributes=fg|(bg<<4);
    }
    SMALL_RECT r=area;
    WriteConsoleOutputW(screen,buffer,(COORD){cols,rows},(COORD){0,0},&r);
    free(buffer);
    CONSOLE_CURSOR_INFO cursor={25,cy>=0 && cx>=0};
    SetConsoleCursorInfo(screen,&cursor);
    if(cursor.bVisible) SetConsoleCursorPosition(screen,(COORD){area.Left+cx,area.Top+cy});
}
HWND nt_window(void){return NULL;}
