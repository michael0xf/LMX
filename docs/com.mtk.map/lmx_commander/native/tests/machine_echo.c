/* An owner-selected Windows ConPTY fixture. A unique reply distinguishes
   program output from the console driver's own echo of the input line. */
#include <stdio.h>
#ifdef _WIN32
#include <windows.h>
#include <wchar.h>
#endif

int main(void) {
    char line[128];
#ifdef _WIN32
    int seen=0;
    WCHAR term[64],root[MAX_PATH];
    DWORD mode;
    int owner = GetEnvironmentVariableW(L"TERM",term,64)==14 &&
                !wcscmp(term,L"xterm-256color");
    if (owner) {
        if (!GetEnvironmentVariableW(L"SystemRoot",root,MAX_PATH)) return 11;
        if (GetEnvironmentVariableW(L"LMX_SHARE_PROGRAM",NULL,0)) return 12;
        if (!GetConsoleMode(GetStdHandle(STD_INPUT_HANDLE),&mode))
            return 10000 + (int)GetLastError();
        if (!GetConsoleMode(GetStdHandle(STD_OUTPUT_HANDLE),&mode))
            return 20000 + (int)GetLastError();
    }
#endif
    while (fgets(line, sizeof line, stdin)) {
#ifdef _WIN32
        ++seen;
#endif
        if (printf("reply:%s", line) < 0 || fflush(stdout)) return 1;
    }
#ifdef _WIN32
    if (owner && !seen) return ferror(stdin) ? 14 : 13;
#endif
    return ferror(stdin) != 0;
}
