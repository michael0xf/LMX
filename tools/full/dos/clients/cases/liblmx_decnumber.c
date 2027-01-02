#include "common.h"
#include "decnumber/decNumber.h"

int main(void)
{
    decNumber d;
    char buf[64];
    decNumberFromInt32(&d, -42);
    printf("%s", decNumberToString(&d, buf));
    return 0;
}
