/* binsearch.c (cloud-sonnet-3): the pair of binsearch.lm2 */
#include <stdint.h>
#include <stdio.h>

static void fill(int *a, size_t n)
{
    for (size_t i = 0; i < n; i++)
        a[i] = (int)(i * 3 + 1);
}

static long find(const int *a, size_t n, int key)
{
    long lo = 0, hi = (long)n;
    while (lo < hi) {
        long mid = lo + (hi - lo) / 2;
        int v = a[mid];
        if (v == key)
            return mid;
        if (v < key)
            lo = mid + 1;
        else
            hi = mid;
    }
    return -1;
}

int main(void)
{
    static int data[4096];
    fill(data, 4096);
    uint32_t seed = 1U, sum = 0;
    for (size_t q = 0; q < 16000000; q++) {
        seed = seed * 1103515245U + 12345U;
        int key = (int)((seed >> 8) % 12289U);
        long r = find(data, 4096, key);
        sum = sum * 31U + (uint32_t)r;
    }
    printf("%u\n", sum);
    return 0;
}
