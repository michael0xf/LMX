#include <assert.h>
#include <math.h>
#include <stdio.h>
#include "linmath.h"

int main(void) {
    mat4x4 transform, inverse;
    vec4 local = {1,2,3,1}, world, restored;
    mat4x4_translate(transform, 10,-2,5);
    mat4x4_mul_vec4(world, (const float (*)[4])transform, local);
    mat4x4_invert(inverse, (const float (*)[4])transform);
    mat4x4_mul_vec4(restored, (const float (*)[4])inverse, world);
    assert(world[0] == 11 && world[1] == 0 && world[2] == 8 && world[3] == 1);
    for (int i = 0; i < 4; ++i) assert(fabsf(restored[i] - local[i]) < 1e-6f);
    puts("world = (11, 0, 8); local point restored");
    return 0;
}
