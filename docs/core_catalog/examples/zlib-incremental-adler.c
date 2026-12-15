#include <assert.h>
#include <stdio.h>
#include "zlib.h"
int main(void) {
    const Bytef message[] = "Wikipedia";
    uLong state = adler32(0, Z_NULL, 0), prefix;
    state = adler32(state, message, 2);
    prefix = state;
    assert(adler32(state, message + 2, 0) == prefix);
    state = adler32(state, message + 2, 4);
    state = adler32(state, message + 6, 3);
    assert(state == adler32(1, message, 9));
    assert(state == 0x11e60398UL);
    puts("zlib-incremental-adler: ok");
    return 0;
}
