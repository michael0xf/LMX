#include "common.h"
#include "whereami/src/whereami.h"
#include <ctype.h>

int main(void)
{
    char exe[512] = {0}, module[512] = {0};
    int n = wai_getExecutablePath(NULL, 0, NULL);
    CHECK(n >= 4 && n < sizeof exe);
    CHECK(wai_getExecutablePath(exe, n, NULL) == n && wai_getModulePath(module, n, NULL) == n);
    for (int i = n - 4; i < n; i++)
        putchar(toupper((unsigned char)exe[i]));
    printf(" %d", !strcmp(exe, module));
    return 0;
}
