/* fib.c (cloud-sonnet-3): the pair of fib.lm2 */
#include <stdio.h>

static long fib(int n)
{
    if (n < 2)
        return (long)n;
    return fib(n - 1) + fib(n - 2);
}

int main(void)
{
    long sum = 0;
    for (int round = 0; round < 45; round++)
        sum += fib(36 - round % 2);
    printf("%ld\n", sum);
    return 0;
}
