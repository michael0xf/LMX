#include "common.h"
extern uint32_t maxGridDiskSize(int, int64_t *);

int main(void)
{
    int64_t size;
    CHECK(!maxGridDiskSize(2, &size));
    printf("%d", (int)size);
    return 0;
}
