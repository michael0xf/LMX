/* NT console front end. Keep the caller's screen and input mode intact. */
static struct {
    HANDLE input, screen, prior;
    DWORD mode;
    SMALL_RECT area;
} term;

static void term_line(int x, int y, int width, WORD color, const WCHAR *s)
{
    CHAR_INFO cells[256];
    if (width < 1 || y < 0 || y >= nt.height) return;
    if (width > 256) width = 256;
    for (int i=0; i<width; ++i) {
        WCHAR ch = L' ';
        if (*s && *s != L'\r' && *s != L'\n') ch = *s++;
        cells[i].Char.UnicodeChar = ch < 32 ? L' ' : ch;
        cells[i].Attributes = color;
    }
    SMALL_RECT area = {term.area.Left+x, term.area.Top+y,
                       term.area.Left+x+width-1, term.area.Top+y};
    WriteConsoleOutputW(term.screen, cells, (COORD){width,1}, (COORD){0,0}, &area);
}

static int term_prompt(const WCHAR *title, const WCHAR *a, const WCHAR *b)
{
    term_line(0,0,nt.width,0x4f,title);
    term_line(0,1,nt.width,0x1f,a);
    term_line(0,2,nt.width,0x1f,b);
    term_line(0,3,nt.width,0x70,*b ? L"Y: confirm   N/Esc: cancel" : L"Enter: return");
    INPUT_RECORD rec;
    DWORD n;
    while (ReadConsoleInputW(term.input,&rec,1,&n) && n) {
        if (rec.EventType != KEY_EVENT || !rec.Event.KeyEvent.bKeyDown) continue;
        WORD vk = rec.Event.KeyEvent.wVirtualKeyCode;
        if (*b && vk == 'Y') return 1;
        if (vk == VK_ESCAPE || vk == 'N' || vk == VK_RETURN) break;
    }
    return 0;
}

static int nt_error(const WCHAR *operation, DWORD code)
{
    WCHAR text[384] = L"Win32 error";
    FormatMessageW(FORMAT_MESSAGE_FROM_SYSTEM | FORMAT_MESSAGE_IGNORE_INSERTS,
                   NULL,code,0,text,384,NULL);
    term_prompt(operation,text,L"");
    return -1;
}

static int nt_confirm(int key, const WCHAR *from, const WCHAR *to)
{
    return term_prompt(key == 20 ? L"Copy file?" : L"Move file?",from,to);
}

static int term_size(void)
{
    CONSOLE_SCREEN_BUFFER_INFO info;
    if (!GetConsoleScreenBufferInfo(term.screen,&info)) return 0;
    term.area = info.srWindow;
    nt.width = term.area.Right-term.area.Left+1;
    nt.height = term.area.Bottom-term.area.Top+1;
    return 1;
}

static void nt_close_device(void)
{
    SetConsoleMode(term.input,term.mode);
    SetConsoleActiveScreenBuffer(term.prior);
    CloseHandle(term.screen);
}

static int panel_open(void)
{
    nt.row = 1;
    term.input = GetStdHandle(STD_INPUT_HANDLE);
    term.prior = GetStdHandle(STD_OUTPUT_HANDLE);
    if (!nt_start_path() || !GetConsoleMode(term.input,&term.mode)) return 0;
    term.screen = CreateConsoleScreenBuffer(GENERIC_READ|GENERIC_WRITE,
        FILE_SHARE_READ|FILE_SHARE_WRITE,NULL,CONSOLE_TEXTMODE_BUFFER,NULL);
    if (term.screen == INVALID_HANDLE_VALUE) return 0;
    CONSOLE_CURSOR_INFO cursor = {25,FALSE};
    SetConsoleCursorInfo(term.screen,&cursor);
    if (!SetConsoleActiveScreenBuffer(term.screen) || !term_size() ||
        !SetConsoleMode(term.input,ENABLE_WINDOW_INPUT)) {
        nt_close_device();
        return 0;
    }
    return 1;
}

static void panel_end(void)
{
    if (nt.viewer) {
        const WCHAR *s = nt.viewer + nt.first;
        term_line(0,0,nt.width,0x30,L"UTF-8   PgUp/PgDn   Esc: close");
        for (int i=1; i<nt.height; ++i) {
            term_line(0,i,nt.width,0x1f,s);
            s = nt_next_line(s);
        }
        return;
    }
    int rows = panel_rows();
    for (int side=0; side<2; ++side) {
        NtPane *p = &nt.pane[side];
        int x = side*(nt.width/2), w = (side+1)*nt.width/2-x;
        term_line(x,0,w,side==nt.active ? 0x30 : 0x1b,*p->path ? p->path : L"Drives");
        for (int i=0; i<2*rows; ++i) {
            int j = p->top+i, col = i/rows;
            NtEntry *e = j < p->count ? &p->entry[j] : NULL;
            WORD attr = e && (e->attrs & FILE_ATTRIBUTE_DIRECTORY) ? 0x1f : 0x1b;
            if (side==nt.active && j==p->focus) attr = 0x30;
            term_line(x+col*(w/2),1+i%rows,col ? w-w/2 : w/2,attr,e ? e->name : L"");
        }
        term_line(x,rows+1,w,0x17,p->focus>=0 && p->focus<p->count ?
                  p->entry[p->focus].name : L"");
    }
    term_line(0,nt.height-1,nt.width,0x70,L"Tab Switch  F2 Drives  F3 View  F5 Copy  F6 Move  Ctrl+R Refresh  F10 Exit");
}

static int panel_event(int *side, int *index)
{
    *side = *index = -1;
    INPUT_RECORD rec;
    DWORD n;
    while (ReadConsoleInputW(term.input,&rec,1,&n) && n) {
        if (rec.EventType == WINDOW_BUFFER_SIZE_EVENT) return term_size() ? 0 : 18;
        if (rec.EventType != KEY_EVENT || !rec.Event.KeyEvent.bKeyDown) continue;
        KEY_EVENT_RECORD k = rec.Event.KeyEvent;
        int key = nt_key(k.wVirtualKeyCode,k.dwControlKeyState & (LEFT_CTRL_PRESSED|RIGHT_CTRL_PRESSED));
        if ((k.dwControlKeyState & (LEFT_ALT_PRESSED|RIGHT_ALT_PRESSED)) &&
            (k.wVirtualKeyCode == VK_F1 || k.wVirtualKeyCode == VK_F2)) {
            *side = k.wVirtualKeyCode == VK_F2;
            key = 17;
        }
        if (!key) continue;
        nt_queue(key,*side,-1);
        *side = nt.side;
        nt.pending = 0;
        return nt.key;
    }
    return 18;
}
