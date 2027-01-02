#include <math.h>
#include <stdio.h>
#include <time.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include "math_dos.h"

extern time_t timegm(struct tm *value);

#define CHECK(test) do { if (!(test)) { printf("FAIL line %d\n", __LINE__); return 1; } } while (0)

int main(void)
{
    int q;
    CHECK(signbit(fmin(0.0, -0.0)) && !signbit(fmax(-0.0, 0.0)));
    CHECK(fmin(NAN, -3.0) == -3.0 && fmax(3.0, NAN) == 3.0);
    CHECK(fminf(-2.0f, 4.0f) == -2.0f && fmaxf(1.0f, 2.0f) == 2.0f);
    CHECK(remquo(315.0, 90, &q) == -45 && q == 4);
    CHECK(remquo(-1080.0, 90, &q) == 0 && q == -4);
    CHECK(remquo(0x1p63, -3, &q) == -1 && q == -3);
    CHECK(fabs(tgamma(6) - 120) < 1e-9);
    CHECK(fabs(tgamma(-0.5) + 3.544907701811032) < 1e-9);
    struct tm epoch = {.tm_year = 70, .tm_mday = 1};
    CHECK(timegm(&epoch) == 0 && epoch.tm_wday == 4);
    struct tm leap = {.tm_year = 100, .tm_mon = 1, .tm_mday = 29, .tm_hour = 24};
    CHECK(timegm(&leap) == 951868800U && leap.tm_mon == 2 && leap.tm_mday == 1);
    CHECK(!lmx_dos_aligned_alloc(24, 256));
    CHECK(!lmx_dos_aligned_alloc(64, SIZE_MAX));
    for (size_t n = 1; n < 1024; ++n) {
        void *p = lmx_dos_aligned_alloc(64, n);
        CHECK(p && ((uintptr_t)p & 63) == 0);
        memset(p, 0x24, n);
        lmx_dos_aligned_free(p);
    }
    unsigned a = 42, b = 42;
    int first = rand_r(&a);
    CHECK(first == rand_r(&b) && first != rand_r(&a));
    puts("DOS support PASS");
    return 0;
}
