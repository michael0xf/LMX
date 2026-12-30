#ifndef LMX_NT_FILES_H
#define LMX_NT_FILES_H
#include <windows.h>

/* The kernel uses UTF-8, including for the path to its own graph. Avoid
   feeding a path in the system ANSI code page into the UTF-8 file doors. */
static DWORD lmx_nt_filename(HMODULE module, char *buffer, DWORD size)
{
    WCHAR path[MAX_PATH];
    DWORD got = GetModuleFileNameW(module, path, MAX_PATH);
    if (!got || got >= MAX_PATH || !size || size > INT_MAX) return 0;
    int used = WideCharToMultiByte(CP_UTF8, 0, path, -1, buffer, (int)size, NULL, NULL);
    return used ? (DWORD)(used - 1) : 0;
}
static char *lmx_nt_cwd(char *buffer, int size)
{
    WCHAR path[MAX_PATH];
    DWORD got = GetCurrentDirectoryW(MAX_PATH, path);
    if (!got || got >= MAX_PATH || size <= 0) return NULL;
    return WideCharToMultiByte(CP_UTF8, 0, path, -1, buffer, size, NULL, NULL) ? buffer : NULL;
}
static inline BOOL lmx_nt_replace(const char *from, const char *to, DWORD flags)
{
    WCHAR source[MAX_PATH], target[MAX_PATH];
    if (!MultiByteToWideChar(CP_UTF8, 0, from, -1, source, MAX_PATH) ||
        !MultiByteToWideChar(CP_UTF8, 0, to, -1, target, MAX_PATH)) return FALSE;
    return MoveFileExW(source, target, flags);
}
#endif
