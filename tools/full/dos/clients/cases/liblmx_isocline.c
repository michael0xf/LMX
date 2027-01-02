#include "common.h"
#include "isocline/include/isocline.h"

int main(void)
{
    printf("%ld %ld", ic_next_char("яz", 0), ic_prev_char("яz", 2));
    return 0;
}
