#include "common.h"
#include "h264bsd/src/h264bsd_util.h"

int main(void)
{
    printf("%d", (int)h264bsdCountLeadingZeros(0x10000000, 32));
    return 0;
}
