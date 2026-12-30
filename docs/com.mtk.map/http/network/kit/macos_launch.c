/* Finder entry for the macOS kit. The kit itself stays in Contents/Resources
   so mix.c still finds lmx next to terminal/, window/ and the hashed files. */
#include <mach-o/dyld.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

enum { CAP = 4096 };

static void fail(const char *msg) {
    fprintf(stderr, "LMX Commander: %s\n", msg);
    exit(2);
}

int main(int argc, char **argv) {
    char exe[CAP], resolved[CAP], lmx[CAP];
    uint32_t n = sizeof exe;
    char *args[64];
    int i, j;
    if (argc + 1 > (int)(sizeof args / sizeof args[0])) fail("too many arguments.");
    if (_NSGetExecutablePath(exe, &n) != 0) fail("cannot locate application.");
    if (!realpath(exe, resolved)) fail("cannot resolve application path.");
    /* .../LMX Commander.app/Contents/MacOS/LMX Commander → Contents */
    for (i = 0; i < 2; i++) {
        char *slash = strrchr(resolved, '/');
        if (!slash || slash == resolved) fail("cannot locate kit.");
        *slash = 0;
    }
    if (snprintf(lmx, sizeof lmx, "%s/Resources/lmx", resolved) >= (int)sizeof lmx)
        fail("path too long.");
    if (chdir(resolved) != 0 || chdir("Resources") != 0) fail("cannot open kit.");
    args[0] = lmx;
    j = 1;
    for (i = 1; i < argc; i++) {
        if (strncmp(argv[i], "-psn_", 5) == 0) continue;
        args[j++] = argv[i];
    }
    args[j] = 0;
    execv(lmx, args);
    fail("cannot start LMX.");
    return 2;
}
