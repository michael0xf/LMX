#ifndef NC_WIN_PORT_SESSIONS_H
#define NC_WIN_PORT_SESSIONS_H
#include <windows.h>
#include <stdlib.h>
#include <string.h>
#include <wchar.h>
#ifndef NC_OWNER_TERMINAL
#include <port_files.h>
#endif

/* System boundary for the L2 session book and its single trusted connector.
   Keep all Win32 handles pointer-sized, including HPCON on 64-bit systems. */
typedef struct {
    HANDLE process, job, input, output, console, closing;
    const char *io_call;
    DWORD io_error, pid;
#ifdef NC_NT32
    int redirected;
#endif
} NcWinProcess;
static NcWinProcess nc_processes[19];
static int nc_child_pid(int slot) {
    if (slot < 1 || slot > 18 || !nc_processes[slot].process) return 0;
    return (int)nc_processes[slot].pid;
}

typedef struct { STARTUPINFOW si; void *attributes; } NcWinStartup;
typedef BOOL (WINAPI *NcAttrInit)(void *, DWORD, DWORD, SIZE_T *);
typedef BOOL (WINAPI *NcAttrSet)(void *, DWORD, DWORD_PTR, void *, SIZE_T, void *, SIZE_T *);
typedef void (WINAPI *NcAttrFree)(void *);
typedef HRESULT (WINAPI *NcPtyCreate)(COORD, HANDLE, HANDLE, DWORD, HANDLE *);
typedef HRESULT (WINAPI *NcPtySize)(HANDLE, COORD);
typedef void (WINAPI *NcPtyClose)(HANDLE);
typedef HANDLE (WINAPI *NcJobCreate)(LPSECURITY_ATTRIBUTES, LPCWSTR);
typedef BOOL (WINAPI *NcJobSet)(HANDLE, JOBOBJECTINFOCLASS, void *, DWORD);
typedef BOOL (WINAPI *NcJobAssign)(HANDLE, HANDLE);

/* TinyCC's import library predates STARTUPINFOEX and ConPTY. Ordinary
   redirected commands don't depend on the availability of ConPTY. */
#define NC_KERNEL(type, name) ((type)GetProcAddress(GetModuleHandleW(L"kernel32.dll"), name))
static int nc_conpty_available(void) {
    return NC_KERNEL(NcPtyCreate, "CreatePseudoConsole") &&
           NC_KERNEL(NcPtySize, "ResizePseudoConsole") &&
           NC_KERNEL(NcPtyClose, "ClosePseudoConsole");
}
#ifdef NC_NT32
#include "terminal.h"
BOOLEAN WINAPI nt_random(void *,ULONG) __asm__("_SystemFunction036@8");
#endif
static int nc_win_random16(void *bytes) {
    typedef LONG (WINAPI *RandomBytes)(void *, unsigned char *, ULONG, ULONG);
    WCHAR path[MAX_PATH + 16];
    UINT n = GetSystemDirectoryW(path, MAX_PATH);
    HMODULE module;
    RandomBytes random;
    int ok;
    if (!n || n >= MAX_PATH) return 0;
    wcscpy(path + n, L"\\bcrypt.dll");
    module = LoadLibraryW(path);
    random = module ? (RandomBytes)GetProcAddress(module, "BCryptGenRandom") : NULL;
    if (!random) {
        if (module) FreeLibrary(module);
#ifdef NC_NT32
        return nt_random(bytes,16);
#else
        return 0;
#endif
    }
    ok = random(NULL, bytes, 16, 2 /* system preferred RNG */) == 0;
    FreeLibrary(module);
    return ok;
}

static void nc_win_drop(HANDLE *h) {
    if (*h && *h != INVALID_HANDLE_VALUE) CloseHandle(*h);
    *h = NULL;
}
static DWORD WINAPI nc_release_console(void *h) {
    NC_KERNEL(NcPtyClose, "ClosePseudoConsole")(h);
    return 0;
}
/* On older Windows ClosePseudoConsole can wait for the final output.
   Transfer only HPCON to the helper. The book owns its completion handle. */
