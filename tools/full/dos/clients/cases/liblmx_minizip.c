#include "common.h"
#include "zlib/contrib/minizip/unzip.h"

int main(void)
{
    printf("%d", unzStringFileNameCompare("LMX", "lmx", 2));
    return 0;
}
