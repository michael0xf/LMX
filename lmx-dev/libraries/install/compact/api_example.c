/* A small consumer of the test SDK. The caller supplies the repository
   root and an empty, private HOME. It never requests network access. */
#include <stddef.h>
#include "lmx_loader.h"

int main(int argc, char **argv)
{
    if (argc != 2) return 2;
    if (lmx_loader_check() ||
        lmx_loader_apply("list", NULL, NULL, NULL, 0, 0) ||
        lmx_loader_apply("add", "toy", "1", argv[1], 0, 0) ||
        lmx_loader_apply("add", "toy", "1", argv[1], 0, 1) ||
        lmx_loader_apply("remove", "toy", "1", NULL, 0, 1)) return 1;
    return 0;
}
