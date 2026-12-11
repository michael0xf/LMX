#include <assert.h>
#include <math.h>
#include <stdio.h>
#include "linmath.h"

int main(void) {
    vec3 a = {0,0,0}, b = {3,0,0}, c = {0,4,0};
    vec3 ab, ac, cross, normal;
    vec3_sub(ab, b, a);
    vec3_sub(ac, c, a);
    vec3_mul_cross(cross, ab, ac);
    float area = 0.5f * vec3_len(cross);
    assert(area > 0.0f);
    vec3_norm(normal, cross);
    assert(area == 6.0f);
    assert(normal[0] == 0 && normal[1] == 0 && normal[2] == 1);
    puts("area = 6; normal = (0, 0, 1)");
    return 0;
}
