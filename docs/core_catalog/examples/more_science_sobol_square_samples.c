#include <assert.h>
#include <stdio.h>
#include "lmx_sobol.h"

int main(void)
{
    int seed = 0;
    float point[2];
    const float expected[8] = {0,0,0.5f,0.5f,0.75f,0.25f,0.25f,0.75f};
    for (int i=0;i<4;++i) {
        lmx_sobol_i4_sobol(2, &seed, point);
        assert(point[0] == expected[2*i] && point[1] == expected[2*i+1]);
    }
    assert(seed == 4);
    puts("Sobol points = (0,0), (0.5,0.5), (0.75,0.25), (0.25,0.75)");
    return 0;
}
