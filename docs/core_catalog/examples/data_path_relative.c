#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "cwalk.h"
int main(void)
{
    char *relative = malloc(128), *restored = malloc(128);
    assert(relative != NULL && restored != NULL);
    cwk_path_set_style(CWK_STYLE_UNIX);
    assert(cwk_path_get_relative("/srv/site/pages", "/srv/site/assets/logo.svg", relative, 128) < 128);
    assert(strcmp(relative, "../assets/logo.svg") == 0);
    assert(cwk_path_get_absolute("/srv/site/pages", relative, restored, 128) < 128);
    assert(strcmp(restored, "/srv/site/assets/logo.svg") == 0);
    printf("link: %s\n", relative);
    free(restored);
    free(relative);
    return 0;
}