static int nc_win_close_console(NcWinProcess *p) {
    if (!p->console) return 1;
    p->closing = CreateThread(NULL, 0, nc_release_console, p->console, 0, NULL);
    if (!p->closing) return 0;
    p->console = NULL;
    return 1;
}
static void nc_win_dispose(NcWinProcess *p) {
    nc_win_drop(&p->job); /* kill the entire subtree, not just cmd.exe */
    nc_win_drop(&p->input);
    nc_win_drop(&p->output);
    nc_win_drop(&p->closing);
    /* Also covers creation failure after both pipe ends are closed. */
    if (p->console) nc_release_console(p->console);
    p->console = NULL;
    nc_win_drop(&p->process);
#ifdef NC_NT32
    p->redirected=0;
#endif
}

#ifdef NC_OWNER_TERMINAL
/* The owner launches only its configured interactive program. The
   environment for that program has no connector or user settings. */
static WCHAR *nc_win_environment(int kind) {
    WCHAR *env = calloc(MAX_PATH + 48, sizeof(WCHAR));
    UINT n;
    (void)kind;
    if (!env) return NULL;
    wcscpy(env, L"SystemRoot=");
    n = GetWindowsDirectoryW(env + 11, MAX_PATH);
    if (!n || n >= MAX_PATH) { free(env); return NULL; }
    wcscpy(env + 12 + n, L"TERM=xterm-256color");
    return env;
}
#else
/* Build a private, double-NUL-terminated Unicode environment. Never change
   the Commander's environment, even temporarily. Windows names ignore case.
   0 shell; 1 Mix client; 2 tree client (also needs Mix credentials). */
static WCHAR *nc_win_environment(int kind) {
    WCHAR *env = GetEnvironmentStringsW(), *row, *end, *copy;
    const WCHAR *extra = kind == 2 ? L"LMX_TREE_MODE=panel" :
                         kind == 1 ? L"LMX_MIX_MODE=client" : NULL;
    if (!env) return NULL;
    for (end = env; *end; end += wcslen(end) + 1) {}
    copy = calloc(end - env + 32, sizeof(WCHAR));
    if (copy) {
        end = copy;
        for (row = env; *row; row += wcslen(row) + 1) {
            if ((!_wcsnicmp(row, L"LMX_WWM_", 8) &&
                 (kind != 2 || _wcsicmp(row, L"LMX_WWM_LOCAL=1"))) ||
                !_wcsnicmp(row, L"LMX_COMMANDER_", 14) ||
                (kind != 2 && !_wcsnicmp(row, L"LMX_TREE_", 9)) ||
                (!kind && !_wcsnicmp(row, L"LMX_MIX_", 8)) ||
                !_wcsnicmp(row, L"LMX_TREE_MODE=", 14) ||
                !_wcsnicmp(row, L"LMX_MIX_MODE=", 13)) continue;
            if (extra && _wcsicmp(extra, row) < 0) {
                wcscpy(end, extra);
                end += wcslen(extra) + 1;
                extra = NULL;
            }
            wcscpy(end, row);
            end += wcslen(row) + 1;
        }
        if (extra) wcscpy(end, extra);
    }
    FreeEnvironmentStringsW(env);
    return copy;
}

