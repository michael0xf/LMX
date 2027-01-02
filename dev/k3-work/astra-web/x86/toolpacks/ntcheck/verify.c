/* Run each Full operation in a separate working directory, using only Win32.
   calls.exe and lmx_full.dll stay together in the parent directory. */
#define _WIN32_WINNT 0x0400
#define WINVER 0x0400
#include <windows.h>
#include <stdio.h>
#include <string.h>
#include "expected.h"

static int one(const char *exe, unsigned i)
{
    char dir[32], cmd[64], data[4096];
    PROCESS_INFORMATION process;
    STARTUPINFOA si;
    SECURITY_ATTRIBUTES inherit = { sizeof(inherit), NULL, TRUE };
    DWORD code = 1;
    FILE *f;
    size_t count, r, w;
    int launched, ok;
    sprintf(dir, "case%03u", i);
    sprintf(cmd, "calls.exe %u", i);
    if (!CreateDirectoryA(dir, NULL) || !SetCurrentDirectoryA(dir))
        return 0;
    memset(&si, 0, sizeof(si));
    si.cb = sizeof(si);
    si.dwFlags = STARTF_USESTDHANDLES;
    si.hStdInput = CreateFileA("NUL", GENERIC_READ, FILE_SHARE_READ | FILE_SHARE_WRITE,
                               &inherit, OPEN_EXISTING, 0, NULL);
    si.hStdOutput = CreateFileA("actual.txt", GENERIC_WRITE, 0, &inherit, CREATE_NEW, 0, NULL);
    si.hStdError = CreateFileA("error.txt", GENERIC_WRITE, 0, &inherit, CREATE_NEW, 0, NULL);
    launched = si.hStdInput != INVALID_HANDLE_VALUE && si.hStdOutput != INVALID_HANDLE_VALUE &&
        si.hStdError != INVALID_HANDLE_VALUE &&
        CreateProcessA(exe, cmd, NULL, NULL, TRUE, 0, NULL, NULL, &si, &process);
    CloseHandle(si.hStdInput);
    CloseHandle(si.hStdOutput);
    CloseHandle(si.hStdError);
    if (launched) {
        CloseHandle(process.hThread);
        if (WaitForSingleObject(process.hProcess, 120000) != WAIT_OBJECT_0) {
            TerminateProcess(process.hProcess, 1);
            WaitForSingleObject(process.hProcess, 5000);
        } else if (!GetExitCodeProcess(process.hProcess, &code)) {
            code = 1;
        }
        CloseHandle(process.hProcess);
    }
    ok = 0;
    f = fopen("actual.txt", "rb");
    if (f) {
        count = fread(data, 1, sizeof(data), f);
        for (r = w = 0; r < count; ++r) {
            if (data[r] == '\r' && r + 1 < count && data[r+1] == '\n') ++r;
            data[w++] = data[r];
        }
        ok = launched && !code && feof(f) && !ferror(f) &&
            w == strlen(tests[i].output) && !memcmp(data, tests[i].output, w);
        fclose(f);
    }
    printf("%s %03u %s exit=%lu\n", ok ? "PASS" : "FAIL", i, tests[i].name, (unsigned long)code);
    fflush(stdout);
    return SetCurrentDirectoryA("..") && ok;
}

int main(void)
{
    char exe[MAX_PATH];
    DWORD size = GetFullPathNameA("calls.exe", sizeof(exe), exe, NULL);
    unsigned i, passed = 0, count = sizeof(tests) / sizeof(tests[0]);
    if (!size || size >= sizeof(exe) || count != 198) return 2;
    SetErrorMode(SEM_FAILCRITICALERRORS | SEM_NOGPFAULTERRORBOX | SEM_NOOPENFILEERRORBOX);
    for (i = 0; i < count; ++i) passed += one(exe, i);
    printf("Full calls %u/%u\n", passed, count);
    return passed == count ? 0 : 1;
}
