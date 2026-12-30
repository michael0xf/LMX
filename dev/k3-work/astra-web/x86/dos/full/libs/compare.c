/* GCC lowers the audio converter's compare-exchange on a 386 to calls.
   As for load/store in ../../threads/threads.c, no scheduler edge occurs
   in these functions. No other process has access to this memory. */
#include <stdbool.h>
#include <stdint.h>
#include <string.h>

#define DEFINE_COMPARE(name, bytes, type) \
    bool name(void *, void *, type, int, int) __asm__("___atomic_compare_exchange_" #bytes); \
    bool name(void *address, void *expected, type desired, int success, int failure) \
    { \
        type old, wanted; \
        (void)success; (void)failure; \
        memcpy(&old, address, sizeof old); \
        memcpy(&wanted, expected, sizeof wanted); \
        if (old == wanted) memcpy(address, &desired, sizeof desired); \
        else memcpy(expected, &old, sizeof old); \
        return old == wanted; \
    }

DEFINE_COMPARE(dos_compare32, 4, uint32_t)
DEFINE_COMPARE(dos_compare64, 8, uint64_t)
