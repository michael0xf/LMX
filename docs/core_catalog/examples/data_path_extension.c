#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "cwalk.h"
int main(void)
{
    char *output = malloc(128);
    const char *extension = NULL;
    size_t length = 0;
    assert(output != NULL);
    cwk_path_set_style(CWK_STYLE_UNIX);
    assert(cwk_path_change_extension("archive/report.csv", ".json", output, 128) < 128);
    assert(strcmp(output, "archive/report.json") == 0);
    assert(cwk_path_get_extension(output, &extension, &length));
    assert(length == 5 && memcmp(extension, ".json", length) == 0);
    puts(output);
    free(output);
    return 0;
}
