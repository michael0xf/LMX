#include "common.h"
#include "system/discrete.c"

int main(void)
{
    char s[] = {1, 0, 0};
    printf("%.6f", likelihood(s, 3, 0.25));
    return 0;
}
