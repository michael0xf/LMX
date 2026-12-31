#ifndef LMX_DOS_TOOL_IO_H
#define LMX_DOS_TOOL_IO_H
/* Platform.write creates a private, writable path ending in ".tmp" and
   passes the same buffer to replace_file. FAT without LFN would interpret
   lmx.c.tmp and lmx.c as the same file. Reserve a distinct 8.3 name in
   the same directory, keeping the common write/close/rename sequence. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <fcntl.h>
#include <io.h>
#include <unistd.h>

static inline char *lmx_dos_leaf(char *path)
{
    char *p = path;
    for (; *p; ++p) if (*p == '/' || *p == '\\' || *p == ':') path = p + 1;
    return path;
}

static inline FILE *lmx_tool_open(char *path, const char *mode)
{
    char *leaf = lmx_dos_leaf(path);
    size_t n = strlen(leaf);
    if (strcmp(mode, "wb") || n < 8 || strcmp(leaf + n - 4, ".tmp"))
        return fopen(path, mode);
    strcpy(leaf, "lmXXXXXX");
    int fd = mkstemp(path);
    if (fd < 0) return NULL;
    FILE *file = setmode(fd, O_BINARY) < 0 ? NULL : fdopen(fd, "wb");
    if (!file) { close(fd); remove(path); }
    return file;
}

static inline int lmx_tool_replace(char *tmp, char *dest)
{
    char *leaf = lmx_dos_leaf(dest);
    if (!strcmp(leaf, "lmx.build")) strcpy(leaf, "lmx.bld");
    return rename(tmp, dest);
}

#define fopen lmx_tool_open
#define rename lmx_tool_replace
#endif
