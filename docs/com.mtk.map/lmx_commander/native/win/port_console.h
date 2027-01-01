#ifndef NC_WINDOWS_CONSOLE
#define NC_WINDOWS_CONSOLE
#include <windows.h>
#include <io.h>
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <wchar.h>
#include "assets.h"
#include <port_wheel.h>
#define nc_drives 1

/* The CRT's multibyte functions use the ANSI code page on older systems.
   The L2 decoder needs a whole scalar, including a possible surrogate pair. */
typedef unsigned int NcRune;
static size_t nc_decode(NcRune *ch, const char *s, size_t available, mbstate_t *state) {
    unsigned b, n;
    WCHAR w[2];
    int k;
    if (!available || !s) return (size_t)-1;
    b = (unsigned char)*s;
    if (b < 128) { *ch = b; return b != 0; }
    if (b < 194 || b > 244) return (size_t)-1;
    n = b < 224 ? 2 : b < 240 ? 3 : 4;
    if (n > available) return (size_t)-1;
    for (k=1; k<(int)n; k++) if (!s[k]) return (size_t)-1;
    k = MultiByteToWideChar(CP_UTF8, MB_ERR_INVALID_CHARS, s, n, w, 2);
    if (!k) return (size_t)-1;
    *ch = k == 1 ? w[0] : 65536u + ((w[0]-0xd800u)<<10) + w[1]-0xdc00u;
    return n;
}
static size_t nc_encode(char *s, NcRune ch, mbstate_t *state) {
    WCHAR w[2];
    int n;
    if (ch > 0x10ffff || (ch >= 0xd800 && ch < 0xe000)) return (size_t)-1;
    w[0] = ch < 65536 ? ch : 0xd800 + ((ch-65536)>>10);
    w[1] = 0xdc00 + (ch & 1023);
    n = WideCharToMultiByte(CP_UTF8,0,w,ch < 65536 ? 1 : 2,s,4,0,0);
    return n ? (size_t)n : (size_t)-1;
}
static int nc_width(NcRune ch) {
    WORD flags;
    WCHAR w = (WCHAR)ch;
    if (ch < 32 || (ch >= 127 && ch < 160)) return -1;
    if (ch >= 65536) return ch >= 0x1f300 ? 2 : 1;
    if (!GetStringTypeW(CT_CTYPE3,&w,1,&flags)) return -1;
    if (flags & (C3_NONSPACING | C3_VOWELMARK) || ch == 0x200d ||
        (ch >= 0x200b && ch <= 0x200f) || (ch >= 0x202a && ch <= 0x202e) ||
        (ch >= 0x2060 && ch <= 0x206f) || ch == 0xfeff) return 0;
    return flags & C3_FULLWIDTH ? 2 : 1;
}
static NcRune nc_case(NcRune ch, DWORD flag) {
    WCHAR w = (WCHAR)ch, result;
    return ch < 65536 && LCMapStringW(LOCALE_INVARIANT,flag,&w,1,&result,1) ? result : ch;
}
#define nc_lower(c) nc_case((c),LCMAP_LOWERCASE)
#define nc_upper(c) nc_case((c),LCMAP_UPPERCASE)

