#include "common.h"
#include "extensions/text_hash_extra/include/divsufsort64.h"

int main(void)
{
    int64_t x[3];
    CHECK(divsufsort64((const unsigned char *)"aba", x, 3) == 0);
    printf("%d %d %d", (int)x[0], (int)x[1], (int)x[2]);
    return 0;
}
