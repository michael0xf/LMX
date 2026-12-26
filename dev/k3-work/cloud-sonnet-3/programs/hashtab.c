/* hashtab.c (cloud-sonnet-3): the pair of hashtab.lm2 */
#include <stdint.h>
#include <stdio.h>

static void put(uint32_t *keys, int *vals, uint32_t key, int val)
{
    size_t i = (size_t)((key * 2654435761U) >> 16);
    while (keys[i] != 0U && keys[i] != key)
        i = (i + 1) % 65536;
    keys[i] = key;
    vals[i] = val;
}

static int get(const uint32_t *keys, const int *vals, uint32_t key)
{
    size_t i = (size_t)((key * 2654435761U) >> 16);
    while (keys[i] != 0U) {
        if (keys[i] == key)
            return vals[i];
        i = (i + 1) % 65536;
    }
    return 0;
}

int main(void)
{
    static uint32_t keys[65536];
    static int vals[65536];
    uint32_t seed = 1U;
    for (int i = 0; i < 30000; i++) {
        seed = seed * 1103515245U + 12345U;
        put(keys, vals, (seed >> 8) % 100000U + 1U, i);
    }
    long sum = 0;
    for (size_t q = 0; q < 80000000; q++) {
        seed = seed * 1103515245U + 12345U;
        sum += (long)get(keys, vals, (seed >> 8) % 100000U + 1U);
    }
    printf("%ld\n", sum);
    return 0;
}