static HANDLE nc_in, nc_out;
static DWORD nc_in_mode, nc_out_mode;
static UINT nc_old_cp;
static int nc_raw;
static volatile LONG nc_stopped;
static BOOL WINAPI nc_interrupt(DWORD event) {
    InterlockedExchange(&nc_stopped,1);
    return event == CTRL_C_EVENT || event == CTRL_BREAK_EVENT;
}
static void nc_restore(void) {
    if (!nc_raw) return;
    nc_raw = 0;
    fputs("\033[m\033[?25h\033[?7h\033[?1049l",stdout);
    fflush(stdout);
    SetConsoleMode(nc_in,nc_in_mode);
    SetConsoleMode(nc_out,nc_out_mode);
    SetConsoleOutputCP(nc_old_cp);
    SetConsoleCtrlHandler(nc_interrupt,FALSE);
}
static int nc_capture(void) {
    nc_in = GetStdHandle(STD_INPUT_HANDLE);
    nc_out = GetStdHandle(STD_OUTPUT_HANDLE);
    nc_old_cp = GetConsoleOutputCP();
    if (!nc_old_cp || !GetConsoleMode(nc_in,&nc_in_mode) ||
        !GetConsoleMode(nc_out,&nc_out_mode)) return 0;
    if (!SetConsoleMode(nc_out,nc_out_mode | ENABLE_PROCESSED_OUTPUT | 4)) return 0;
    nc_raw = 1;
    if (!SetConsoleMode(nc_in,ENABLE_WINDOW_INPUT | ENABLE_MOUSE_INPUT | 0x80) ||
        !SetConsoleOutputCP(CP_UTF8) || !SetConsoleCtrlHandler(nc_interrupt,TRUE)) {
        nc_restore();
        return 0;
    }
    atexit(nc_restore);
    fputs("\033[?1049h\033[?7l",stdout);
    return 1;
}
static int nc_geometry(int *width, int *height) {
    CONSOLE_SCREEN_BUFFER_INFO info;
    if (!GetConsoleScreenBufferInfo(nc_out,&info)) return 0;
    *width = 1+info.srWindow.Right-info.srWindow.Left;
    *height = 1+info.srWindow.Bottom-info.srWindow.Top;
    return 1;
}
static int nc_key(WORD key, int alt) {
    if (key >= VK_F1 && key <= VK_F12)
        return (alt && key <= VK_F2 ? 1501 : 1001) + key-VK_F1;
    switch (key) {
    case VK_UP: return 1101;
    case VK_DOWN: return 1102;
    case VK_PRIOR: return 1103;
    case VK_NEXT: return 1104;
    case VK_HOME: return 1105;
    case VK_END: return 1106;
    case VK_LEFT: return 1107;
    case VK_RIGHT: return 1108;
    case VK_INSERT: return 1109;
    case VK_DELETE: return 1110;
    }
    return 0;
}
static int nc_event(int timeout, char *text, int *x, int *y) {
    static WCHAR high;
    INPUT_RECORD rec;
    KEY_EVENT_RECORD *k;
    DWORD got;
    int alt, code;
    NcRune ch;
    size_t n;
    if (nc_stopped) return -1;
    if (WaitForSingleObject(nc_in,timeout) != WAIT_OBJECT_0) return 0;
    if (!ReadConsoleInputW(nc_in,&rec,1,&got) || !got) return -1;
    if (rec.EventType == MOUSE_EVENT) {
        MOUSE_EVENT_RECORD *m = &rec.Event.MouseEvent;
        if ((m->dwButtonState & 1) || !m->dwEventFlags || m->dwEventFlags == MOUSE_WHEELED) {
            CONSOLE_SCREEN_BUFFER_INFO info;
            if (!GetConsoleScreenBufferInfo(nc_out,&info)) return 0;
            *x = m->dwMousePosition.X-info.srWindow.Left;
            *y = m->dwMousePosition.Y-info.srWindow.Top;
            if (m->dwEventFlags == MOUSE_WHEELED) return nc_wheel_key((SHORT)HIWORD(m->dwButtonState));
            if (m->dwEventFlags==MOUSE_MOVED) return 1211;
            return (m->dwButtonState & 1) ? 1202 : 1212;
        }
    }
    if (rec.EventType != KEY_EVENT) return 0;
    k = &rec.Event.KeyEvent;
    if (!k->bKeyDown) return 0;
    alt = (k->dwControlKeyState & (LEFT_ALT_PRESSED|RIGHT_ALT_PRESSED))
          && !(k->dwControlKeyState & (LEFT_CTRL_PRESSED|RIGHT_CTRL_PRESSED));
    if (k->wVirtualKeyCode == VK_TAB && (k->dwControlKeyState & (LEFT_CTRL_PRESSED|RIGHT_CTRL_PRESSED)))
        return (k->dwControlKeyState & SHIFT_PRESSED) ? 1512 : 1511;
    if (k->wVirtualKeyCode == VK_APPS || (k->wVirtualKeyCode == VK_F10 && (k->dwControlKeyState & SHIFT_PRESSED))) return 1513;
    if (k->wVirtualKeyCode == VK_TAB && (k->dwControlKeyState & SHIFT_PRESSED)) return 1111;
    if (k->dwControlKeyState & (LEFT_CTRL_PRESSED | RIGHT_CTRL_PRESSED)) {
        if (k->wVirtualKeyCode == VK_UP || k->wVirtualKeyCode == VK_DOWN)
            return 1215+(k->wVirtualKeyCode == VK_DOWN);
        if (k->wVirtualKeyCode == VK_LEFT || k->wVirtualKeyCode == VK_RIGHT)
            return 1217+(k->wVirtualKeyCode == VK_RIGHT);
        if (k->wVirtualKeyCode == VK_HOME) return 1112;
        if (k->wVirtualKeyCode == VK_END) return 1113;
    }
    code = nc_key(k->wVirtualKeyCode,alt);
    if (code) { high=0; return code; }
    ch = k->uChar.UnicodeChar;
    if (!ch) return 0;
    if (ch >= 0xd800 && ch < 0xdc00) { high = (WCHAR)ch; return 0; }
    if (high && ch >= 0xdc00 && ch < 0xe000)
        ch = 65536u + ((high-0xd800u)<<10) + ch-0xdc00u;
    high=0;
    if (ch < 32) return ch;
    if (alt && ch < 128) return 1300 + (ch >= 'A' && ch <= 'Z' ? ch+32 : ch);
    n = nc_encode(text,ch,NULL);
    if (n > 4) return 0;
    text[n]=0;
    return 2000;
}
#endif
