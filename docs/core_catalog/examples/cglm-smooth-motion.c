#include <assert.h>
#include <stdio.h>
#include "cglm/cglm.h"

int main(void) {
    float elapsed = 1.0f, duration = 4.0f;
    float fraction = glm_smoothstep(0.0f, 1.0f, elapsed / duration);
    float position = glm_lerp(10.0f, 30.0f, fraction);
    assert(fraction == 0.15625f);
    assert(position == 13.125f);
    assert(glm_lerp(10.0f, 30.0f, glm_smoothstep(0, 1, 0)) == 10);
    assert(glm_lerp(10.0f, 30.0f, glm_smoothstep(0, 1, 1)) == 30);
    puts("fraction = 0.15625; position = 13.125");
    return 0;
}
