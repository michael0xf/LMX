/* Local provisioning for MixPins. Only the public half crosses machines. */
#include <stdio.h>
#include <wchar.h>
#include <sodium/core.h>
#include <sodium/crypto_kx.h>
#include <sodium/crypto_scalarmult.h>
#include <sodium/crypto_generichash.h>
#include <sodium/utils.h>
#include "port_tree_keys.h"

static int usage(void) {
    fputs("mix-keytool keygen DIR\n"
          "mix-keytool show DIR\n"
          "mix-keytool pin DIR SLOT PUBLIC_HEX\n"
          "SLOT = 1.pub ... 5.pub or to-NAME.pub\n", stderr);
    return 2;
}

static int hex_digit(WCHAR c) {
    if (c >= '0' && c <= '9') return c - '0';
    if (c >= 'a' && c <= 'f') return c - 'a' + 10;
    if (c >= 'A' && c <= 'F') return c - 'A' + 10;
    return -1;
}

static int peer_args(const WCHAR *name, const WCHAR *hex, char slot[40], BYTE pk[32]) {
    if (!WideCharToMultiByte(CP_UTF8, 0, name, -1, slot, 40, NULL, NULL) ||
        !mix_pin_name(slot) || !(slot[0] == 't' || (slot[0] >= '1' && slot[0] <= '5')) ||
        wcslen(hex) != 64) return 0;
    for (int i = 0; i < 32; ++i) {
        int hi = hex_digit(hex[2*i]), lo = hex_digit(hex[2*i+1]);
        if (hi < 0 || lo < 0) return 0;
        pk[i] = (BYTE)(hi * 16 + lo);
    }
    return 1;
}

static int display(const BYTE pk[32]) {
    BYTE fingerprint[16];
    char pub[65], short_hex[33];
    if (crypto_generichash(fingerprint, sizeof fingerprint, pk, 32, NULL, 0) ||
        !sodium_bin2hex(pub, sizeof pub, pk, 32) ||
        !sodium_bin2hex(short_hex, sizeof short_hex, fingerprint, sizeof fingerprint))
        return 0;
    return printf("public %s\nfingerprint %s\n", pub, short_hex) > 0 && !fflush(stdout);
}

static int generate(const char *path) {
    BYTE public_key[32], secret[32];
    void *dir = NULL;
    if (!crypto_kx_keypair(public_key, secret)) dir = lmx_pins_open(path, 1);
    int ok = dir && lmx_pins_create(dir, "secret", secret) &&
             lmx_pins_create(dir, "public", public_key);
    sodium_memzero(secret, sizeof secret);
    lmx_pins_close(dir);
    if (!ok) {
        fputs("Cannot create key pair. Supply a new directory on a private local drive.\n", stderr);
        return 1;
    }
    return display(public_key) ? 0 : 1;
}

/* Check consistency before displaying a key or adding a peer. A peer must
   also be usable with the ordinary Mix crypto_kx client function. */
static int check_pair(void *dir, BYTE pk[32], const BYTE *peer) {
    BYTE secret[32], expected[32], sessions[64];
    int ok = lmx_pins_read(dir, "public", pk) && lmx_pins_read(dir, "secret", secret) &&
             !crypto_scalarmult_base(expected, secret) && !sodium_memcmp(expected, pk, 32);
    if (ok && peer) ok = !crypto_kx_client_session_keys(sessions, sessions + 32, pk, secret, peer);
    sodium_memzero(secret, sizeof secret);
    sodium_memzero(sessions, sizeof sessions);
    return ok;
}

static int pin(void *dir, const char *slot, const BYTE peer[32]) {
    HANDLE input = GetStdHandle(STD_INPUT_HANDLE), output = GetStdHandle(STD_OUTPUT_HANDLE);
    DWORD mode, written;
    BYTE old[32];
    WCHAR answer[16];
    if (!GetConsoleMode(output, &mode) || !GetConsoleMode(input, &mode) ||
        !(mode & ENABLE_LINE_INPUT) || !(mode & ENABLE_PROCESSED_INPUT)) {
        fputs("Pinning requires a console for input and output.\n", stderr);
        return 1;
    }
    if (lmx_pins_read(dir, slot, old)) {
        if (sodium_memcmp(old, peer, 32)) {
            fputs("Peer key changed. Existing pin retained.\n", stderr);
            return 1;
        }
        puts("Already pinned.");
        return 0;
    }
    if (printf("Peer slot %s\n", slot) < 0 || !display(peer) ||
        puts("Compare the fingerprint with the peer independently. Type YES and press Enter.") < 0 ||
        fflush(stdout) || !ReadConsoleW(input, answer, 16, &written, NULL) ||
        written != 5 || memcmp(answer, L"YES\r\n", 5 * sizeof(WCHAR))) {
        fputs("Cancelled.\n", stderr);
        return 1;
    }
    if (!lmx_pins_create(dir, slot, peer)) {
        fputs("Cannot create pin. Existing files are never replaced.\n", stderr);
        return 1;
    }
    puts("Pinned.");
    return 0;
}

int wmain(int argc, WCHAR **argv) {
    char path[4 * MAX_PATH], slot[40];
    BYTE pk[32], peer[32];
    if (argc != 3 && argc != 5) return usage();
    int create = argc == 3 && !wcscmp(argv[1], L"keygen");
    int show = argc == 3 && !wcscmp(argv[1], L"show");
    if (!create && !show && (argc != 5 || wcscmp(argv[1], L"pin") ||
                             !peer_args(argv[3], argv[4], slot, peer))) return usage();
    if (!WideCharToMultiByte(CP_UTF8, 0, argv[2], -1, path, sizeof path, NULL, NULL))
        return usage();
    if (sodium_init() < 0) return 1;
    if (create) return generate(path);
    void *dir = lmx_pins_open(path, 0);
    int result = 1;
    if (!dir || !check_pair(dir, pk, show ? NULL : peer))
        fputs("Check directory ACLs, local key pair and peer public key.\n", stderr);
    else if (show)
        result = display(pk) ? 0 : 1;
    else
        result = pin(dir, slot, peer);
    lmx_pins_close(dir);
    return result;
}
