#include "common.h"
#include "zstd/lib/zstd.h"

int main(void)
{
    char x[1024], y[1024];
    size_t n = ZSTD_compress(x, sizeof x, "abcabc", 6, 1);
    CHECK(!ZSTD_isError(n));
    CHECK(ZSTD_decompress(y, sizeof y, x, n) == 6);
    fwrite(y, 1, 6, stdout);
    return 0;
}
