#include <assert.h>
#include <math.h>
#include <stdio.h>
#include "linmath.h"

int main(void) {
    vec3 axis = {0,0,1}, direction = {1,0,0}, turned;
    quat rotation;
    quat_rotate(rotation, 1.5707963267948966f, axis);
    quat_mul_vec3(turned, rotation, direction);
    assert(fabsf(turned[0]) < 1e-6f);
    assert(fabsf(turned[1] - 1.0f) < 1e-6f);
    assert(fabsf(turned[2]) < 1e-6f);
    puts("turned direction = (0, 1, 0)");
    return 0;
}
