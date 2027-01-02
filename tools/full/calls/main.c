#include <stdio.h>
#include <stdlib.h>
#include "entries.h"

int main(int argc, char **argv)
{
    char *end;
    if (argc != 2 || !*argv[1]) return 2;
    unsigned long i = strtoul(argv[1], &end, 10);
    if (*end || i >= sizeof tests / sizeof tests[0]) return 2;
    int rc = tests[i]();
    return fflush(stdout) == EOF ? 3 : rc;
}
