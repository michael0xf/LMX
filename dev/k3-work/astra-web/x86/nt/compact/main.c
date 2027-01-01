/* NT UI for the same signed catalogue and install commands as the console.
 * Let the loader own its process and CRT (including exit and stdout). */
#include <windows.h>
#include <string.h>

int lmx_compact_run(int argc, char **argv);
#ifdef NT_GDI
static HWND window;
enum { CHECK = 101, LIST, UPDATE, ABOUT, PREVIEW, INSTALL };
static HWND output, module, version;
static HANDLE child, reader;
static char transcript[65536];
static DWORD used;

static void enable_commands(BOOL enable)
{
    int id;
    for (id = CHECK; id <= INSTALL; ++id)
        EnableWindow(GetDlgItem(window, id), enable);
    EnableWindow(module, enable);
    EnableWindow(version, enable);
}

static void start_command(int id)
{
    SECURITY_ATTRIBUTES inherit = { sizeof(inherit), NULL, TRUE };
    STARTUPINFOA startup = {0};
    PROCESS_INFORMATION process;
    HANDLE copy = NULL, writer = NULL, input = INVALID_HANDLE_VALUE;
    char exe[MAX_PATH], command[384], tag[97], name[194];
    DWORD len;
    BOOL ok = FALSE;

    if (child) return;
    switch (id) {
    case CHECK: strcpy(command, "lmx.exe check"); break;
    case LIST: strcpy(command, "lmx.exe install list"); break;
    case UPDATE: strcpy(command, "lmx.exe install list --online --yes"); break;
    case ABOUT: strcpy(command, "lmx.exe about"); break;
    case PREVIEW:
    case INSTALL:
        GetWindowTextA(module, name, sizeof(name));
        if (!*name || strspn(name, "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ.-_+@") != strlen(name)
            || strchr("-_.+@", name[0])) {
            MessageBoxA(window, "Enter a module name or name@platform from the list.", "LMX", MB_OK);
            return;
        }
        GetWindowTextA(version, tag, sizeof(tag));
        if (!*tag || strspn(tag, "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ.-_+") != strlen(tag)
            || tag[0] == '-' || tag[0] == '.') {
            MessageBoxA(window, "Enter a version from the signed list.", "LMX", MB_OK);
            return;
        }
        wsprintfA(command, "lmx.exe install add %s %s --online%s", name, tag,
                  id == INSTALL ? " --yes" : "");
        if (id == INSTALL && MessageBoxA(window, command, "Download and install?",
              MB_YESNO | MB_DEFBUTTON2 | MB_ICONQUESTION) != IDYES) return;
        break;
    default: return;
    }
    len = GetModuleFileNameA(NULL, exe, sizeof(exe));
    if (!len || len >= sizeof(exe)) goto done;
    if (!CreatePipe(&copy, &writer, &inherit, 0)) goto done;
    if (!DuplicateHandle(GetCurrentProcess(), copy, GetCurrentProcess(), &reader,
                         0, FALSE, DUPLICATE_SAME_ACCESS)) goto done;
    input = CreateFileA("NUL", GENERIC_READ, FILE_SHARE_READ | FILE_SHARE_WRITE,
                        &inherit, OPEN_EXISTING, 0, NULL);
    if (input == INVALID_HANDLE_VALUE || !SetTimer(window, 1, 100, NULL)) goto done;
    startup.cb = sizeof(startup);
    startup.dwFlags = STARTF_USESTDHANDLES | STARTF_USESHOWWINDOW;
    startup.wShowWindow = SW_HIDE;
    startup.hStdInput = input;
    startup.hStdOutput = startup.hStdError = writer;
    used = wsprintfA(transcript, "> %s\r\n", command);
    ok = CreateProcessA(exe, command, NULL, NULL, TRUE, 0, NULL, NULL, &startup, &process);
done:
    if (copy) CloseHandle(copy);
    if (writer) CloseHandle(writer);
    if (input != INVALID_HANDLE_VALUE) CloseHandle(input);
    if (!ok) {
        KillTimer(window, 1);
        if (reader) CloseHandle(reader);
        reader = NULL;
        SetWindowTextA(output, "Could not start the loader.");
        return;
    }
    CloseHandle(process.hThread);
    child = process.hProcess;
    enable_commands(FALSE);
    SetWindowTextA(output, transcript);
    SetWindowTextA(window, "LMX Compact - Running");
}

static void poll_output(void)
{
    char buf[2048];
    DWORD pending, got, status, before = used;
    BOOL finished;
    if (!child) return;
    finished = WaitForSingleObject(child, 0) == WAIT_OBJECT_0;
    while (PeekNamedPipe(reader, NULL, 0, NULL, &pending, NULL) && pending) {
        if (!ReadFile(reader, buf, min(pending, sizeof(buf)), &got, NULL) || !got) break;
        if (used + got >= sizeof(transcript)) {
            memmove(transcript, transcript + 16384, used - 16384);
            used -= 16384;
        }
        memcpy(transcript + used, buf, got);
        used += got;
    }
    if (used != before) {
        transcript[used] = 0;
        SetWindowTextA(output, transcript);
    }
    if (finished) {
        KillTimer(window, 1);
        GetExitCodeProcess(child, &status);
        CloseHandle(child);
        CloseHandle(reader);
        child = reader = NULL;
        SetWindowTextA(window, status ? "LMX Compact - Command failed" : "LMX Compact - Done");
        enable_commands(TRUE);
        SetFocus(GetDlgItem(window, LIST));
    }
}

