/* strsearch.c (cloud-sonnet-3): the pair of strsearch.lm2 */
#include <stdint.h>
#include <stdio.h>

static long count(const char *text, size_t n, const char *pat, size_t m)
{
    long found = 0;
    for (size_t i = 0; i + m <= n; i++) {
        size_t j = 0;
        while (j < m && text[i + j] == pat[j])
            j++;
        if (j == m)
            found++;
    }
    return found;
}

int main(void)
{
    static char text[1000000], pat[8];
    uint32_t seed = 1U;
    for (size_t i = 0; i < 1000000; i++) {
        seed = seed * 1103515245U + 12345U;
        text[i] = (char)(97U + (seed >> 16) % 4U);
    }
    long sum = 0;
    for (int round = 0; round < 270; round++) {
        for (size_t k = 0; k < 8; k++)
            pat[k] = text[(size_t)round * 997 + k];
        sum += count(text, 1000000, pat, 8);
    }
    printf("%ld\n", sum);
    return 0;
}
