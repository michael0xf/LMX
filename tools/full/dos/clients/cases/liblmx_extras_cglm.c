#include "common.h"
#include "cglm/include/cglm/call/vec3.h"

int main(void)
{
    vec3 a = {2, 0, 0}, b = {3, 0, 0};
    printf("%.0f", glmc_vec3_dot(a, b));
    return 0;
}
