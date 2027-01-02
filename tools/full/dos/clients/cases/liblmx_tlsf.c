#include "common.h"
#include "tlsf/tlsf.h"

int main(void)
{
    _Alignas(8) unsigned char arena[65536];
    tlsf_t p = tlsf_create_with_pool(arena, sizeof arena);
    CHECK(p);
    unsigned char *m = tlsf_malloc(p, 128);
    CHECK(m && m >= arena && m + 128 <= arena + sizeof arena);
    printf("%d ", (int)tlsf_block_size(m));
    tlsf_free(p, m);
    printf("%d", tlsf_check(p));
    tlsf_destroy(p);
    return 0;
}
