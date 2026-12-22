/* selftest.c (helper, 22 December 2026): a program with known functions for the sampler. spin_leaf does the work, spin_mid
 * calls it, main calls spin_mid. A correct sampler names spin_leaf as the top function, with spin_mid and main as callers. */
#include <stdio.h>

static volatile unsigned long sink;

static void spin_leaf(unsigned long n)
{
    unsigned long i;
    for (i = 0; i < n; i++) {
        sink = sink * 31 + i;
    }
}

static void spin_mid(unsigned long n)
{
    spin_leaf(n);
    spin_leaf(n / 4);
}

int main(void)
{
    unsigned long round;
    for (round = 0; round < 400; round++) {
        spin_mid(200000);
    }
    printf("%lu\n", sink);
    return 0;
}
