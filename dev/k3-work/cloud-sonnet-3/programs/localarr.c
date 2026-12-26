/* localarr.c (cloud-sonnet-3): the pair of localarr.lm2 */
#include <stdio.h>

static int work(size_t i)
{
    int buf[1000] = {0};
    __asm__ volatile("" : : "r"(buf) : "memory");
    buf[i % 1000] = (int)(i % 7);
    return buf[i % 1000];
}

int main(void)
{
    long sum = 0;
    for (size_t q = 0; q < 400000; q++)
        sum += (long)work(q);
    printf("%ld\n", sum);
    return 0;
}
