/* Build with tcc -Iwin -o test_sessions.exe win/test_sessions.c -lkernel32.
   Run on a local drive. The connector probes execute this same binary. */
#include <port_sessions.h>

static int has(const WCHAR *key, const WCHAR *value) {
    WCHAR data[64];
    DWORD n = GetEnvironmentVariableW(key, data, 64);
    return n && n < 64 && !wcscmp(value, data);
}
static int connector(void) {
    int tree = has(L"LMX_TREE_MODE", L"panel");
    char answer[32];
    if (tree == has(L"LMX_MIX_MODE", L"client") ||
        tree != has(L"LMX_TREE_TEST", L"tree") ||
        tree != has(L"LMX_WWM_LOCAL", L"1") ||
        !has(L"LMX_MIX_TEST", L"mix") ||
        has(L"LMX_WWM_TEST", L"wwm") ||
        has(L"LMX_COMMANDER_TEST", L"commander")) return 21;
    fputs("diagnostic\n", stderr);
    if (!fgets(answer, sizeof(answer), stdin) || strcmp(answer, "ask\n")) return 22;
    puts(tree ? "tree-ready" : "mix-ready");
    return 0;
}
static int expect(int slot, const char *token, int status) {
    char text[16384];
    DWORD start = GetTickCount();
    int pos = 0;
    while (GetTickCount() - start < 10000 && pos < sizeof(text) - 1) {
        int n = nc_win_read(slot, text + pos, sizeof(text) - pos - 1);
        if (n > 0) pos += n;
        else if (n < 0) {
            int rc = nc_win_wait(slot, 0);
            if (rc >= 0) {
                text[pos] = 0;
                return rc == status && strstr(text, token) &&
                       !strstr(text, "diagnostic") && !strstr(text, "LEAK");
            }
        }
        if (n <= 0) Sleep(5);
    }
    nc_win_wait(slot, 1);
    return 0;
}
static int cancel_book(const char *root, int tty) {
    int slots[3], i;
    DWORD start;
    for (i = 0; i < 3; ++i) {
        int slot = nc_win_spawn(root, "cmd.exe /d /s /c \"set /p X=\"", tty, 24, 80);
        if (slot <= 0) return 0;
        slots[i] = slot;
    }
    for (i = 0; i < 3; ++i) {
        NcWinProcess *p = &nc_processes[slots[i]];
        if (nc_win_wait(slots[i], 2) != -1 || !p->process || p->job ||
            p->input || p->output || p->console) return 0;
    }
    start = GetTickCount();
    for (i = 0; i < 3; ++i) {
        NcWinProcess *p = &nc_processes[slots[i]];
        while (nc_win_wait(slots[i], 0) < 0) {
            if (GetTickCount() - start > 10000) return 0;
            Sleep(5);
        }
        if (p->process || p->closing) return 0;
    }
    return 1;
}
int main(void) {
    char root[] = "/C:/", path[4096];
    WCHAR exe[1024], absolute[1025];
    unsigned char id[16];
    DWORD n;
    int slot, i;
    if (has(L"NC_TEST_CHILD", L"connector")) return connector();
    n = GetModuleFileNameW(NULL, exe, 1024);
    if (!n || n >= 1024 || exe[1] != ':') return 1;
    root[1] = (char)exe[0];
    path[0] = '/';
    for (i = 0; exe[i]; ++i) if (exe[i] == '\\') exe[i] = '/';
    if (!WideCharToMultiByte(CP_UTF8, 0, exe, -1, path + 1, sizeof(path) - 1, NULL, NULL)) return 2;
    if (!nc_win_random16(id)) return 3;
    if (!SetEnvironmentVariableW(L"lmx_mix_test", L"mix") ||
        !SetEnvironmentVariableW(L"LMX_TREE_TEST", L"tree") ||
        !SetEnvironmentVariableW(L"LMX_WWM_TEST", L"wwm") ||
        !SetEnvironmentVariableW(L"LMX_WWM_LOCAL", L"1") ||
        !SetEnvironmentVariableW(L"LMX_COMMANDER_TEST", L"commander")) return 4;
    slot = nc_win_spawn(root, "cmd.exe /d /s /c \"(if defined LMX_MIX_TEST echo LEAK)"
                       "& (if defined LMX_TREE_TEST echo LEAK)"
                       "& (if defined LMX_WWM_TEST echo LEAK)"
                       "& (if defined LMX_WWM_LOCAL echo LEAK)"
                       "& (if defined LMX_COMMANDER_TEST echo LEAK)"
                       "& set /p answer=& set answer& exit /b 7\"", 0, 0, 0);
    if (slot < 1 || nc_win_write(slot, "input\r\n", 7) != 7) return 5;
    nc_win_eof(slot);
    if (!expect(slot, "answer=input", 7)) return 6;
    puts("Pipes, private environment, exit code OK");
    if (!SetEnvironmentVariableW(L"NC_TEST_CHILD", L"connector")) return 7;
    absolute[0] = '/';
    wcscpy(absolute + 1, exe);
    for (i = 0; i < 2; ++i) {
        char *target;
        if (!SetEnvironmentVariableW(i ? L"LMX_TREE_CLIENT" : L"LMX_MIX_CLIENT", absolute) ||
            !(target = nc_win_client_path(i)) || strcmp(path, target)) return 12;
        slot = nc_win_client(target, i);
        if (slot < 1 || nc_win_write(slot, "ask\r\n", 5) != 5) return 8;
        nc_win_eof(slot);
        if (!expect(slot, i ? "tree-ready" : "mix-ready", 0)) return 9;
    }
    puts("Private Mix and tree endpoints, stderr separation OK");
    if (!cancel_book(root, 0)) return 13;
    puts("Batched pipe cancellation and reaping OK");
    if (!nc_conpty_available()) {
        puts("SKIP ConPTY unavailable");
        return 0;
    }
    slot = nc_win_spawn(root, "cmd.exe /d /s /c \"set /p X=& echo NCPTYOK\"", 1, 24, 80);
    if (slot < 1 || nc_win_size(slot, 30, 100) != 0 ||
        nc_win_write(slot, "continue\r", 9) != 9 || !expect(slot, "NCPTYOK", 0)) return 10;
    slot = nc_win_spawn(root, "cmd.exe /d /s /c \"set /p X=\"", 1, 24, 80);
    if (slot < 1 || nc_win_wait(slot, 0) >= 0 || nc_win_wait(slot, 1) < 0) return 11;
    if (!cancel_book(root, 1)) return 14;
    puts("ConPTY input, output, resize, cancel OK");
    return 0;
}