#endif
#ifdef NC_NT32
#include "child.h"
#endif
static int nc_win_create(int slot, const WCHAR *exe, WCHAR *line, const WCHAR *cwd,
                         int kind, int tty, int rows, int cols) {
    NcAttrInit init = NC_KERNEL(NcAttrInit, "InitializeProcThreadAttributeList");
    NcAttrSet update = NC_KERNEL(NcAttrSet, "UpdateProcThreadAttribute");
    NcAttrFree release = NC_KERNEL(NcAttrFree, "DeleteProcThreadAttributeList");
    NcJobCreate create = NC_KERNEL(NcJobCreate, "CreateJobObjectW");
    NcJobSet set = NC_KERNEL(NcJobSet, "SetInformationJobObject");
    NcJobAssign assign = NC_KERNEL(NcJobAssign, "AssignProcessToJobObject");
    NcWinProcess *p = &nc_processes[slot];
    NcWinStartup startup = {0};
    PROCESS_INFORMATION pi = {0};
    JOBOBJECT_EXTENDED_LIMIT_INFORMATION limit = {0};
    HANDLE child[3] = {NULL, NULL, NULL};
    WCHAR *env = NULL;
    SIZE_T bytes = 0;
    DWORD mode = PIPE_NOWAIT;
    DWORD flags = CREATE_SUSPENDED | CREATE_UNICODE_ENVIRONMENT | 0x00080000;
    int initialized = 0, ok = 0, i;
    if (p->process || (tty && !nc_conpty_available())) return -1;
    if (!init || !update || !release || !create || !set || !assign) {
#ifdef NC_NT32
        if (!kind && !tty) return nt_child(slot,exe,line,cwd);
#endif
        return -1;
    }
    env = nc_win_environment(kind);
    if (!env) return -1;
    startup.si.cb = sizeof(startup);
    init(NULL, 1, 0, &bytes);
    if (!bytes || !(startup.attributes = malloc(bytes)) ||
        !init(startup.attributes, 1, 0, &bytes)) goto done;
    initialized = 1;
    limit.BasicLimitInformation.LimitFlags = JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE;
    p->job = create(NULL, NULL);
    if (!p->job || !set(p->job, JobObjectExtendedLimitInformation, &limit, sizeof(limit)))
        goto done;
    if (!CreatePipe(&child[0], &p->input, NULL, 65536) ||
        !CreatePipe(&p->output, &child[1], NULL, 65536) ||
        !SetNamedPipeHandleState(p->input, &mode, NULL, NULL)) goto done;
    if (tty) {
        COORD size;
        size.X = (SHORT)cols;
        size.Y = (SHORT)rows;
        if (NC_KERNEL(NcPtyCreate, "CreatePseudoConsole")(size, child[0], child[1], 0, &p->console) < 0 ||
            !update(startup.attributes, 0, 0x00020016 /* PSEUDOCONSOLE */,
                    p->console, sizeof(HANDLE), NULL, NULL)) goto done;
        /* An owner whose own input or output is redirected would hand those handles to the
           program in place of the pseudoconsole's. Named and left empty, they are taken from
           the console (Win32 error 6 at the first read otherwise). */
        startup.si.dwFlags = STARTF_USESTDHANDLES;
    } else {
        flags |= CREATE_NO_WINDOW;
        startup.si.dwFlags = STARTF_USESTDHANDLES;
        startup.si.hStdInput = child[0];
        startup.si.hStdOutput = child[1];
        if (kind) {
            child[2] = CreateFileW(L"NUL", GENERIC_WRITE, FILE_SHARE_READ | FILE_SHARE_WRITE,
                                   NULL, OPEN_EXISTING, 0, NULL);
            if (child[2] == INVALID_HANDLE_VALUE) goto done;
        }
        startup.si.hStdError = kind ? child[2] : child[1];
        for (i = 0; i < (kind ? 3 : 2); ++i)
            if (!SetHandleInformation(child[i], HANDLE_FLAG_INHERIT, HANDLE_FLAG_INHERIT))
                goto done;
        if (!update(startup.attributes, 0, 0x00020002 /* HANDLE_LIST */,
                    child, (kind ? 3 : 2) * sizeof(HANDLE), NULL, NULL)) goto done;
    }
    if (!CreateProcessW(exe, line, NULL, NULL, !tty, flags, env, cwd, &startup.si, &pi))
        goto done;
    p->process = pi.hProcess;
    p->pid = pi.dwProcessId;
    if (!assign(p->job, p->process) || ResumeThread(pi.hThread) == (DWORD)-1) {
        TerminateProcess(p->process, 255);
        goto done;
    }
    p->io_call = NULL;
    p->io_error = 0;
    ok = 1;
done:
    nc_win_drop(&pi.hThread);
    /* ConPTY owns the input reader and output writer now. Keep the
       opposite ends (p->input and p->output) for the session. */
    for (i = 0; i < 3; ++i) nc_win_drop(&child[i]);
    if (initialized) release(startup.attributes);
    free(startup.attributes);
    free(env);
    if (!ok) nc_win_dispose(p);
    return ok ? slot : -1;
}

