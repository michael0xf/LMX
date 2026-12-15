#include <assert.h>
#include <stdio.h>
#include "whereami.h"
#include <stdlib.h>

int main(void) {
    int length = wai_getExecutablePath(NULL, 0, NULL), directory_end = 0;
    assert(length > 0);
    char *path = malloc((size_t)length + 1);
    assert(path);
    assert(wai_getExecutablePath(path, length, &directory_end) == length);
    path[length] = 0;
    assert(path[0] == '/' && directory_end > 0 && directory_end < length);
    assert(path[directory_end] == '/');
    FILE *file = fopen(path, "rb");
    assert(file);
    assert(fclose(file) == 0);
    free(path);
    puts("executable path and directory boundary found");
    return 0;
}
