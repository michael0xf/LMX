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

static int nt_error(const WCHAR *, DWORD);
static int nt_confirm(int, const WCHAR *, const WCHAR *);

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

static DWORD nt_read_view(const WCHAR *file)
{
    HANDLE h = CreateFileW(file, GENERIC_READ, FILE_SHARE_READ | FILE_SHARE_WRITE, NULL,
                           OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, NULL);
    if (h == INVALID_HANDLE_VALUE) return GetLastError();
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
    return err;
}

static void nt_view(const WCHAR *file)
{
    DWORD err = nt_read_view(file);
    if (err) nt_error(L"View", err);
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
    if (!nt_confirm(key, from, to)) return 0;
    if (key == 20 ? CopyFileW(from, to, TRUE) : MoveFileW(from, to)) return 1;
    nt_error(key == 20 ? L"Copy" : L"Move", GetLastError());
    return 0;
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

static void panel_begin(int active) { nt.active = active; }
static void panel_draw(int side, int top, int focus)
{
    nt.pane[side].top = top;
    nt.pane[side].focus = focus;
}

static int nt_start_path(void)
{
    DWORD size = GetModuleFileNameW(NULL, nt.pane[0].path, MAX_PATH);
    if (!size || size >= MAX_PATH) return 0;
    WCHAR *slash = wcsrchr(nt.pane[0].path, L'\\');
    if (!slash) return 0;
    if (slash == nt.pane[0].path + 2 && nt.pane[0].path[1] == L':') slash++;
    *slash = 0;
    return 1;
}

static int nt_key(int w, int ctrl)
{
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
    case 'R': if (ctrl) key=12; break;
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
    return key;
}

#ifdef LMX_NT_TERMINAL
#include "terminal.h"
#else
#include "gdi.h"
#endif

static void panel_close(void)
{
    nt_close_device();
    free(nt.viewer);
    nt_clear(&nt.pane[0]);
    nt_clear(&nt.pane[1]);
}
#endif
