#include <assert.h>
#include <stdio.h>
#include "xxhash.h"
int main(void) {
    const char name[]="asset/texture.png";
    XXH128_hash_t value=XXH3_128bits(name,sizeof name-1), restored;
    XXH128_canonical_t bytes;
    XXH128_canonicalFromHash(&bytes,value);
    restored=XXH128_hashFromCanonical(&bytes);
    assert(restored.low64==value.low64 && restored.high64==value.high64);
    assert(bytes.digest[0]==(unsigned char)(value.high64>>56));
    assert(bytes.digest[15]==(unsigned char)value.low64);
    puts("xxhash-canonical-128: ok"); return 0;
}
