/* mergesort.c (cloud-sonnet-3): the pair of mergesort.lm2 */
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

static void sort(int *a, int *tmp, size_t lo, size_t hi)
{
    if (hi - lo < 2)
        return;
    size_t mid = lo + (hi - lo) / 2;
    sort(a, tmp, lo, mid);
    sort(a, tmp, mid, hi);
    size_t i = lo, j = mid, k = lo;
    while (i < mid && j < hi) {
        if (a[j] < a[i])
            tmp[k] = a[j++];
        else
            tmp[k] = a[i++];
        k++;
    }
    while (i < mid)
        tmp[k++] = a[i++];
    while (j < hi)
        tmp[k++] = a[j++];
    for (k = lo; k < hi; k++)
        a[k] = tmp[k];
}

int main(void)
{
    static int data[100000], tmp[100000];
    uint32_t seed = 1U, sum = 0;
    for (int round = 0; round < 150; round++) {
        seed = fill(data, 100000, seed);
        sort(data, tmp, 0, 100000);
        for (size_t i = 0; i < 100000; i++) {
            if (i > 0 && data[i - 1] > data[i])
                return 1;
            sum = sum * 31U + (uint32_t)data[i];
        }
    }
    printf("%u\n", sum);
    return 0;
}
