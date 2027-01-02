#include "common.h"
#include "libcss/src/utils/utils.h"

int main(void)
{
    size_t n;
    css_fixed x = css__number_from_string((const uint8_t *)"1.5pt", 5, 0, &n);
    printf("%d %d", (int)x, (int)n);
    return 0;
}
