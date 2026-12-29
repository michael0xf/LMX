#define _GNU_SOURCE
#include <sys/mman.h>
#include <dlfcn.h>
#include <stdio.h>
int munmap(void *p, size_t n) {
    static int (*release)(void *, size_t);
    if (!release) release = dlsym(RTLD_NEXT, "munmap");
    int rc = release(p,n);
    if (n == 4194369) fprintf(stderr, "munmap %zu returned %d\n", n, rc);
    return rc;
}
