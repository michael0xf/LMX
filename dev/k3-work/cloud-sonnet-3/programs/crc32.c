/* crc32.c (cloud-sonnet-3): the pair of crc32.lm2 */
#include <stdint.h>
#include <stdio.h>

static void make_table(uint32_t *table)
{
    for (uint32_t n = 0; n < 256U; n++) {
        uint32_t c = n;
        for (int k = 0; k < 8; k++) {
            if ((c & 1U) != 0U)
                c = 3988292384U ^ (c >> 1);
            else
                c = c >> 1;
        }
        table[n] = c;
    }
}

static uint32_t crc(const uint32_t *table, const uint8_t *data, size_t n, uint32_t seed)
{
    uint32_t c = seed ^ 4294967295U;
    for (size_t i = 0; i < n; i++)
        c = table[(c ^ (uint32_t)data[i]) & 255U] ^ (c >> 8);
    return c ^ 4294967295U;
}

int main(void)
{
    static uint32_t table[256];
    static uint8_t data[1000000];
    make_table(table);
    uint32_t seed = 1U;
    for (size_t i = 0; i < 1000000; i++) {
        seed = seed * 1103515245U + 12345U;
        data[i] = (uint8_t)(seed >> 16);
    }
    uint32_t value = 0U;
    for (int round = 0; round < 400; round++)
        value = crc(table, data, 1000000, value);
    printf("%u\n", value);
    return 0;
}
