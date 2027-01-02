#include "common.h"
#include "pl_mpeg/pl_mpeg.h"
extern int plm_buffer_read(plm_buffer_t *, int);

int main(void)
{
    unsigned char bytes[] = {0xaa, 0xb1};
    plm_buffer_t *p = plm_buffer_create_with_memory(bytes, 2, 0);
    CHECK(p);
    printf("%x", plm_buffer_read(p, 12));
    plm_buffer_destroy(p);
    return 0;
}
