/* Win32 window front end for the shared NT panels. */
static int nt_error(const WCHAR *operation, DWORD code)
{
    WCHAR message[384] = L"";
    if (!FormatMessageW(FORMAT_MESSAGE_FROM_SYSTEM | FORMAT_MESSAGE_IGNORE_INSERTS,
                        NULL, code, 0, message, 384, NULL))
        wsprintfW(message, L"Win32 %lu", code);
    MessageBoxW(nt.hwnd, message, operation, MB_ICONEXCLAMATION | MB_OK);
    return -1;
}

static int nt_confirm(int key, const WCHAR *from, const WCHAR *to)
{
    WCHAR prompt[2 * MAX_PATH + 16];
    const WCHAR *title = key == 20 ? L"Copy file?" : L"Move file?";
    wsprintfW(prompt, L"%s\n\n%s", from, to);
    return MessageBoxW(nt.hwnd, prompt, title, MB_ICONQUESTION | MB_YESNO | MB_DEFBUTTON2) == IDYES;
}

#define NT_BLUE RGB(1,1,128)
#define NT_CYAN RGB(0,170,170)
#define NT_BRIGHT RGB(85,255,255)
#define NT_WHITE RGB(255,255,255)
#define NT_BLACK RGB(0,0,0)

static void nt_cell(HDC dc, int x, int y, int w, COLORREF fg, COLORREF bg, const WCHAR *s)
{
    RECT r = {x, y, x + w, y + nt.row};
    SetTextColor(dc, fg);
    SetBkColor(dc, bg);
    ExtTextOutW(dc, x + 3, y, ETO_OPAQUE | ETO_CLIPPED, &r, s, (UINT)wcslen(s), NULL);
}

/* Match the visible label to the actual NT font and button hit box. */
static const WCHAR *nt_label(HDC dc, int key, int width)
{
    static const WCHAR *full[] = {
        [9] = L"Tab", [17] = L"F2 Drives", [19] = L"F3 View", [20] = L"F5 Copy",
        [21] = L"F6 Move", [12] = L"Ctrl+R Refresh", [18] = L"F\u03b1 Exit"
    };
    static const WCHAR *short_label[] = {
        [9] = L"Tab", [17] = L"F2", [19] = L"F3", [20] = L"F5",
        [21] = L"F6", [12] = L"Ctrl+R", [18] = L"F\u03b1"
    };
    SIZE size;
    if (GetTextExtentPoint32W(dc,full[key],(int)wcslen(full[key]),&size) &&
        size.cx + 6 <= width) return full[key];
    if (key == 12 && (!GetTextExtentPoint32W(dc,L"Ctrl+R",6,&size) ||
                      size.cx + 6 > width)) return L"^R";
    return short_label[key];
}

static void nt_paint(HDC dc)
{
    HFONT saved = SelectObject(dc, nt.font);
    RECT area = {0, 0, nt.width, nt.height};
    HBRUSH fill = CreateSolidBrush(NT_BLUE);
    FillRect(dc, &area, fill);
    DeleteObject(fill);
    int rows = panel_rows();
    if (nt.viewer) {
        const WCHAR *s = nt.viewer + nt.first;
        nt_cell(dc, 0, 0, nt.width, NT_BLACK, NT_CYAN, L"F3  UTF-8  (first 64 KiB)    PgUp  PgDn    Esc");
        SetTextColor(dc, NT_WHITE);
        SetBkColor(dc, NT_BLUE);
        for (int i = 1; i <= rows + 2 && *s; i++) {
            const WCHAR *end = nt_next_line(s);
            int len = (int)(end - s);
            while (len && (s[len-1] == L'\r' || s[len-1] == L'\n')) len--;
            if (len) TextOutW(dc, 4, i*nt.row, s, len > 2048 ? 2048 : len);
            s = end;
        }
    } else {
        HBRUSH rule = CreateSolidBrush(NT_BRIGHT);
        for (int side = 0; side < 2; side++) {
            NtPane *p = &nt.pane[side];
            int half = nt.width / 2, x = side * half;
            nt_cell(dc, x, 0, half, side == nt.active ? NT_BLACK : NT_BRIGHT,
                    side == nt.active ? NT_CYAN : NT_BLUE, *p->path ? p->path : L"Drives");
            for (int i = 0; i < rows * 2 && p->top + i < p->count; i++) {
                const NtEntry *e = &p->entry[p->top + i];
                int active = (side == nt.active && p->focus == p->top + i);
                COLORREF fg = (e->attrs & FILE_ATTRIBUTE_DIRECTORY) ? NT_WHITE : NT_BRIGHT;
                nt_cell(dc, x + (i / rows) * (half / 2), (1 + i % rows) * nt.row, half / 2,
                        active ? NT_BLACK : fg, active ? NT_CYAN : NT_BLUE, e->name);
            }
            if (p->focus >= 0 && p->focus < p->count) {
                const NtEntry *e = &p->entry[p->focus];
                WCHAR text[MAX_PATH + 40];
                if (e->attrs & FILE_ATTRIBUTE_DIRECTORY) wsprintfW(text, L"<DIR> %s", e->name);
                else if (e->high) wsprintfW(text, L">4 GiB  %s", e->name);
                else wsprintfW(text, L"%lu B  %s", e->size, e->name);
                nt_cell(dc, x, (rows+1)*nt.row, half, NT_BRIGHT, NT_BLUE, text);
            }
            for (int col = 0; col < 2; col++) {
                int line = x + col * (half/2);
                RECT r = {line, col ? nt.row : 0, line + (col ? 1 : 2), (rows + 1) * nt.row};
                FillRect(dc, &r, rule);
            }
        }
        DeleteObject(rule);
        int buttons[7], total = nt_buttons(buttons);
        for (int i = 0; i < total; i++) {
            int a = i * nt.width / total, b = (i+1) * nt.width / total;
            nt_cell(dc, a, (rows+2)*nt.row, b-a-1, NT_BLACK, NT_CYAN, nt_label(dc, buttons[i], b-a-1));
        }
    }
    SelectObject(dc, saved);
}

