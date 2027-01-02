#include "common.h"
#include "cute_headers/cute_c2.h"

int main(void)
{
    c2Circle a = {{0, 0}, 1}, b = {{3, 0}, 1};
    printf("%d %d", c2CircletoCircle(a, a), c2CircletoCircle(a, b));
    return 0;
}
