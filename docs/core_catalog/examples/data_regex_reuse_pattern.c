#include <assert.h>
#include <stdio.h>
#include "re.h"
int main(void)
{
    re_t pattern = re_compile("^[A-Z][A-Z]-[0-9][0-9][0-9]$");
    int length = 0;
    assert(pattern != NULL);
    assert(re_matchp(pattern, "AB-123", &length) == 0 && length == 6);
    assert(re_matchp(pattern, "ZX-009", &length) == 0 && length == 6);
    assert(re_matchp(pattern, "ab-123", &length) == -1);
    assert(re_matchp(pattern, "AB-123x", &length) == -1);
    puts("codes: 2 accepted, 2 rejected");
    return 0;
}
