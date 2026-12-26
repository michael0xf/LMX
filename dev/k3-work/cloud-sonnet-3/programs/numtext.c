/* numtext.c (cloud-sonnet-3): the pair of numtext.lm2 */
#include <stdint.h>
#include <stdio.h>

static size_t write_number(char *out, long v)
{
    char tmp[24];
    size_t n = 0;
    unsigned long u = (unsigned long)v;
    if (v < 0)
        u = 0UL - u;
    while (u >= 10) {
        tmp[n] = (char)(48 + u % 10);
        u /= 10;
        n++;
    }
    tmp[n] = (char)(48 + u);
    n++;
    size_t at = 0;
    if (v < 0)
        out[at++] = '-';
    while (n > 0) {
        n--;
        out[at] = tmp[n];
        at++;
    }
    return at;
}

static long read_number(const char *text, size_t len)
{
    size_t i = 0;
    int negative = 0;
    if (text[0] == '-') {
        negative = 1;
        i = 1;
    }
    long v = 0;
    for (; i < len; i++)
        v = v * 10 + (long)(text[i] - '0');
    if (negative != 0)
        return 0 - v;
    return v;
}

int main(void)
{
    static char text[32];
    uint32_t seed = 1U;
    long sum = 0;
    size_t letters = 0;
    for (size_t q = 0; q < 22000000; q++) {
        seed = seed * 1103515245U + 12345U;
        long v = (long)seed - 2147483648L;
        size_t len = write_number(text, v);
        letters += len;
        sum += read_number(text, len);
    }
    printf("%ld %zu\n", sum, letters);
    return 0;
}
