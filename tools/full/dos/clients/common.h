#ifndef LMX_DOS_CLIENT_H
#define LMX_DOS_CLIENT_H
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#ifdef __DJGPP__
unsigned int _stklen = 2048 * 1024;
#endif

#define CHECK(expr) do { \
    if (!(expr)) { \
        printf("failed at line %d: %s", __LINE__, #expr); \
        return 1; \
    } \
} while (0)

static inline void hex(const void *data, size_t length)
{
    const unsigned char *p = data;
    while (length--) printf("%02x", *p++);
}

static inline int save(const char *name, const void *data, size_t size)
{
    FILE *f = fopen(name, "wb");
    if (!f) return 0;
    size_t written = fwrite(data, 1, size, f);
    return !fclose(f) && written == size;
}
#endif
