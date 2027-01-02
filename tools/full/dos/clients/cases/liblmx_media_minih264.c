#include "common.h"
#include "minih264/minih264e.h"

int main(void)
{
    H264E_create_param_t p = {.width = 32, .height = 32, .gop = 1};
    int a = 0, b = 0;
    int rc = H264E_sizeof(&p, &a, &b);
    printf("%d %d %d", rc, a > 0, b > 0);
    return 0;
}
