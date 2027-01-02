/* khmm uses the POSIX drand48 sequence for observation simulation. */
#include <stdint.h>
static inline double lmx_observation_uniform(void) {
    static uint64_t state=UINT64_C(0x1234abcd330e);
    state=(UINT64_C(0x5deece66d)*state+11u)&UINT64_C(0xffffffffffff);
    return state/281474976710656.0;
}
#define drand48() lmx_observation_uniform()
