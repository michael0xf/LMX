/* quicksort.c (cloud-sonnet-3): the pair of quicksort.lm2 */
#include <stdint.h>
#include <stdio.h>

static uint32_t fill(int *a, size_t n, uint32_t seed)
{
    for (size_t i = 0; i < n; i++) {
        seed = seed * 1103515245U + 12345U;
        a[i] = (int)(seed >> 8);
    }
    return seed;
}

static void sort(int *a, long lo, long hi)
{
    if (lo >= hi)
        return;
    int pivot = a[lo + (hi - lo) / 2];
    long i = lo, j = hi;
    while (i <= j) {
        while (a[i] < pivot)
            i++;
        while (a[j] > pivot)
            j--;
        if (i <= j) {
            int t = a[i];
            a[i] = a[j];
            a[j] = t;
            i++;
            j--;
        }
    }
    sort(a, lo, j);
    sort(a, i, hi);
}

int main(void)
{
    static int data[100000];
    uint32_t seed = 1U, sum = 0;
    for (int round = 0; round < 150; round++) {
        seed = fill(data, 100000, seed);
        sort(data, 0, 99999);
        for (size_t i = 0; i < 100000; i++) {
            if (i > 0 && data[i - 1] > data[i])
                return 1;
            sum = sum * 31U + (uint32_t)data[i];
        }
    }
    printf("%u\n", sum);
    return 0;
}
