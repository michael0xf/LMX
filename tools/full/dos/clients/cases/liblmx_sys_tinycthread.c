#include "common.h"
#include "tinycthread/source/tinycthread.h"
static int square(void *p)
{
    int x = *(int *)p;
    return x * x;
}

int main(void)
{
    thrd_t t;
    int x = -8, result;
    CHECK(thrd_create(&t, square, &x) == thrd_success);
    CHECK(thrd_join(t, &result) == thrd_success);
    printf("%d", result);
    return 0;
}
