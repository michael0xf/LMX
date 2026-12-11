#include <assert.h>
#include <stdio.h>
#include "xxhash.h"
int main(void) {
    const unsigned char bytes[]={'a','b',0,'c'};
    XXH32_hash_t whole=XXH32(bytes,4,0), prefix=XXH32(bytes,2,0);
    assert(whole!=prefix);
    assert(XXH32("abc",3,0)==0x32d153ffU);
    assert(XXH32(bytes,4,42)!=whole);
    puts("xxhash-binary-length: ok"); return 0;
}
