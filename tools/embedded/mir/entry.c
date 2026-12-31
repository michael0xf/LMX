/* Keep the launcher as the executable seen by the graph and subprocesses.
   /proc/self/exe points at the private c2m interpreter. */
#include <unistd.h>
ssize_t nc_mir_readlink(const char *, char *, size_t);
#define readlink nc_mir_readlink
#define atexit nc_mir_atexit
#define main nc_mir_main
#include "lmx.c"
#undef main

int main(int argc, char **argv) {
    /* Run the registered exit handlers while their MIR code is still live. */
    exit(nc_mir_main(argc, argv));
}
