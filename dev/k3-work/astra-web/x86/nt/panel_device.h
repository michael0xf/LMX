#ifndef LMX_NT_PANEL_DEVICE_H
#define LMX_NT_PANEL_DEVICE_H
/* GDI and file system adapter for the shared L2 panels. All paths and UI
   calls stay in UTF-16. A vacant path denotes the logical drives view. */
#include <windows.h>
#include <wchar.h>
#include <stdlib.h>
#include <limits.h>

typedef struct {
    WCHAR *name;
    DWORD attrs;
    DWORD size;
    DWORD high;
} NtEntry;

typedef struct {
    WCHAR path[MAX_PATH];
    NtEntry *entry;
    int count, capacity, top, focus;
} NtPane;

static struct {
    HWND hwnd;
    HFONT font;
    int active, height, width, row, key, side, hit, pending;
    NtPane pane[2];
    WCHAR *viewer;
    int first;
} nt;

static void nt_clear(NtPane *p)
{
    for (int i = 0; i < p->count; i++) free(p->entry[i].name);
    free(p->entry);
    *p = (NtPane){0};
}

static int nt_error(const WCHAR *operation, DWORD code)
{
    WCHAR message[384] = L"";
    if (!FormatMessageW(FORMAT_MESSAGE_FROM_SYSTEM | FORMAT_MESSAGE_IGNORE_INSERTS,
                        NULL, code, 0, message, 384, NULL))
        wsprintfW(message, L"Win32 %lu", code);
    MessageBoxW(nt.hwnd, message, operation, MB_ICONEXCLAMATION | MB_OK);
    return -1;
}

static int nt_add(NtPane *p, const WCHAR *name, DWORD attrs, DWORD size, DWORD high)
{
    if (p->count == p->capacity) {
        if (p->capacity > (int)(SIZE_MAX / sizeof(NtEntry) / 2)) return 0;
        int n = p->capacity ? p->capacity * 2 : 16;
        NtEntry *items = realloc(p->entry, n * sizeof(*items));
        if (!items) return 0;
        p->entry = items;
        p->capacity = n;
    }
    WCHAR *copy = malloc((wcslen(name) + 1) * sizeof(WCHAR));
    if (!copy) return 0;
    wcscpy(copy, name);
    p->entry[p->count++] = (NtEntry){copy, attrs, size, high};
    return 1;
}

static int nt_order(const void *a, const void *b)
{
    const NtEntry *x = a, *y = b;
    int d = (y->attrs & FILE_ATTRIBUTE_DIRECTORY) - (x->attrs & FILE_ATTRIBUTE_DIRECTORY);
    return d ? d : _wcsicmp(x->name, y->name);
}

static int nt_join(WCHAR *out, const WCHAR *folder, const WCHAR *name)
{
    size_t n = wcslen(folder);
    int sep = n && folder[n - 1] != L'\\';
    if (n + sep + wcslen(name) >= MAX_PATH) return 0;
    wcscpy(out, folder);
    if (sep) wcscat(out, L"\\");
    wcscat(out, name);
    return 1;
}

/* Populate a new snapshot before replacing the visible list. */
static DWORD nt_read(NtPane *p)
{
    if (!*p->path) {
        DWORD drives = GetLogicalDrives();
        if (!drives) return GetLastError();
        for (int i = 0; i < 26; i++) if (drives & (1u << i)) {
            WCHAR root[] = L"A:\\";
            root[0] += i;
            if (!nt_add(p, root, FILE_ATTRIBUTE_DIRECTORY, 0, 0)) return ERROR_OUTOFMEMORY;
        }
        return 0;
    }
    WCHAR mask[MAX_PATH];
    if (!nt_join(mask, p->path, L"*")) return ERROR_FILENAME_EXCED_RANGE;
    if (!nt_add(p, L"..", FILE_ATTRIBUTE_DIRECTORY, 0, 0)) return ERROR_OUTOFMEMORY;
    WIN32_FIND_DATAW data;
    HANDLE h = FindFirstFileW(mask, &data);
    if (h == INVALID_HANDLE_VALUE) {
        DWORD e = GetLastError();
        return e == ERROR_FILE_NOT_FOUND ? 0 : e;
    }
    do {
        if (!wcscmp(data.cFileName, L".") || !wcscmp(data.cFileName, L"..")) continue;
        if (!nt_add(p, data.cFileName, data.dwFileAttributes, data.nFileSizeLow, data.nFileSizeHigh)) {
            FindClose(h);
            return ERROR_OUTOFMEMORY;
        }
    } while (FindNextFileW(h, &data));
    DWORD err = GetLastError();
    FindClose(h);
    if (err != ERROR_NO_MORE_FILES) return err;
    qsort(p->entry + 1, p->count - 1, sizeof(NtEntry), nt_order);
    return 0;
}

static int panel_rows(void)
{
    int rows = nt.height / nt.row - 3;
    return rows < 1 ? 1 : rows;
}