static HWND control(const char *type, const char *label, int id, int x, int y,
                    int width, int height, DWORD flags)
{
    HWND h = CreateWindowA(type, label, WS_VISIBLE | WS_CHILD | WS_TABSTOP | flags,
        x, y, width, height, window, (HMENU)(INT_PTR)id, GetModuleHandleA(NULL), NULL);
    SendMessageA(h, WM_SETFONT, (WPARAM)GetStockObject(DEFAULT_GUI_FONT), TRUE);
    return h;
}

static LRESULT CALLBACK dispatch(HWND h, UINT msg, WPARAM w, LPARAM l)
{
    switch (msg) {
    case WM_CREATE:
        window = h;
        control("BUTTON", "&Check", CHECK, 8, 8, 100, 25, 0);
        control("BUTTON", "&List modules", LIST, 114, 8, 116, 25, 0);
        control("BUTTON", "&Update list online", UPDATE, 236, 8, 152, 25, 0);
        control("BUTTON", "&About", ABOUT, 394, 8, 100, 25, 0);
        module = control("COMBOBOX", "", 0, 8, 42, 142, 120, CBS_DROPDOWN | CBS_AUTOHSCROLL);
        SendMessageA(module, CB_LIMITTEXT, 193, 0);
        SendMessageA(module, CB_ADDSTRING, 0, (LPARAM)"lmx");
        SendMessageA(module, CB_ADDSTRING, 0, (LPARAM)"lmx-terminal");
        SendMessageA(module, CB_SETCURSEL, 0, 0);
        version = control("EDIT", "", 0, 157, 42, 102, 22, WS_BORDER | ES_AUTOHSCROLL);
        SendMessageA(version, EM_LIMITTEXT, 96, 0);
        control("BUTTON", "&Preview", PREVIEW, 266, 40, 102, 25, 0);
        control("BUTTON", "&Install...", INSTALL, 375, 40, 119, 25, 0);
        output = control("EDIT", "Check the loader or list modules. Update the list online before installing.\r\n"
            "Enter a module (name or name@platform) and version from the list, then choose Preview.",
            0, 8, 74, 480, 230, WS_BORDER | ES_MULTILINE | ES_READONLY |
            WS_VSCROLL | WS_HSCROLL | ES_AUTOHSCROLL);
        SendMessageA(output, WM_SETFONT, (WPARAM)GetStockObject(ANSI_FIXED_FONT), TRUE);
        return 0;
    case WM_SIZE:
        if (output) MoveWindow(output, 8, 74, LOWORD(l) - 16, HIWORD(l) - 82, TRUE);
        return 0;
    case WM_GETMINMAXINFO:
        ((MINMAXINFO *)l)->ptMinTrackSize.x = 520;
        ((MINMAXINFO *)l)->ptMinTrackSize.y = 220;
        return 0;
    case WM_COMMAND:
        if (HIWORD(w) == BN_CLICKED) start_command(LOWORD(w));
        return 0;
    case WM_TIMER: poll_output(); return 0;
    case WM_CLOSE:
        if (child) { MessageBeep(MB_ICONEXCLAMATION); return 0; }
        break;
    case WM_DESTROY: PostQuitMessage(0); return 0;
    }
    return DefWindowProcA(h, msg, w, l);
}

static int graphical(void)
{
    WNDCLASSA wc = {0};
    MSG msg;
    wc.lpfnWndProc = dispatch;
    wc.hInstance = GetModuleHandleA(NULL);
    wc.hCursor = LoadCursorA(NULL, IDC_ARROW);
    wc.hbrBackground = (HBRUSH)(COLOR_BTNFACE + 1);
    wc.lpszClassName = "LmxCompact";
    if (!RegisterClassA(&wc) ||
        !CreateWindowA(wc.lpszClassName, "LMX Compact", WS_OVERLAPPEDWINDOW,
            CW_USEDEFAULT, CW_USEDEFAULT, 604, 390, NULL, NULL, wc.hInstance, NULL)) return 1;
    ShowWindow(window, SW_SHOW);
    SetFocus(GetDlgItem(window, CHECK));
    while (GetMessageA(&msg, NULL, 0, 0) > 0) {
        if (!IsDialogMessageA(window, &msg)) {
            TranslateMessage(&msg);
            DispatchMessageA(&msg);
        }
    }
    return 0;
}
#endif

int main(int argc, char **argv)
{
#ifdef NT_GDI
    if (argc == 1) return graphical();
#else
    char *help[] = { argv[0], "install", "--help", NULL };
    if (argc == 1) return lmx_compact_run(3, help);
#endif
    return lmx_compact_run(argc, argv);
}
