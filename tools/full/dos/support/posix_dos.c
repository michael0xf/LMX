#include "math_dos.h"
#include <stdint.h>
#include <stdlib.h>

/* DJGPP memalign can fail for the 64-byte alignment needed by Liquid DSP.
   Preserve the exact malloc pointer for the corresponding aligned free. */
void *lmx_dos_aligned_alloc(size_t alignment, size_t size)
{
    if (alignment < sizeof(void *) || (alignment & (alignment - 1))) return NULL;
    size_t extra = sizeof(void *) + alignment - 1;
    if (size > SIZE_MAX - extra) return NULL;
    void *base = malloc(size + extra);
    if (!base) return NULL;
    uintptr_t addr = (uintptr_t)base + extra;
    void **p = (void **)(addr & ~(uintptr_t)(alignment - 1));
    p[-1] = base;
    return p;
}

void lmx_dos_aligned_free(void *p)
{
    if (p) free(((void **)p)[-1]);
}

/* Reentrant pseudo-random numbers used for MongoDB's server selection.
   TLS and sodium use the entropy driver, never this generator. */
int rand_r(unsigned *state)
{
    unsigned x = *state;
    unsigned result = 0;
    for (int i = 0; i < 3; ++i) {
        x = 1103515245U * x + 12345U;
        result = (result << 10) | ((x >> 16) & (i ? 1023U : 2047U));
    }
    *state = x;
    return (int)(result & RAND_MAX);
}
