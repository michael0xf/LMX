/* Commander Full: Windows NT Unicode window backed by the shared NcFrame.
   Keep the last complete frame for WM_PAINT, even while no key is pressed. */
#include "display.h"
#include "nt_picture.h"
#include <stdlib.h>
#include <string.h>

static HWND window;
static HFONT font;
static int cw,ch,width,height,caret_x,caret_y;
static NtCell *frame;
static INPUT_RECORD event;
static int resize,closing,paint_event;

HWND nt_window(void){return window;}
static COLORREF color(unsigned rgb){
    return RGB(rgb>>16,(rgb>>8)&255,rgb&255);
}
/* Keep the backing bitmap between paint events. Exposing a window should
   neither rescale the original raster nor reveal individual text draws. */
static HDC backing;
static HBITMAP bitmap,previous;
static int buffer_w,buffer_h,dirty;
static void release_bitmap(void){
    if(backing && previous) SelectObject(backing,previous);
    if(bitmap) DeleteObject(bitmap);
    if(backing) DeleteDC(backing);
    backing=NULL;
    bitmap=previous=NULL;
    buffer_w=buffer_h=0;
}
static void draw(HDC dc,RECT client){
    HFONT old=SelectObject(dc,font);
    FillRect(dc,&client,GetStockObject(BLACK_BRUSH));
    for(int y=0;y<height;y++){
        for(int x=0;x<width;){
            WCHAR line[128];
            int advance[128],count=0;
            NtCell *cell=frame+y*width+x;
            while(x+count<width && count<128 &&
                  cell[count].fg==cell->fg && cell[count].bg==cell->bg){
                line[count]=cell[count].ch;
                advance[count++]=cw;
            }
            RECT r={x*cw,y*ch,(x+count)*cw,(y+1)*ch};
            if(x+count==width && r.right<client.right) r.right=client.right;
            if(y+1==height && r.bottom<client.bottom) r.bottom=client.bottom;
            SetTextColor(dc,color(cell->fg));
            SetBkColor(dc,color(cell->bg));
            ExtTextOutW(dc,r.left,r.top,ETO_OPAQUE|ETO_CLIPPED,&r,line,count,advance);
            x+=count;
        }
    }
    nt_picture_draw(dc,cw,ch);
    SelectObject(dc,old);
}
static void paint(HWND hwnd){
    PAINTSTRUCT ps;
    HDC dc=BeginPaint(hwnd,&ps);
    RECT client;
    GetClientRect(hwnd,&client);
    if(client.right!=buffer_w || client.bottom!=buffer_h){
        release_bitmap();
        if(client.right && client.bottom){
            backing=CreateCompatibleDC(dc);
            bitmap=CreateCompatibleBitmap(dc,client.right,client.bottom);
            if(backing && bitmap) previous=SelectObject(backing,bitmap);
            if(!previous) release_bitmap();
            else{
                buffer_w=client.right;
                buffer_h=client.bottom;
                dirty=1;
            }
        }
    }
    if(backing){
        if(dirty){draw(backing,client); dirty=0;}
        RECT r=ps.rcPaint;
        BitBlt(dc,r.left,r.top,r.right-r.left,r.bottom-r.top,backing,r.left,r.top,SRCCOPY);
    }else draw(dc,client);
    if(caret_x>=0 && caret_y>=0 && GetFocus()==hwnd){
        RECT r={caret_x*cw,(caret_y+1)*ch-2,(caret_x+1)*cw,(caret_y+1)*ch};
        InvertRect(dc,&r);
    }
    EndPaint(hwnd,&ps);
}
static void key(WORD vk,WCHAR c){
    memset(&event,0,sizeof event);
    event.EventType=KEY_EVENT;
    KEY_EVENT_RECORD *k=&event.Event.KeyEvent;
    k->bKeyDown=TRUE;
    k->wVirtualKeyCode=vk;
    k->uChar.UnicodeChar=c;
    k->dwControlKeyState=(GetKeyState(VK_MENU)<0?LEFT_ALT_PRESSED:0) |
                         (GetKeyState(VK_CONTROL)<0?LEFT_CTRL_PRESSED:0) |
                         (GetKeyState(VK_SHIFT)<0?SHIFT_PRESSED:0);
}
static LRESULT CALLBACK proc(HWND hwnd,UINT msg,WPARAM w,LPARAM l){
    switch(msg){
    case WM_ERASEBKGND:return 1;
    case WM_PAINT:paint(hwnd);return 0;
    case WM_SETFOCUS:case WM_KILLFOCUS:InvalidateRect(hwnd,NULL,FALSE);return 0;
    case WM_CLOSE:closing=1;return 0;
    case WM_SIZE:
        if(w!=SIZE_MINIMIZED) resize=1;
        return 0;
    case WM_KEYDOWN:case WM_SYSKEYDOWN:
        if(msg==WM_SYSKEYDOWN && w==VK_F4 && (l&(1L<<29))) break;
        if(msg==WM_SYSKEYDOWN && w==VK_SPACE) break;
        if(w==VK_TAB && GetKeyState(VK_CONTROL)<0){key(VK_TAB,0);return 0;}
        if((w>=VK_F1 && w<=VK_F12) || (w>=VK_PRIOR && w<=VK_DOWN) ||
           w==VK_INSERT || w==VK_DELETE || w==VK_APPS) key((WORD)w,0);
        return 0;
    case WM_CHAR:case WM_SYSCHAR:
        if(msg==WM_SYSCHAR && w==VK_SPACE) break;
        if(w==VK_TAB && GetKeyState(VK_CONTROL)<0) return 0;
        key(w==9?VK_TAB:0,(WCHAR)w);
        return 0;
    case WM_CAPTURECHANGED:
        nt_picture_mouse(msg,0,0,0);
        return 0;
    case WM_MOUSEMOVE:
        if(!(w&(MK_LBUTTON|MK_MBUTTON))) return 0;
        /* fall through */
    case WM_RBUTTONDOWN:case WM_MBUTTONDOWN:case WM_MBUTTONUP:
    case WM_LBUTTONDOWN:case WM_LBUTTONUP:case WM_MOUSEWHEEL:{
        if(msg==WM_LBUTTONDOWN || msg==WM_MBUTTONDOWN) SetCapture(hwnd);
        if(msg==WM_LBUTTONUP || msg==WM_MBUTTONUP) ReleaseCapture();
        POINT pt={(SHORT)LOWORD(l),(SHORT)HIWORD(l)};
        if(msg==WM_MOUSEWHEEL) ScreenToClient(hwnd,&pt);
        int code=nt_picture_mouse(msg,pt.x,pt.y,w);
        if(code>=0){
            if(code) paint_event=code;
            return 0;
        }
        if(msg==WM_RBUTTONDOWN || msg==WM_MBUTTONDOWN || msg==WM_MBUTTONUP) return 0;
        memset(&event,0,sizeof event);
        event.EventType=MOUSE_EVENT;
        MOUSE_EVENT_RECORD *m=&event.Event.MouseEvent;
        m->dwMousePosition=(COORD){pt.x/cw,pt.y/ch};
        m->dwButtonState=msg==WM_MOUSEWHEEL?(DWORD)w:(w&MK_LBUTTON);
        m->dwEventFlags=msg==WM_MOUSEWHEEL?MOUSE_WHEELED:msg==WM_MOUSEMOVE?MOUSE_MOVED:0;
        return 0;
    }}
    return DefWindowProcW(hwnd,msg,w,l);
}
void nc_restore(void){
    if(window) DestroyWindow(window);
    window=NULL;
    release_bitmap();
    nc_picture_close();
    if(font) DeleteObject(font);
    font=NULL;
    free(frame);
    frame=NULL;
    width=height=0;
}
int nc_capture(void){
    WNDCLASSW wc={0};
    wc.lpfnWndProc=proc;
    wc.hInstance=GetModuleHandleW(NULL);
    wc.hCursor=LoadCursor(NULL,IDC_ARROW);
    wc.lpszClassName=L"LmxNtCommander";
    if(!RegisterClassW(&wc) && GetLastError()!=ERROR_CLASS_ALREADY_EXISTS) return 0;
    font=CreateFontW(-12,0,0,0,FW_NORMAL,0,0,0,DEFAULT_CHARSET,OUT_DEFAULT_PRECIS,
          CLIP_DEFAULT_PRECIS,DEFAULT_QUALITY,FIXED_PITCH|FF_MODERN,L"Lucida Console");
    if(!font) return 0;
    HDC dc=GetDC(NULL);
    HFONT old=SelectObject(dc,font);
    TEXTMETRICW tm;
    GetTextMetricsW(dc,&tm);
    SelectObject(dc,old);
    ReleaseDC(NULL,dc);
    cw=tm.tmAveCharWidth;
    ch=tm.tmHeight+1;
    RECT r={0,0,80*cw,28*ch};
    DWORD style=WS_OVERLAPPEDWINDOW;
    AdjustWindowRect(&r,style,FALSE);
    closing=resize=paint_event=0;
    event.EventType=0;
    window=CreateWindowExW(0,wc.lpszClassName,L"LMX Commander",style,
        10,8,r.right-r.left,r.bottom-r.top,NULL,NULL,wc.hInstance,NULL);
    if(!window){nc_restore();return 0;}
    atexit(nc_restore);
    ShowWindow(window,SW_SHOW);
    UpdateWindow(window);
    return 1;
}
int nc_geometry(int *cols,int *rows){
    RECT r;
    if(!GetClientRect(window,&r)) return 0;
    *cols=r.right/cw;
    *rows=r.bottom/ch;
    return *cols>0 && *rows>0;
}
void nt_show(const NtCell *cells,int cols,int rows,int cx,int cy){
    size_t bytes=(size_t)cols*rows*sizeof(*cells);
    NtCell *next=realloc(frame,bytes);
    if(!next) return;
    frame=next;
    memcpy(frame,cells,bytes);
    width=cols;height=rows;
    caret_x=cx;caret_y=cy;
    dirty=1;
    InvalidateRect(window,NULL,FALSE);
    UpdateWindow(window);
}
int nt_input(int timeout,INPUT_RECORD *rec){
    DWORD start=GetTickCount();
    for(;;){
        if(closing){closing=0;key(VK_F10,0);}
        if(event.EventType){*rec=event;event.EventType=0;return 1;}
        if(paint_event){int code=paint_event; paint_event=0; return code;}
        if(resize){resize=0;rec->EventType=WINDOW_BUFFER_SIZE_EVENT;return 1;}
        MSG msg;
        if(PeekMessageW(&msg,NULL,0,0,PM_REMOVE)){
            if(msg.message==WM_QUIT) return -1;
            TranslateMessage(&msg);
            DispatchMessageW(&msg);
            continue;
        }
        DWORD elapsed=GetTickCount()-start;
        int wait=timeout<0?-1:elapsed>=(DWORD)timeout?0:timeout-(int)elapsed;
        if(nt_picture_tick(&wait)) return 1205;
        if(!wait) return 0;
        DWORD result=MsgWaitForMultipleObjects(0,NULL,FALSE,
            wait<0?INFINITE:(DWORD)wait,QS_ALLINPUT);
        if(result==WAIT_TIMEOUT) continue;
        if(result==WAIT_FAILED) return -1;
    }
}
