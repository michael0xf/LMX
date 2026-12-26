/* Fixture for check_relay.py. The caller owns the empty temporary working
   directory and removes it after the test. Never provision live nodes here. */
#include <stdio.h>
#include <wchar.h>
#include <sodium/core.h>
#include <sodium/crypto_kx.h>
#include <sodium/utils.h>
#include "port_tree_keys.h"

enum { ROOT, ALICE, BOB, READER, ROGUE, DESK, ORDERS, STOCK, NODES };
static const char *names[NODES] = {
    "root", "alice", "bob", "reader", "rogue", "desk", "orders", "stock"
};
static const char *slots[] = {"1.pub", "2.pub", "3.pub", "4.pub", "5.pub"};

static int empty_folder(void) {
    WIN32_FIND_DATAW item;
    HANDLE scan = FindFirstFileW(L"*", &item);
    if (scan == INVALID_HANDLE_VALUE) return GetLastError() == ERROR_FILE_NOT_FOUND;
    do {
        if (wcscmp(item.cFileName, L".") && wcscmp(item.cFileName, L"..")) {
            FindClose(scan);
            return 0;
        }
    } while (FindNextFileW(scan, &item));
    DWORD error = GetLastError();
    return FindClose(scan) && error == ERROR_NO_MORE_FILES;
}

static int pair(void *dir, BYTE pk[32]) {
    BYTE *secret = sodium_malloc(32);
    if (!secret) return 0;
    int ok = !crypto_kx_keypair(pk, secret) && lmx_pins_create(dir, "secret", secret);
    sodium_memzero(secret, 32);
    sodium_free(secret);
    return ok && lmx_pins_create(dir, "public", pk);
}

static int pin(void *dir, const char *slot, const BYTE pk[32]) {
    BYTE saved[32];
    return lmx_pins_create(dir, slot, pk) && lmx_pins_read(dir, slot, saved) &&
           !sodium_memcmp(saved, pk, 32);
}

int main(int argc, char **argv) {
    WCHAR cwd[MAX_PATH];
    char base[4 * MAX_PATH], path[4 * MAX_PATH + 16], target[40];
    BYTE pk[NODES][32];
    void *dirs[NODES] = {0};
    int result = 1, who = ROOT;
    DWORD n = GetCurrentDirectoryW(MAX_PATH, cwd);
    (void)argv;
    if (argc != 1 || !n || n >= MAX_PATH - 8 || !empty_folder() ||
        !WideCharToMultiByte(CP_UTF8, 0, cwd, -1, base, sizeof base, NULL, NULL)) {
        fputs("Requires an empty temporary working directory and no arguments.\n", stderr);
        return 2;
    }
    if (sodium_init() < 0) return 3;
    for (who = ROOT; who < NODES; ++who) {
        snprintf(path, sizeof path, "%s\\%s", base, names[who]);
        dirs[who] = lmx_pins_open(path, 1);
        if (!dirs[who] || !pair(dirs[who], pk[who])) goto done;
    }
    /* All five clients trust the root and each branch. Root admits all
       clients. A branch admits itself, root, Alice, Bob and reader only. */
    for (who = ROOT; who <= ROGUE; ++who) {
        if (!pin(dirs[who], slots[0], pk[ROOT])) goto done;
        for (int branch = DESK; branch <= STOCK; ++branch) {
            snprintf(target, sizeof target, "to-%s.pub", names[branch]);
            if (!pin(dirs[who], target, pk[branch])) goto done;
        }
    }
    for (who = ALICE; who <= ROGUE; ++who)
        if (!pin(dirs[ROOT], slots[who], pk[who])) goto done;
    for (who = DESK; who <= STOCK; ++who) {
        if (!pin(dirs[who], slots[0], pk[who])) goto done;
        for (int member = ROOT; member <= READER; ++member)
            if (!pin(dirs[who], slots[member+1], pk[member])) goto done;
    }
    result = 0;
done:
    if (result) fprintf(stderr, "Cannot provision test keys for %s.\n", names[who]);
    for (int i = 0; i < NODES; ++i) lmx_pins_close(dirs[i]);
    return result;
}
