#include "common.h"
#include "lz4/lib/lz4.h"

int main(void)
{
    char compressed[64], out[64];
    int n = LZ4_compress_default("ABABAB", compressed, 6, sizeof compressed);
    CHECK(n > 0);
    CHECK(LZ4_decompress_safe(compressed, out, n, sizeof out) == 6);
    fwrite(out, 1, 6, stdout);
    return 0;
}
