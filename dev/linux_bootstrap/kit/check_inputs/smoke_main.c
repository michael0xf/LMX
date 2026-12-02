/* A consumer of the generated header and native L2 functions. Expected values
 * are written independently; no copy of the L2 implementation lives here. */
#include <stdio.h>
#include "smoke.lm1.h"

struct smoke_case {
    int left;
    int right;
    int sum;
    int choice;
};

int main(void)
{
    static const struct smoke_case cases[] = {
        {0, 0, 0, 5},
        {19, 23, 42, -12},
        {-9, 4, -5, -39},
        {9, -4, 5, 18},
        {-10, -20, -30, 15},
        {123456, 654321, 777777, -1592595},
        {7, 2, 9, 10},
        {2, 7, 9, -15}
    };
    size_t i;
    const size_t count = sizeof cases / sizeof cases[0];

    for (i = 0; i < count; ++i) {
        int sum = lmx_kit_smoke_add(cases[i].left, cases[i].right);
        int choice = lmx_kit_smoke_choose(cases[i].left, cases[i].right);
        if (sum != cases[i].sum || choice != cases[i].choice) {
            fprintf(stderr,
                    "case %zu (%d, %d): sum=%d expected=%d; choice=%d expected=%d\n",
                    i, cases[i].left, cases[i].right,
                    sum, cases[i].sum, choice, cases[i].choice);
            return 1;
        }
    }
    printf("LMX_KIT_NATIVE_SMOKE_PASS cases=%zu calls=%zu\n", count, count * 2U);
    return 0;
}
