#include "common.h"
#include "kann/kann.h"

int main(void)
{
    float xs[] = {0, 0, 0, 0, 0}, ys[] = {1, 2, 3, 4, 5}, *x = xs, *y = ys;
    kann_t *a = kann_new(kann_layer_cost(kann_layer_input(1), 1, KANN_C_MSE), 0);
    CHECK(a);
    kann_set_batch_size(a, 5);
    kann_feed_bind(a, KANN_F_IN, 0, &x);
    kann_feed_bind(a, KANN_F_TRUTH, 0, &y);
    printf("%.6f", kann_cost(a, 0, 1));
    kann_delete(a);
    return 0;
}
