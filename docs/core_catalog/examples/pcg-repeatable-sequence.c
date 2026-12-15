#include <assert.h>
#include <math.h>
#include <stdio.h>
#include "pcg_variants.h"

int main(void) {
    struct pcg_state_setseq_64 first, second;
    uint32_t sequence[6];
    pcg_setseq_64_srandom_r(&first, 42,54);
    pcg_setseq_64_srandom_r(&second, 42,54);
    for (int i = 0; i < 6; ++i) {
        sequence[i] = pcg_setseq_64_xsh_rr_32_random_r(&first);
        assert(sequence[i] == pcg_setseq_64_xsh_rr_32_random_r(&second));
    }
    assert(sequence[0] == UINT32_C(2707161783));
    assert(sequence[1] == UINT32_C(2068313097));
    puts("repeatable prefix = 2707161783, 2068313097");
    return 0;
}
