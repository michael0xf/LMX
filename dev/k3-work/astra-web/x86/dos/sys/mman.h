#ifndef LMX_DOS_PAGES_H
#define LMX_DOS_PAGES_H
#include <stdlib.h>
#define MAP_FAILED ((void *)-1)
#define MAP_PRIVATE 1
#define MAP_ANON 2
#define PROT_READ 1
#define PROT_WRITE 2
static inline void *mmap(void *at, size_t bytes, int prot, int flags, int fd, long offset)
{
    if (at || !bytes || prot != (PROT_READ | PROT_WRITE) ||
        flags != (MAP_PRIVATE | MAP_ANON) || fd != -1 || offset) return MAP_FAILED;
    void *p = calloc(1, bytes);
    return p ? p : MAP_FAILED;
}
static inline int munmap(void *base, size_t bytes)
{
    if (!base || !bytes) return -1;
    free(base);
    return 0;
}
#endif
