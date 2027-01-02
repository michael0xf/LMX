#include "common.h"
extern size_t vector_byte_size(int, size_t);

int main(void)
{
    printf("%d", (int)vector_byte_size(223, 8));
    return 0;
}
