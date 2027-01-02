#include "common.h"
#include "cmp/cmp.h"
static size_t writer(cmp_ctx_t *c, const void *d, size_t n)
{
    for (size_t i = 0; i < n; ++i)
        printf("%02x", ((const unsigned char *)d)[i]);
    return n;
}

int main(void)
{
    cmp_ctx_t c;
    cmp_init(&c, 0, 0, 0, writer);
    CHECK(cmp_write_pfix(&c, 42));
    return 0;
}
