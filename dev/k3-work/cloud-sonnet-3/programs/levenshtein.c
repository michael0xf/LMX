/* levenshtein.c (cloud-sonnet-3): the pair of levenshtein.lm2 */
#include <stdint.h>
#include <stdio.h>

static int distance(const char *a, const char *b, size_t n, int *prev, int *cur)
{
    for (size_t j = 0; j <= n; j++)
        prev[j] = (int)j;
    for (size_t i = 1; i <= n; i++) {
        cur[0] = (int)i;
        for (size_t j = 1; j <= n; j++) {
            int cost = 1;
            if (a[i - 1] == b[j - 1])
                cost = 0;
            int best = prev[j - 1] + cost;
            if (prev[j] + 1 < best)
                best = prev[j] + 1;
            if (cur[j - 1] + 1 < best)
                best = cur[j - 1] + 1;
            cur[j] = best;
        }
        for (size_t j = 0; j <= n; j++)
            prev[j] = cur[j];
    }
    return prev[n];
}

int main(void)
{
    static char a[4000], b[4000];
    static int prev[4001], cur[4001];
    uint32_t seed = 1U;
    long sum = 0;
    for (int round = 0; round < 40; round++) {
        for (size_t i = 0; i < 4000; i++) {
            seed = seed * 1103515245U + 12345U;
            a[i] = (char)(97U + (seed >> 16) % 4U);
            seed = seed * 1103515245U + 12345U;
            b[i] = (char)(97U + (seed >> 16) % 4U);
        }
        sum += (long)distance(a, b, 4000, prev, cur);
    }
    printf("%ld\n", sum);
    return 0;
}
