/* guard.c (helper, 29 December 2026; opus's design, 09:18): a guard for the PRODUCTS of the cases, given by LD_PRELOAD only to the program that a case
 * runs. The tool is never given it, and no C of the kernel or of the tool is changed.
 *   munmap: the pages go PROT_NONE and are never given back, so a read after the return faults and no later mapping reuses the address;
 *   free: the block is filled with 0xDB (its usable size, malloc_usable_size) and never released;
 *   realloc: a new block, the old contents copied, the old block filled with 0xDB and never released; malloc and mmap are as they are.
 * Build: gcc -shared -fPIC -O2 -o guard.so guard.c   (Linux, glibc). */
#define _GNU_SOURCE
#include <stddef.h>
#include <string.h>
#include <sys/mman.h>
#include <malloc.h>
#include <stdlib.h>

int munmap(void *addr, size_t length)
{
    return mprotect(addr, length, PROT_NONE);
}

void free(void *p)
{
    if (p)
        memset(p, 0xDB, malloc_usable_size(p));
}

void *realloc(void *p, size_t size)
{
    void *q;
    size_t old;
    if (!p)
        return malloc(size);
    old = malloc_usable_size(p);
    q = malloc(size);
    if (!q)
        return NULL;
    memcpy(q, p, old < size ? old : size);
    memset(p, 0xDB, old);
    return q;
}
