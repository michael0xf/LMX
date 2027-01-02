#include "common.h"
#include "libbf/libbf.h"

int main(void)
{
    bf_context_t c = {0};
    bf_t q, r;
    bf_init(&c, &q);
    bf_init(&c, &r);
    bf_set_zero(&q, 0);
    bf_set_inf(&r, 0);
    printf("%d ", bf_cmp(&q, &r));
    bf_set_inf(&r, 1);
    printf("%d", bf_cmp(&q, &r));
    return 0;
}
