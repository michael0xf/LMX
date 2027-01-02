#include "common.h"
#include "zlib/zlib.h"

int main(void)
{
    unsigned char bytes[] = {1, 2, 3, 4}, compressed[128], out[4];
    uLongf n = 128, m = 4;
    CHECK(!compress(compressed, &n, bytes, 4));
    CHECK(!uncompress(out, &m, compressed, n));
    hex(out, m);
    return 0;
}