#ifndef NC_OWNER_TERMINAL
#include "../port_ide_debug.h"
/* As with a shell job, keep user input and the two output streams on pipes.
   The script is one argument to this executable, never a cmd.exe command. */
static int nc_win_script(const char *cwd, const char *path) {
    WCHAR exe[4096], *file, *folder, *line;
    DWORD n = GetModuleFileNameW(NULL, exe, 4096);
    int slot, result = -1;
    for (slot = 1; slot <= 17 && nc_processes[slot].process; ++slot) {}
    if (slot > 17 || !n || n >= 4096 || !path || strchr(path, '"')) return -1;
    if (nc_dbg_token(path) ||
        (path[0] == '-' && path[1] == 'p' && path[2] && strspn(path + 2, "0123456789") == strlen(path + 2)) ||
        (path[0] == '-' && path[1] && strspn(path + 1, "0123456789") == strlen(path + 1))) {
        WCHAR arg[64], command[4192];
        if (!MultiByteToWideChar(CP_UTF8, 0, path, -1, arg, 64)) return -1;
        folder = nc_win_path(cwd);
        if (!folder) return -1;
        wcscpy(command, L"\"");
        wcscat(command, exe);
        wcscat(command, L"\" --run ");
        wcscat(command, arg);
        result = nc_win_create(slot, exe, command, folder + 4, 0, 0, 0, 0);
        free(folder);
        return result;
    }
    file = nc_win_path(path);
    folder = nc_win_path(cwd);
    if (file && folder) {
        line = malloc((n + wcslen(file) + 16) * sizeof(WCHAR));
        if (line) {
            wcscpy(line, L"\"");
            wcscat(line, exe);
            wcscat(line, L"\" --run \"");
            wcscat(line, file + 4);
            wcscat(line, L"\"");
            result = nc_win_create(slot, exe, line, folder + 4, 0, 0, 0, 0);
            free(line);
        }
    }
    free(folder);
    free(file);
    return result;
}
/* Direct application path from the validated local catalogue. Give
   CreateProcessW the executable independently from the quoted argv[0]. */
static int nc_win_application(const char *cwd, const char *path, int rows, int cols) {
    WCHAR *exe, *folder, *line;
    int slot, result = -1;
    for (slot = 1; slot <= 17 && nc_processes[slot].process; ++slot) {}
    if (slot > 17 || !path || !nc_drive(path[0]) || path[1] != ':' ||
        (path[2] != '\\' && path[2] != '/') || strchr(path, '"')) return -1;
    exe = nc_win_path(path);
    folder = nc_win_path(cwd);
    if (exe && folder) {
        line = malloc((wcslen(exe) + 3) * sizeof(WCHAR));
        if (line) {
            wcscpy(line, L"\"");
            wcscat(line, exe + 4);
            wcscat(line, L"\"");
            result = nc_win_create(slot, exe, line, folder + 4, 0, 1, rows, cols);
            free(line);
        }
    }
    free(folder);
    free(exe);
    return result;
}
/* Only the bare local command has an alternate terminal. Never substitute
   cmd for an installed program or for an arbitrary interactive command. */
