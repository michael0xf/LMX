/* Android entry for the translated Commander. The kernel looks for the
   program graph beside the binary named by /proc/self/exe. On Android that
   path is the app process, so this wrapper reports a file in the app
   directory and SDL_main starts the generated program from there. */
#ifndef _GNU_SOURCE
#define _GNU_SOURCE
#endif
#include "app_data.h"
#include <SDL3/SDL.h>

int nc_commander_main(int argc, char **argv);

int SDL_main(int argc, char **argv) {
    (void)argc;
    (void)argv;
    if (!nc_android_prepare(SDL_GetAndroidInternalStoragePath())) {
        fprintf(stderr, "LMX Commander: the Android files directory is not available.\n");
        return 1;
    }
    char *args[] = { nc_android_program, NULL };
    return nc_commander_main(1, args);
}
