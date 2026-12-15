#include <assert.h>
#include <math.h>
#include <stdio.h>
#include "linmath.h"

int main(void) {
    vec3 start = {1, 2, 3}, target = {4, 6, 3};
    vec3 difference, direction, step;
    vec3_sub(difference, target, start);
    float distance = vec3_len(difference);
    assert(distance > 0.0f);
    vec3_norm(direction, difference);
    vec3_scale(step, direction, 2.0f);
    assert(fabsf(distance - 5.0f) < 1e-6f);
    assert(fabsf(vec3_len(direction) - 1.0f) < 1e-6f);
    assert(fabsf(step[0] - 1.2f) < 1e-6f && fabsf(step[1] - 1.6f) < 1e-6f);
    puts("distance = 5; step = (1.2, 1.6, 0)");
    return 0;
}
