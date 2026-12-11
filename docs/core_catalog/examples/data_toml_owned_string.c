#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "toml.h"
int main(void)
{
    const char *source = "title = \"Line\\nTwo\"\n";
    char *configuration = malloc(strlen(source) + 1), *error = malloc(200), *title = NULL;
    toml_table_t *root;
    assert(configuration != NULL && error != NULL);
    strcpy(configuration, source);
    root = toml_parse(configuration, error, 200);
    assert(root != NULL);
    assert(toml_rtos(toml_raw_in(root, "title"), &title) == 0);
    assert(title != NULL);
    toml_free(root);
    free(error);
    free(configuration);
    assert(strcmp(title, "Line\nTwo") == 0);
    printf("title bytes: %zu\n", strlen(title));
    free(title);
    return 0;
}
