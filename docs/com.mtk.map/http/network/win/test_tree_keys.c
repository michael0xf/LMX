/* Native test. Only touches disposable fixtures below the user's TEMP. */
#include "port_tree_keys.h"
#include <stdio.h>
#include <wchar.h>
#ifdef __TINYC__
__declspec(dllimport) DWORD WINAPI SetSecurityInfo(HANDLE, DWORD, SECURITY_INFORMATION,
                                                   PSID, PSID, PACL, PACL);
#endif

/* Simulate a file or folder whose DACL has gained a second ACE. */
static int widen(const WCHAR *path) {
    MixPinDir d;
    DWORD world[(SECURITY_MAX_SID_SIZE + 3) / 4];
    DWORD length = sizeof world;
    memset(&d, 0, sizeof d);
    if (!mix_pin_security(&d) || !CreateWellKnownSid(WinWorldSid, NULL, world, &length) ||
        !AddAccessAllowedAce((PACL)d.access, ACL_REVISION, FILE_READ_ATTRIBUTES, world))
        return 0;
    HANDLE h = CreateFileW(path, READ_CONTROL | WRITE_DAC, FILE_SHARE_READ | FILE_SHARE_WRITE,
        NULL, OPEN_EXISTING, FILE_FLAG_BACKUP_SEMANTICS | FILE_FLAG_OPEN_REPARSE_POINT, NULL);
    if (h == INVALID_HANDLE_VALUE) return 0;
    DWORD result = SetSecurityInfo(h, 1, DACL_SECURITY_INFORMATION | PROTECTED_DACL_SECURITY_INFORMATION,
                                   NULL, NULL, (PACL)d.access, NULL);
    CloseHandle(h);
    return result == ERROR_SUCCESS;
}

#define CHECK(x) do { if (!(x)) { \
    fprintf(stderr, "test_tree_keys.c line %d: %s (Win32 %lu)\n", \
            __LINE__, #x, (unsigned long)GetLastError()); goto done; } } while (0)

int main(void) {
    WCHAR base[MAX_PATH], folder[MAX_PATH], secret[MAX_PATH], pin[MAX_PATH], extra[MAX_PATH];
    WCHAR orders[MAX_PATH];
    char path[4 * MAX_PATH];
    DWORD n, count;
    HANDLE raw = INVALID_HANDLE_VALUE;
    void *d = NULL;
    int result = 1, ours = 0;
    BYTE sample[32], value[32], wire[4097], zero[32] = {0};
    typedef BOOL (WINAPI *HardLink)(LPCWSTR,LPCWSTR,LPSECURITY_ATTRIBUTES);
    HardLink link = (HardLink)GetProcAddress(GetModuleHandleW(L"kernel32.dll"), "CreateHardLinkW");
    for (int i = 0; i < 32; ++i) sample[i] = (BYTE)(i + 1);
    n = GetTempPathW(MAX_PATH, base);
    CHECK(n && n < MAX_PATH - 32);
    CHECK(GetTempFileNameW(base, L"mix", 0, folder));
    CHECK(DeleteFileW(folder));
    wcscat(wcscpy(secret, folder), L"\\secret");
    wcscat(wcscpy(pin, folder), L"\\1.pub");
    wcscat(wcscpy(extra, folder), L"\\extra");
    wcscat(wcscpy(orders, folder), L"\\to-orders.pub");
    CHECK(WideCharToMultiByte(CP_UTF8, 0, folder, -1, path, sizeof path, NULL, NULL));
    CHECK(!lmx_pins_open(path, 0));
    d = lmx_pins_open(path, 1);
    CHECK(d);
    ours = 1;
    CHECK(!lmx_pins_open(path, 1));
    CHECK(!lmx_pins_create(d, "../secret", sample));
    CHECK(!mix_pin_name("to-.pub") && !mix_pin_name("to-sub/dir.pub"));
    CHECK(mix_pin_name("to-012345678901234567890123456789_-.pub"));
    CHECK(!mix_pin_name("to-012345678901234567890123456789_-0.pub"));
    CHECK(lmx_pins_create(d, "to-orders.pub", sample));
    CHECK(!lmx_pins_read(d, "to-Orders.pub", value));
    CHECK(lmx_pins_read(d, "to-orders.pub", value) && !memcmp(value, sample, 32));
    CHECK(lmx_pins_create(d, "secret", sample));
    CHECK(!lmx_pins_create(d, "secret", zero));
    lmx_pins_close(d);
    d = lmx_pins_open(path, 0);
    CHECK(d && lmx_pins_read(d, "secret", value) && !memcmp(value, sample, 32));
    raw = CreateFileW(secret, GENERIC_READ, 0, NULL, OPEN_EXISTING, 0, NULL);
    CHECK(raw != INVALID_HANDLE_VALUE);
    CHECK(ReadFile(raw, wire, sizeof wire, &count, NULL) && count > 32 && count < sizeof wire);
    CloseHandle(raw);
    raw = INVALID_HANDLE_VALUE;
    for (n = 0; n + 32 <= count; ++n) CHECK(memcmp(wire + n, sample, 32));
    CHECK(MoveFileW(secret, pin));
    CHECK(!lmx_pins_read(d, "1.pub", value) && !memcmp(value, zero, 32));
    CHECK(MoveFileW(pin, secret));
    CHECK(link && link(extra, secret, NULL));
    CHECK(!lmx_pins_read(d, "secret", value));
    CHECK(DeleteFileW(extra));
    CHECK(lmx_pins_read(d, "secret", value) && !memcmp(value, sample, 32));
    CHECK(widen(secret) && !lmx_pins_read(d, "secret", value));
    CHECK(lmx_pins_create(d, "1.pub", sample));
    CHECK(lmx_pins_read(d, "1.pub", value) && !memcmp(value, sample, 32));
    raw = CreateFileW(pin, GENERIC_WRITE, 0, NULL, TRUNCATE_EXISTING, 0, NULL);
    CHECK(raw != INVALID_HANDLE_VALUE);
    CHECK(WriteFile(raw, sample, 32, &n, NULL) && n == 32);
    CloseHandle(raw);
    raw = INVALID_HANDLE_VALUE;
    CHECK(!lmx_pins_read(d, "1.pub", value));
    lmx_pins_close(d);
    d = NULL;
    CHECK(widen(folder));
    d = lmx_pins_open(path, 0);
    CHECK(!d);
    result = 0;
done:
    if (raw != INVALID_HANDLE_VALUE) CloseHandle(raw);
    lmx_pins_close(d);
    if (ours) {
        DeleteFileW(extra);
        DeleteFileW(pin);
        DeleteFileW(orders);
        DeleteFileW(secret);
        if (!RemoveDirectoryW(folder)) result = 1;
    }
    if (!result) puts("PASS Windows Mix keys: DPAPI, pin binding, exclusive create, links and ACLs");
    return result;
}
