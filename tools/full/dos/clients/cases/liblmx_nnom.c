#include "common.h"
extern void local_relu_q7(int8_t *, uint32_t);

int main(void)
{
    int8_t x[] = {127, 0, -1};
    local_relu_q7(x, 3);
    hex(x, 3);
    return 0;
}
