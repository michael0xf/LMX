/* An ordinary C99 caller. All checks run in the embedded LMX program. */
#include "lmx_loader.h"
#include <string.h>

int main(int argc, char **argv)
{
    if (argc == 2 && strcmp(argv[1], "about") == 0)
        return lmx_loader_apply("about", NULL, NULL, NULL, 0, 0);
    return argc == 1 ? lmx_loader_check() : 2;
}
