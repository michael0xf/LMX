#include <assert.h>
#include <stdio.h>
#include "xxhash.h"
int main(void) {
    XXH64_state_t *state=XXH64_createState();
    int failed=0;
    if(!state) return 1;
    if(XXH64_reset(state,42)!=XXH_OK || XXH64_update(state,"first-",6)!=XXH_OK) failed=1;
    if(!failed) {
        assert(XXH64_digest(state)==XXH64("first-",6,42));
        if(XXH64_update(state,"second",6)!=XXH_OK) failed=1;
    }
    if(!failed) assert(XXH64_digest(state)==XXH64("first-second",12,42));
    if(XXH64_freeState(state)!=XXH_OK) failed=1;
    if(failed) return 1;
    puts("xxhash-stream-snapshot: ok"); return 0;
}
