#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "toml.h"
int main(void)
{
    const char *source = "[server]\nport = 8080\nenabled = true\n";
    char *configuration = malloc(strlen(source) + 1), *error = malloc(200);
    toml_table_t *root, *server;
    int64_t port = 0;
    int enabled = 0;
    assert(configuration != NULL && error != NULL);
    strcpy(configuration, source);
    root = toml_parse(configuration, error, 200);
    assert(root != NULL);
    server = toml_table_in(root, "server");
    assert(server != NULL);
    assert(toml_rtoi(toml_raw_in(server, "port"), &port) == 0);
    assert(toml_rtob(toml_raw_in(server, "enabled"), &enabled) == 0);
    assert(port == 8080 && enabled == 1);
    printf("server port: %d, enabled: %d\n", (int)port, enabled);
    toml_free(root);
    free(error);
    free(configuration);
    return 0;
}