static LRESULT CALLBACK nt_proc(HWND h, UINT msg, WPARAM w, LPARAM l)
{
    switch (msg) {
    case WM_CLOSE: nt_queue(18, -1, -1); return 0;
    case WM_ERASEBKGND: return 1;
    case WM_PAINT: {
        PAINTSTRUCT ps;
        HDC dc = BeginPaint(h, &ps);
        nt_paint(dc);
        EndPaint(h, &ps);
        return 0;
    }
    case WM_SIZE:
        nt.width = LOWORD(l);
        nt.height = HIWORD(l);
        nt_queue(0,-1,-1);
        return 0;
    case WM_GETMINMAXINFO:
        ((MINMAXINFO *)l)->ptMinTrackSize.x = 400;
        ((MINMAXINFO *)l)->ptMinTrackSize.y = 200;
        return 0;
    case WM_MOUSEWHEEL:
        nt_queue((short)HIWORD(w) > 0 ? 7 : 8, -1, -1);
        return 0;
    case WM_LBUTTONDOWN: case WM_LBUTTONDBLCLK: {
        int x = LOWORD(l), y = HIWORD(l)/nt.row, rows = panel_rows();
        if (nt.viewer || nt.width < 4 || x >= nt.width) return 0;
        if (y == rows+2) {
            int buttons[7], total = nt_buttons(buttons);
            for (int i = 0; i < total; i++) {
                if (x >= i*nt.width/total && x < (i+1)*nt.width/total-1) {
                    nt_queue(buttons[i], -1, -1);
                    break;
                }
            }
        } else {
            int side = x >= nt.width/2;
            int col = x - side*(nt.width/2) >= nt.width/4;
            int index = (y > 0 && y <= rows) ? nt.pane[side].top + col*rows + y-1 : -1;
            nt_queue(msg == WM_LBUTTONDBLCLK ? 16 : 15, side, index);
        }
        return 0;
    }
    case WM_SYSKEYDOWN:
        if (w == VK_F10) { nt_queue(18,-1,-1); return 0; }
        if (w == VK_F1 || w == VK_F2) { nt_queue(17, w == VK_F2, -1); return 0; }
        break;
    case WM_KEYDOWN: {
        int key = nt_key((int)w, GetKeyState(VK_CONTROL)<0);
        if (key) nt_queue(key,-1,-1);
        return 0;
    }
    }
    return DefWindowProcW(h,msg,w,l);
}

static int panel_open(void)
{
    WNDCLASSW wc = {0};
    wc.style = CS_DBLCLKS;
    wc.lpfnWndProc = nt_proc;
    wc.hInstance = GetModuleHandleW(NULL);
    wc.hCursor = LoadCursorW(NULL, MAKEINTRESOURCEW(32512));
    wc.lpszClassName = L"LmxCommanderNT";
    if (!RegisterClassW(&wc)) return 0;
    nt.row = 14;
    nt.font = CreateFontW(-nt.row,0,0,0,FW_NORMAL,0,0,0,DEFAULT_CHARSET,
                          OUT_DEFAULT_PRECIS,CLIP_DEFAULT_PRECIS,NONANTIALIASED_QUALITY,
                          FIXED_PITCH | FF_MODERN,L"Lucida Console");
    if (!nt.font) return 0;
    HDC dc = GetDC(NULL);
    HFONT old = SelectObject(dc, nt.font);
    TEXTMETRICW tm;
    if (GetTextMetricsW(dc, &tm) && tm.tmHeight > 0) nt.row = tm.tmHeight;
    SelectObject(dc, old);
    ReleaseDC(NULL, dc);
    if (!nt_start_path()) { DeleteObject(nt.font); return 0; }
    /* CW_USEDEFAULT may cascade the bottom row behind the NT taskbar. */
    RECT work;
    if (!SystemParametersInfoW(SPI_GETWORKAREA,0,&work,0))
        work = (RECT){0,0,GetSystemMetrics(SM_CXSCREEN),GetSystemMetrics(SM_CYSCREEN)};
    int w = work.right - work.left, h = work.bottom - work.top;
    nt.hwnd = CreateWindowExW(0,wc.lpszClassName,L"LMX Commander  /  NT x86",WS_OVERLAPPEDWINDOW,
        work.left+w/20,work.top+h/20,w*9/10,h*9/10,
        NULL,NULL,wc.hInstance,NULL);
    if (!nt.hwnd) { DeleteObject(nt.font); return 0; }
    ShowWindow(nt.hwnd,SW_SHOW);
    return 1;
}

static void panel_end(void)
{
    InvalidateRect(nt.hwnd, NULL, FALSE);
    UpdateWindow(nt.hwnd);
}
static int panel_event(int *side, int *index)
{
    MSG msg;
    while (!nt.pending) {
        if (GetMessageW(&msg,NULL,0,0) <= 0) return 18;
        TranslateMessage(&msg);
        DispatchMessageW(&msg);
    }
    nt.pending = 0;
    *side = nt.side;
    *index = nt.hit;
    return nt.key;
}
static void nt_close_device(void)
{
    DestroyWindow(nt.hwnd);
    DeleteObject(nt.font);
}