static void nt_view(const WCHAR *file)
{
    HANDLE h = CreateFileW(file, GENERIC_READ, FILE_SHARE_READ | FILE_SHARE_WRITE, NULL,
                           OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, NULL);
    if (h == INVALID_HANDLE_VALUE) { nt_error(L"View", GetLastError()); return; }
    enum { limit = 65536 };
    char *buf = malloc(limit + 1);
    DWORD got = 0;
    DWORD err = !buf ? ERROR_OUTOFMEMORY : 0;
    if (buf && !ReadFile(h, buf, limit, &got, NULL)) err = GetLastError();
    CloseHandle(h);
    if (!err) {
        buf[got] = 0;
        for (DWORD i = 0; i < got; i++) if (!buf[i]) buf[i] = '.';
        const char *start = buf;
        if (got >= 3 && !memcmp(buf, "\xEF\xBB\xBF", 3)) start += 3;
        int count = MultiByteToWideChar(CP_UTF8, 0, start, -1, NULL, 0);
        if (count < 1) err = ERROR_NO_UNICODE_TRANSLATION;
        else if (!(nt.viewer = malloc(count * sizeof(WCHAR)))) err = ERROR_OUTOFMEMORY;
        else if (!MultiByteToWideChar(CP_UTF8, 0, start, -1, nt.viewer, count)) {
            free(nt.viewer);
            nt.viewer = NULL;
            err = ERROR_NO_UNICODE_TRANSLATION;
        }
        nt.first = 0;
    }
    free(buf);
    if (err) nt_error(L"UTF-8", err);
}

static int panel_list(int side, int index)
{
    NtPane *old = &nt.pane[side], next = {0};
    if (index >= old->count) return -1;
    if (index >= 0 && !wcscmp(old->entry[index].name, L"..")) index = -2;
    if (index >= 0) {
        NtEntry *entry = &old->entry[index];
        if (!nt_join(next.path, old->path, entry->name))
            return nt_error(L"Path", ERROR_FILENAME_EXCED_RANGE);
        if (!(entry->attrs & FILE_ATTRIBUTE_DIRECTORY)) { nt_view(next.path); return -1; }
    } else if (index != -3) {
        wcscpy(next.path, old->path);
        if (index == -2) {
            WCHAR *slash = wcsrchr(next.path, L'\\');
            if (!slash || !slash[1]) *next.path = 0;
            else if (slash == next.path + 2 && next.path[1] == L':') slash[1] = 0;
            else *slash = 0;
        }
    }
    DWORD err = nt_read(&next);
    if (err) { nt_clear(&next); return nt_error(L"Directory", err); }
    nt_clear(old);
    *old = next;
    return old->count;
}

static int panel_action(int key, int side, int index)
{
    NtPane *src = &nt.pane[side], *dst = &nt.pane[1 - side];
    if (index < 0 || index >= src->count) return 0;
    const NtEntry *entry = &src->entry[index];
    if (entry->attrs & FILE_ATTRIBUTE_DIRECTORY) return 0;
    WCHAR from[MAX_PATH], to[MAX_PATH];
    if (!nt_join(from, src->path, entry->name)) { nt_error(L"Path", ERROR_FILENAME_EXCED_RANGE); return 0; }
    if (key == 19) { nt_view(from); return 0; }
    if ((key != 20 && key != 21) || !*dst->path || (entry->attrs & FILE_ATTRIBUTE_REPARSE_POINT)) return 0;
    if (!nt_join(to, dst->path, entry->name)) { nt_error(L"Path", ERROR_FILENAME_EXCED_RANGE); return 0; }
    WCHAR prompt[2 * MAX_PATH + 16];
    const WCHAR *title = key == 20 ? L"Copy file?" : L"Move file?";
    wsprintfW(prompt, L"%s\n\n%s", from, to);
    if (MessageBoxW(nt.hwnd, prompt, title, MB_ICONQUESTION | MB_YESNO | MB_DEFBUTTON2) != IDYES) return 0;
    if (key == 20 ? CopyFileW(from, to, TRUE) : MoveFileW(from, to)) return 1;
    nt_error(title, GetLastError());
    return 0;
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

static const WCHAR *nt_next_line(const WCHAR *s)
{
    const WCHAR *eol = wcschr(s, L'\n');
    return eol ? eol + 1 : s + wcslen(s);
}

/* Layout and hit testing use the same list of available operations. */
static int nt_buttons(int *buttons)
{
    const NtPane *p = &nt.pane[nt.active], *other = &nt.pane[1 - nt.active];
    int n = 0;
    buttons[n++] = 9;
    buttons[n++] = 17;
    if (p->focus >= 0 && p->focus < p->count) {
        DWORD attrs = p->entry[p->focus].attrs;
        if (!(attrs & FILE_ATTRIBUTE_DIRECTORY)) {
            buttons[n++] = 19;
            if (*other->path && _wcsicmp(p->path, other->path) &&
                !(attrs & FILE_ATTRIBUTE_REPARSE_POINT)) {
                buttons[n++] = 20;
                buttons[n++] = 21;
            }
        }
    }
    buttons[n++] = 12;
    buttons[n++] = 18;
    return n;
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
        static const WCHAR *labels[] = {
            [9] = L"Tab", [17] = L"F2 Drives", [19] = L"F3 View", [20] = L"F5 Copy",
            [21] = L"F6 Move", [12] = L"Ctrl+R Refresh", [18] = L"F\u03b1 Exit"
        };
        int buttons[7], total = nt_buttons(buttons);
        for (int i = 0; i < total; i++) {
            int a = i * nt.width / total, b = (i+1) * nt.width / total;
            nt_cell(dc, a, (rows+2)*nt.row, b-a-1, NT_BLACK, NT_CYAN, labels[buttons[i]]);
        }
    }
    SelectObject(dc, saved);
}

