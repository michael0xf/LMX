/* Native console test. Run from TERM in a dedicated console, without redirection. */
#include <windows.h>
#include <stdio.h>
#include <string.h>
#include "panel_device.h"

static int event(WORD vk, DWORD mods, int expected, int expected_side)
{
    INPUT_RECORD r = {0};
    DWORD n = 0;
    int side, hit;
    r.EventType = KEY_EVENT;
    r.Event.KeyEvent.bKeyDown = TRUE;
    r.Event.KeyEvent.wVirtualKeyCode = vk;
    r.Event.KeyEvent.dwControlKeyState = mods;
    r.Event.KeyEvent.wRepeatCount = 1;
    if (!WriteConsoleInputW(term.input,&r,1,&n) || n!=1) return 0;
    int key;
    do { key = panel_event(&side,&hit); } while (!key);
    if (key != expected || side != expected_side)
        fprintf(stderr,"vk=%u code=%d side=%d\n",vk,key,side);
    return key==expected && side==expected_side;
}

static int exercise(void)
{
    if (panel_list(0,-1)<1 || panel_list(1,-3)<1) { fputs("list failed",stderr); return 0; }
    panel_begin(0);
    panel_draw(0,0,0);
    panel_draw(1,0,0);
    panel_end();
    WCHAR buf[6];
    DWORD n = 0;
    COORD pos = {term.area.Left+nt.width/2,term.area.Top};
    if (!ReadConsoleOutputCharacterW(term.screen,buf,6,pos,&n) ||
        n!=6 || memcmp(buf,L"Drives",6*sizeof(WCHAR))) {
        fprintf(stderr,"read screen %d x %d, n=%lu, err=%lu",nt.width,nt.height,n,GetLastError());
        return 0;
    }
    /* Exercise the real F3 text path and read back the console cells. */
    if (nt_read_view(L"..\\SRC\\VIEW.TXT") || !nt.viewer) return 0;
    panel_end();
    pos.X = term.area.Left + 11; /* "LMX UTF-8: " */
    pos.Y = term.area.Top + 1;
    if (!ReadConsoleOutputCharacterW(term.screen,buf,6,pos,&n) || n!=6 ||
        memcmp(buf,L"\u041f\u0440\u0438\u0432\u0435\u0442",sizeof(buf))) {
        fputs("Cyrillic console output failed. Select Lucida Console and retry.\n",stderr);
        return 0;
    }
    nt_queue(11,-1,-1);
    panel_end();
    return event(VK_TAB,0,9,-1) && event(VK_RIGHT,0,14,-1) &&
           event(VK_F2,LEFT_ALT_PRESSED,17,1) && event('R',LEFT_CTRL_PRESSED,12,-1) &&
           event(VK_F10,0,18,-1);
}

int main(void)
{
    if (!panel_open()) return 2;
    int ok = exercise();
    panel_close();
    DWORD mode;
    if (!GetConsoleMode(term.input,&mode) || mode!=term.mode) { fputs("mode failed",stderr); ok=0; }
    puts(ok ? "Terminal screen, keys and input mode: PASS" : "Terminal: FAIL");
    return ok ? 0 : 1;
}
