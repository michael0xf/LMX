/* Host-only interfaces used from the generated Commander and the SDL port. */
#include <errno.h>
#include <limits.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

/* glibc resolves atexit at link time. c2m needs a visible dynamic symbol. */
int nc_mir_atexit(void (*handler)(void)) { return atexit(handler); }

/* libvterm keeps the width implementation hidden in its shared object. */
extern int vterm_unicode_width(uint32_t);
int nc_mir_width(uint32_t cp) { return vterm_unicode_width(cp); }

ssize_t nc_mir_readlink(const char *path, char *buffer, size_t size) {
    if (strcmp(path, "/proc/self/exe")) return readlink(path, buffer, size);
    char exe[PATH_MAX];
    ssize_t n = readlink(path, exe, sizeof exe - 1);
    if (n < 0) return n;
    exe[n] = 0;
    char *leaf = strrchr(exe, '/');
    if (!leaf || (size_t)(leaf - exe) + sizeof "/lmx_commander" > sizeof exe) {
        errno = ENAMETOOLONG;
        return -1;
    }
    strcpy(leaf, "/lmx_commander");
    size_t len = strlen(exe);
    if (len > size) len = size;
    memcpy(buffer, exe, len);
    return (ssize_t)len;
}
