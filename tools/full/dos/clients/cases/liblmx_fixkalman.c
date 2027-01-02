#include "common.h"
#include "fixkalman/fixkalman.h"

int main(void)
{
    kalman16_t k;
    kalman_filter_initialize(&k, 3, 1);
    printf("%u %u %u", k.x.rows, k.x.columns, k.x.errors);
    return 0;
}
