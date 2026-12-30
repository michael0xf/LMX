/* Android entry for the translated Commander. The kernel looks for the
   program graph beside the binary named by /proc/self/exe. On Android that
   path is the app process, so this wrapper reports a file in the app
   directory and SDL_main starts the generated program from there. */
#ifndef _GNU_SOURCE
#define _GNU_SOURCE
#endif
#include <errno.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <SDL3/SDL.h>

static char nc_android_program[PATH_MAX];

ssize_t nc_android_readlink(const char *path, char *buffer, size_t size) {
    if (path && !strcmp(path, "/proc/self/exe") && nc_android_program[0]) {
        size_t n = strlen(nc_android_program);
        if (n > size) n = size;
        memcpy(buffer, nc_android_program, n);
        return (ssize_t)n;
    }
    return readlink(path, buffer, size);
}

int nc_commander_main(int argc, char **argv);

static int nc_android_prepare(void) {
    const char *storage = SDL_GetAndroidInternalStoragePath();
    const char *external = SDL_GetAndroidExternalStoragePath();
    if (!storage || !storage[0]) return 0;
    if (snprintf(nc_android_program, sizeof nc_android_program, "%s/lmx", storage) >= (int)sizeof nc_android_program)
        return 0;
    setenv("HOME", storage, 1);
    setenv("TMPDIR", storage, 1);
    if (external && external[0] && access(external, R_OK) == 0) {
        setenv("LMX_LEFT", external, 0);
        setenv("LMX_RIGHT", external, 0);
        if (chdir(external) != 0) chdir(storage);
    } else if (chdir(storage) != 0) {
        return 0;
    }
    return 1;
}

int SDL_main(int argc, char **argv) {
    (void)argc;
    (void)argv;
    if (!nc_android_prepare()) {
        fprintf(stderr, "LMX Commander: the Android files directory is not available.\n");
        return 1;
    }
    char *args[] = { nc_android_program, NULL };
    return nc_commander_main(1, args);
}
