/* A small consumer of the test SDK. The caller supplies the repository
   root and an empty, private HOME. It never requests network access. */
#include <stdlib.h>
#include <string.h>
#include "lmx_loader.h"

int main(int argc, char **argv)
{
    size_t required = 0, completed = 0;
    char *rows;
    int ok;
    if (argc != 2) return 2;
    if (lmx_loader_list(NULL, 0, 0, NULL, 0, &required) || !required) return 1;
    rows = malloc(required);
    if (!rows) return 1;
    ok = lmx_loader_list(NULL, 0, 0, rows, required, &required) == 0 &&
         strlen(rows) + 1 == required && strstr(rows, "toy@any\t1\tlmx\t") != NULL;
    free(rows);
    if (!ok) return 1;
    if (lmx_loader_install("toy@any\t1", argv[1], 0, 0, &completed) != 2 || completed ||
        lmx_loader_install("toy@any\t1\nmissing\t1", argv[1], 0, 1, &completed) != 2 ||
        completed) return 1;
    /* The previous invalid selection must have left toy uninstalled. */
    if (lmx_loader_check() ||
        lmx_loader_apply("list", NULL, NULL, NULL, 0, 0) ||
        lmx_loader_apply("add", "toy", "1", argv[1], 0, 0) ||
        lmx_loader_apply("add", "toy", "1", argv[1], 0, 1) ||
        lmx_loader_apply("remove", "toy", "1", NULL, 0, 1) ||
        lmx_loader_install("toy@any\t1", argv[1], 0, 1, &completed) || completed != 1 ||
        lmx_loader_apply("remove", "toy", "1", NULL, 0, 1)) return 1;
    return 0;
}
