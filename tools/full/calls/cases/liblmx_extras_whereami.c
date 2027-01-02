#include "common.h"
#include "whereami/src/whereami.h"
#include <ctype.h>

int main(void)
{
    char path[4096] = {0};
    int split = -1;
    int n = wai_getExecutablePath(NULL, 0, NULL);
    CHECK(n >= 9 && n < sizeof path);
    CHECK(wai_getExecutablePath(path, n, &split) == n);
    CHECK(split >= 0 && split + 10 == n);
    for (int i = split + 1; i < n; i++)
        putchar(tolower((unsigned char)path[i]));
    return 0;
}
