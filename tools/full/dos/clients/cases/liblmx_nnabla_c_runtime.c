#include "common.h"
typedef struct {
    int size;
    int *data;
} shape_t;
extern int lmx_nnabla_calc_shape_size(shape_t);

int main(void)
{
    int shape[] = {2, 3, 4};
    printf("%d", lmx_nnabla_calc_shape_size((shape_t){3, shape}));
    return 0;
}
