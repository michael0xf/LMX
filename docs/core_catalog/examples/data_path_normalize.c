#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "cwalk.h"
int main(void)
{
    char *normalized = malloc(128);
    size_t length;
    assert(normalized != NULL);
    cwk_path_set_style(CWK_STYLE_UNIX);
    length = cwk_path_normalize("/home/ana/./notes/../report.txt", normalized, 128);
    assert(length < 128 && length == strlen(normalized));
    assert(strcmp(normalized, "/home/ana/report.txt") == 0);
    puts(normalized);
    free(normalized);
    return 0;
}
