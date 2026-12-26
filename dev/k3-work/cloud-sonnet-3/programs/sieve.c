/* sieve.c (cloud-sonnet-3): the pair of sieve.lm2 */
#include <stdint.h>
#include <stdio.h>

static int sieve(uint8_t *composite, size_t n)
{
    for (size_t i = 0; i < n; i++)
        composite[i] = 0;
    int count = 0;
    for (size_t p = 2; p < n; p++) {
        if (composite[p] == 0) {
            count++;
            for (size_t m = p * p; m < n; m += p)
                composite[m] = 1;
        }
    }
    return count;
}

int main(void)
{
    static uint8_t composite[1000000];
    long total = 0;
    for (int round = 0; round < 400; round++)
        total += sieve(composite, 1000000 - (size_t)round);
    printf("%ld\n", total);
    return 0;
}