static int nc_win_local_shell(const char *cwd,const char *cmd,int rows,int cols) {
#ifdef NC_NT32
    int slot, result = -1;
    WCHAR *folder, *env;
    if (_stricmp(cmd,"cmd") && _stricmp(cmd,"cmd.exe")) return -1;
    for (slot = 1; slot <= 17 && nc_processes[slot].process; ++slot) {}
    if (slot > 17 || !(folder=nc_win_path(cwd))) return -1;
    env=nc_win_environment(0);
    if (env) {
        NcWinProcess *p=&nc_processes[slot];
        result=nt_tty_open(slot,folder+4,env,rows,cols,&p->process,&p->pid);
        free(env);
    }
    free(folder);
    return result;
#else
    return -1;
#endif
}
static int nc_win_spawn(const char *cwd, const char *cmd, int tty, int rows, int cols) {
    WCHAR exe[MAX_PATH + 16], line[4160], *folder;
    UINT n = GetSystemDirectoryW(exe, MAX_PATH);
    int slot, result;
    for (slot = 1; slot <= 17 && nc_processes[slot].process; ++slot) {}
    if (slot > 17 || !n || n >= MAX_PATH ||
        !MultiByteToWideChar(CP_UTF8, MB_ERR_INVALID_CHARS, cmd, -1, line, 4160)) return -1;
    wcscpy(exe + n, L"\\cmd.exe");
    folder = nc_win_path(cwd);
    if (!folder) return -1;
    /* cmd's current directory must use DOS syntax rather than \\?\ syntax. */
    result = nc_win_create(slot, exe, line, folder + 4, 0, tty, rows, cols);
    free(folder);
    return result;
}
/* The narrow CRT getenv may substitute '?' in a non-ASCII executable
   name. Resolve the configured connector from Win32's Unicode environment.
   This scratch buffer only lives until the next call on the UI thread. */
static char *nc_win_read_setting(const WCHAR *key) {
    static char utf8[32768 * 3];
    DWORD n = GetEnvironmentVariableW(key, NULL, 0), got;
    WCHAR *path;
    int ok;
    if (!n || n > 32768 || !(path = malloc(n * sizeof(WCHAR)))) return NULL;
    got = GetEnvironmentVariableW(key, path, n);
    ok = got && got < n &&
         WideCharToMultiByte(CP_UTF8, 0x80, path, -1, utf8, sizeof(utf8), NULL, NULL);
    free(path);
    return ok ? utf8 : NULL;
}
static char *nc_win_client_path(int tree) {
    return nc_win_read_setting(tree ? L"LMX_TREE_CLIENT" : L"LMX_MIX_CLIENT");
}
static char *nc_win_env(const char *name) {
    WCHAR key[64];
    if (!MultiByteToWideChar(CP_UTF8, MB_ERR_INVALID_CHARS, name, -1, key, 64)) return NULL;
    return nc_win_read_setting(key);
}
static int nc_win_client(const char *path, int tree) {
    WCHAR *exe, *line;
    int result = -1;
    if (!path || path[0] != '/' || !nc_drive(path[1]) || path[2] != ':' ||
        (path[3] != '/' && path[3] != '\\')) return -1;
    exe = nc_win_path(path);
    if (!exe) return -1;
    line = malloc((wcslen(exe) + 3) * sizeof(WCHAR));
    if (line) {
        wcscpy(line, L"\"");
        wcscat(line, exe);
        wcscat(line, L"\"");
        result = nc_win_create(18, exe, line, NULL, tree ? 2 : 1, 0, 0, 0);
        free(line);
    }
    free(exe);
    return result;
}
#endif
static int nc_win_size(int slot, int rows, int cols) {
#ifdef NC_NT32
    if (nt_tty_active(slot)) return nt_tty_size(slot,rows,cols);
#endif
    COORD size;
    if (slot < 1 || slot > 17 || !nc_processes[slot].console) return -1;
    size.X = (SHORT)cols;
    size.Y = (SHORT)rows;
    return NC_KERNEL(NcPtySize, "ResizePseudoConsole")(nc_processes[slot].console, size) < 0 ? -1 : 0;
}
static void nc_win_eof(int slot) {
    if (slot > 0 && slot <= 18) nc_win_drop(&nc_processes[slot].input);
}
/* Snapshot before any handle cleanup or process-status query can
   overwrite the calling thread's Win32 error. Zero denotes a local
   decision (already closed, EOF), never a fabricated WriteFile error. */
