/* heap.c (cloud-sonnet-3): the pair of heap.lm2 */
#include <stdint.h>
#include <stdio.h>

static size_t push(int *h, size_t n, int v)
{
    size_t i = n;
    while (i > 0) {
        size_t up = (i - 1) / 2;
        if (h[up] <= v)
            break;
        h[i] = h[up];
        i = up;
    }
    h[i] = v;
    return n + 1;
}

static int pop(int *h, size_t n)
{
    int top = h[0];
    size_t m = n - 1;
    int v = h[m];
    size_t i = 0;
    while (2 * i + 1 < m) {
        size_t c = 2 * i + 1;
        if (c + 1 < m && h[c + 1] < h[c])
            c++;
        if (h[c] >= v)
            break;
        h[i] = h[c];
        i = c;
    }
    h[i] = v;
    return top;
}

int main(void)
{
    static int h[2048];
    size_t n = 0;
    uint32_t seed = 1U, sum = 0U;
    while (n < 1024) {
        seed = seed * 1103515245U + 12345U;
        n = push(h, n, (int)(seed >> 8));
    }
    for (size_t q = 0; q < 60000000; q++) {
        int top = pop(h, n);
        n--;
        sum = sum * 31U + (uint32_t)top;
        seed = seed * 1103515245U + 12345U;
        n = push(h, n, (int)(seed >> 8));
    }
    printf("%u\n", sum);
    return 0;
}
