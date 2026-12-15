#ifndef LMX_WORKED_SCIENCE_REAL_ALLOCATOR_H
#define LMX_WORKED_SCIENCE_REAL_ALLOCATOR_H
#include <stdlib.h>
static void *more_science_real_allocator(void *context, void *pointer, size_t size)
{
    (void)context;
    if (size == 0) { free(pointer); return NULL; }
    return realloc(pointer, size);
}
#endif
