/* wordcount.c (cloud-sonnet-3): the pair of wordcount.lm2 */
#include <stdint.h>
#include <stdio.h>

static long words(const char *text, size_t n)
{
    long w = 0, lines = 0, letters = 0;
    int inside = 0;
    for (size_t i = 0; i < n; i++) {
        char c = text[i];
        if (c == ' ' || c == '\n' || c == '\t') {
            if (c == '\n')
                lines++;
            inside = 0;
        } else {
            letters++;
            if (inside == 0) {
                w++;
                inside = 1;
            }
        }
    }
    return w * 1000000L + lines * 1000L + letters;
}

int main(void)
{
    static char text[4000000];
    uint32_t seed = 1U;
    for (size_t i = 0; i < 4000000; i++) {
        seed = seed * 1103515245U + 12345U;
        uint32_t r = (seed >> 16) % 40U;
        if (r < 6U)
            text[i] = ' ';
        else if (r == 6U)
            text[i] = '\n';
        else
            text[i] = (char)(97U + r % 26U);
    }
    long sum = 0;
    for (int round = 0; round < 100; round++)
        sum += words(text, 4000000 - (size_t)round);
    printf("%ld\n", sum);
    return 0;
}
