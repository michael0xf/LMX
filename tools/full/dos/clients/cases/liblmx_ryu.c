#include "common.h"
#include "ryu/ryu/ryu.h"

int main(void)
{
    char s[64];
    d2s_buffered(1.25, s);
    printf("%s", s);
    return 0;
}
