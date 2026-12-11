#include <assert.h>
#include <math.h>
#include <stdio.h>
#include "pcg_variants.h"

int main(void) {
    struct pcg_state_setseq_64 generator;
    uint32_t expected[6] = {4,4,3,2,2,5};
    pcg_setseq_64_srandom_r(&generator, 42,54);
    for (int i = 0; i < 6; ++i) {
        uint32_t face = 1 + pcg_setseq_64_xsh_rr_32_boundedrand_r(&generator, 6);
        assert(face >= 1 && face <= 6);
        assert(face == expected[i]);
    }
    puts("die rolls = 4, 4, 3, 2, 2, 5");
    return 0;
}
