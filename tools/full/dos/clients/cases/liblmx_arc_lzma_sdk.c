#include "common.h"
#include "lzma_sdk/C/7zCrc.h"

int main(void)
{
    CrcGenerateTable();
    printf("%08x", (unsigned)CrcCalc("123456789", 9));
    return 0;
}
