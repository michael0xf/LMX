#include "common.h"
#include "h3api.h"

int main(void)
{
    int64_t size;
    CHECK(!maxGridDiskSize(2, &size));
    printf("%d", (int)size);
    return 0;
}
