#include <assert.h>
#include <math.h>
#include <stdio.h>
#include "cglm/cglm.h"

int main(void) {
    float readings[] = {10,35,90};
    float expected[] = {0,50,200};
    for (int i = 0; i < 3; ++i) {
        float fraction = glm_percentc(20,80,readings[i]);
        float pixels = glm_lerpc(0,200,fraction);
        assert(pixels == expected[i]);
    }
    puts("progress bars = 0, 50, 200 pixels");
    return 0;
}
