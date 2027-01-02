#include "common.h"
#include "cute_sync.h"

int main(void)
{
    cute_atomic_int_t n = {0};
    cute_atomic_set(&n, 35);
    int old = cute_atomic_add(&n, 7);
    printf("%d %d", old, cute_atomic_get(&n));
    return 0;
}
