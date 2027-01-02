#include "common.h"
#include "tiny_regex_c/re.h"

int main(void)
{
    int n, pos = re_match("[0-9]+", "value42", &n);
    printf("%d %d", pos, n);
    return 0;
}