static void nt_queue(int key, int side, int index)
{
    if (nt.viewer && key != 18) {
        int n = (key == 3 || key == 4) ? panel_rows() : (key == 7 || key == 8) ? 3 : 1;
        if (key == 11) { free(nt.viewer); nt.viewer = NULL; }
        if (key == 5) nt.first = 0;
        if (key == 1 || key == 3 || key == 7) {
            while (n-- && nt.first) {
                nt.first--;
                while (nt.first && nt.viewer[nt.first-1] != L'\n') nt.first--;
            }
        }
        if (key == 2 || key == 4 || key == 8) {
            while (n--) {
                const WCHAR *next = nt_next_line(nt.viewer + nt.first);
                if (!*next) break;
                nt.first = (int)(next - nt.viewer);
            }
        }
        key = 0;
        side = -1;
    }
    nt.pending = 1;
    nt.key = key;
    nt.side = side;
    nt.hit = index;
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
        int key = 0;
        switch (w) {
        case VK_UP: key=1; break;
        case VK_DOWN: key=2; break;
        case VK_PRIOR: key=3; break;
        case VK_NEXT: key=4; break;
        case VK_HOME: key=5; break;
        case VK_END: key=6; break;
        case VK_TAB: key=9; break;
        case VK_RETURN: key=10; break;
        case VK_BACK: key=11; break;
        case 'R': if (GetKeyState(VK_CONTROL)<0) key=12; break;
        case VK_LEFT: key=13; break;
        case VK_RIGHT: key=14; break;
        case VK_ESCAPE: key=nt.viewer?11:18; break;
        case VK_F10: key=18; break;
        case VK_F2: key=17; break;
        case VK_F3: key=19; break;
        case VK_F5: key=20; break;
        case VK_F6: key=21; break;
        }
        if (key >= 19 && key <= 21) {
            int buttons[7], n = nt_buttons(buttons), available = 0;
            for (int i = 0; i < n; i++) if (buttons[i] == key) available = 1;
            if (!available) key = 0;
        }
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
    nt.row = 16;
    nt.font = CreateFontW(-nt.row,0,0,0,FW_NORMAL,0,0,0,DEFAULT_CHARSET,
                          OUT_DEFAULT_PRECIS,CLIP_DEFAULT_PRECIS,NONANTIALIASED_QUALITY,
                          FIXED_PITCH | FF_MODERN,L"");
    if (!nt.font) return 0;
    HDC dc = GetDC(NULL);
    HFONT old = SelectObject(dc, nt.font);
    TEXTMETRICW tm;
    if (GetTextMetricsW(dc, &tm) && tm.tmHeight > 0) nt.row = tm.tmHeight;
    SelectObject(dc, old);
    ReleaseDC(NULL, dc);
    DWORD size = GetModuleFileNameW(NULL, nt.pane[0].path, MAX_PATH);
    if (!size || size >= MAX_PATH) { DeleteObject(nt.font); return 0; }
    WCHAR *slash = wcsrchr(nt.pane[0].path, L'\\');
    if (!slash) { DeleteObject(nt.font); return 0; }
    if (slash == nt.pane[0].path + 2 && nt.pane[0].path[1] == L':') slash++;
    *slash = 0;
    nt.hwnd = CreateWindowExW(0,wc.lpszClassName,L"LMX Commander  /  NT x86",WS_OVERLAPPEDWINDOW,
        CW_USEDEFAULT,CW_USEDEFAULT,GetSystemMetrics(SM_CXSCREEN)*9/10,GetSystemMetrics(SM_CYSCREEN)*9/10,
        NULL,NULL,wc.hInstance,NULL);
    if (!nt.hwnd) { DeleteObject(nt.font); return 0; }
    ShowWindow(nt.hwnd,SW_SHOW);
    return 1;
}

static void panel_begin(int active) { nt.active = active; }
static void panel_draw(int side, int top, int focus)
{
    nt.pane[side].top = top;
    nt.pane[side].focus = focus;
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
static void panel_close(void)
{
    DestroyWindow(nt.hwnd);
    DeleteObject(nt.font);
    free(nt.viewer);
    nt_clear(&nt.pane[0]);
    nt_clear(&nt.pane[1]);
}
#endif
