#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include "utf8.h"
int main(void)
{
    char *lower = utf8dup("ПРИВЕТ");
    assert(lower != NULL);
    assert(utf8casecmp("ПРИВЕТ", "привет") == 0);
    utf8lwr(lower);
    assert(utf8cmp(lower, "привет") == 0);
    puts(lower);
    free(lower);
    return 0;
}
