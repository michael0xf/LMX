#include "common.h"
#include "klib/kthread.h"
static void square(void *p, long i, int lane)
{
    int *x = p;
    x[i] *= x[i];
}

int main(void)
{
    int values[] = {1, -2, 3, -4};
    kt_for(2, square, values, 4);
    printf("%d %d %d %d", values[0], values[1], values[2], values[3]);
    return 0;
}
