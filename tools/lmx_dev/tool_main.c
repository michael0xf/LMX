/* A host entry point shared by seed builds and the distributed Tool.
   The translator reads its own unmodified lmx.c beside the executable. */
#define main lmx_tool_main
#include "lmx.c"
#undef main

#include <stdio.h>
#include <string.h>
#include "lmx_about.h"

int main(int argc, char **argv)
{
    if (argc == 2 && strcmp(argv[1], "about") == 0)
        return fputs(lmx_about, stdout) == EOF || fflush(stdout) != 0;
    return lmx_tool_main(argc, argv);
}
