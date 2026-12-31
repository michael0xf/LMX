/* Keep the launcher as the executable seen by the graph and subprocesses.
   /proc/self/exe points at the private musl loader. */
#include <limits.h>
#include <linux/limits.h>
#include <unistd.h>
ssize_t nc_mir_readlink(const char *, char *, size_t);
#ifndef LMX_BUNDLED_MUSL
#define LMX_BUNDLED_MUSL 1
#endif
static char *nc_session_executable(void) {
    static char path[PATH_MAX];
    ssize_t n = nc_mir_readlink("/proc/self/exe", path, sizeof path);
    if (n <= 0 || (size_t)n >= sizeof path) return NULL;
    path[n] = 0;
    return path;
}

#define readlink nc_mir_readlink
#define atexit nc_mir_atexit
#define main nc_mir_main
#include "lmx.c"
#undef main

int main(int argc, char **argv) {
    /* Run the registered exit handlers while their MIR code is still live. */
    exit(nc_mir_main(argc, argv));
}
