/* DJGPP records the absolute launch path before main. Both queries refer to
   the executable in this statically linked build. */
#include <crt0.h>
#include <string.h>
#include "whereami.h"

int WAI_PREFIX(getExecutablePath)(char *out, int cap, int *dir)
{
    const char *path = __crt0_argv && __crt0_argc ? __crt0_argv[0] : NULL;
    if (!path || !*path) return -1;
    int n = (int)strlen(path);
    if (out && cap >= n) {
        memcpy(out, path, n);
        if (dir) {
            int i = n;
            while (i && path[i-1] != '/' && path[i-1] != '\\') --i;
            *dir = i ? i-1 : 0;
        }
    }
    return n;
}

int WAI_PREFIX(getModulePath)(char *out, int cap, int *dir)
{
    return WAI_PREFIX(getExecutablePath)(out, cap, dir);
}
