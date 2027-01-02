#include "common.h"
#include "mpack/src/mpack/mpack-common.h"

int main(void)
{
    printf("%d %d", mpack_utf8_check("я", 2), mpack_utf8_check("я", 1));
    return 0;
}
