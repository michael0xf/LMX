#include <assert.h>
#include <math.h>
#include <stdio.h>
#include "linmath.h"

int main(void) {
    vec3 incoming = {3,-4,0}, normal = {0,1,0}, reflected;
    vec3_reflect(reflected, incoming, normal);
    assert(reflected[0] == 3 && reflected[1] == 4 && reflected[2] == 0);
    assert(vec3_len(reflected) == vec3_len(incoming));
    puts("reflected velocity = (3, 4, 0); speed = 5");
    return 0;
}
