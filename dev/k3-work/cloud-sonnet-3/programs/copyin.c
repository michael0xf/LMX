/* copyin.c (cloud-sonnet-3): the pair of copyin.lm2; the copy is made as a C writer who wants one makes it */
#include <stdio.h>
#include <string.h>

static int take(const int *a, size_t i)
{
    int own[1000];
    memcpy(own, a, sizeof own);
    __asm__ volatile("" : : "r"(own) : "memory");
    return own[i % 1000];
}

int main(void)
{
    static int data[1000];
    for (size_t k = 0; k < 1000; k++)
        data[k] = (int)k;
    long sum = 0;
    for (size_t q = 0; q < 400000; q++)
        sum += (long)take(data, q);
    printf("%ld\n", sum);
    return 0;
}