static int nc_win_failure(NcWinProcess *p, const char *call, DWORD error) {
    p->io_call = call;
    p->io_error = error;
    return -1;
}
static int nc_win_read(int slot, char *data, int count) {
#ifdef NC_NT32
    if (nt_tty_active(slot)) return nt_tty_read(slot,data,count);
#endif
    NcWinProcess *p;
    DWORD ready = 0, n = 0;
    if (slot <= 0 || slot > 18 || count <= 0) return -1;
    p = &nc_processes[slot];
    if (!p->output) return nc_win_failure(p,"output closed",0);
    if (p->job && WaitForSingleObject(p->process, 0) == WAIT_OBJECT_0) {
        nc_win_drop(&p->job);
        nc_win_drop(&p->input);
    }
    if (!p->job && !nc_win_close_console(p))
        return nc_win_failure(p,"CreateThread",GetLastError());
    if (!PeekNamedPipe(p->output, NULL, 0, NULL, &ready, NULL))
        return nc_win_failure(p,"PeekNamedPipe",GetLastError());
    if (!ready) return 0;
    if (ready > (DWORD)count) ready = count;
    if (!ReadFile(p->output, data, ready, &n, NULL))
        return nc_win_failure(p,"ReadFile",GetLastError());
    return n ? (int)n : nc_win_failure(p,"EOF",0);
}
static int nc_win_write(int slot, const char *data, int count) {
#ifdef NC_NT32
    if (nt_tty_active(slot)) return nt_tty_write(slot,data,count);
#endif
    DWORD n = 0;
    if (slot <= 0 || slot > 18 || count <= 0) return -1;
    NcWinProcess *p = &nc_processes[slot];
    if (!p->input) return nc_win_failure(p,"input closed",0);
    if (WriteFile(p->input, data, (DWORD)count, &n, NULL)) return (int)n;
    DWORD error = GetLastError();
    return error == ERROR_PIPE_BUSY ? 0 : nc_win_failure(p,"WriteFile",error);
}
static int nc_win_wait(int slot, int cancel) {
    NcWinProcess *p;
    DWORD status = 255;
    if (slot <= 0 || slot > 18 || !nc_processes[slot].process) return 255;
    p = &nc_processes[slot];
    if (cancel) {
#ifdef NC_NT32
        if (nt_tty_active(slot)) nt_tty_stop(slot);
        else if (p->redirected && WaitForSingleObject(p->process,0)==WAIT_TIMEOUT)
            TerminateProcess(p->process,255);
#endif
        nc_win_drop(&p->job);
        if (cancel == 2) {
            /* Commander polls with mode 0 after requesting all stops.
               No more output is wanted on this path. */
            nc_win_drop(&p->input);
            nc_win_drop(&p->output);
            nc_win_close_console(p);
            return -1;
        }
        /* The connector and standalone terminal use one-shot cancellation. */
        if (WaitForSingleObject(p->process, 2000)==WAIT_TIMEOUT) return -1;
    } else if (WaitForSingleObject(p->process, 0) == WAIT_TIMEOUT ||
               (p->closing && WaitForSingleObject(p->closing, 0) == WAIT_TIMEOUT)) return -1;
    if (!GetExitCodeProcess(p->process, &status) || status > 0x7fffffffU) status = 255;
#ifdef NC_NT32
    nt_tty_drop(slot);
#endif
    nc_win_dispose(p);
    return (int)status;
}
#undef NC_KERNEL
#endif
