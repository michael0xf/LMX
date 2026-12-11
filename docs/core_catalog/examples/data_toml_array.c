#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "toml.h"
int main(void)
{
    const char *source = "weights = [3, 5, 8]\n";
    char *configuration = malloc(strlen(source) + 1), *error = malloc(200);
    toml_table_t *root;
    toml_array_t *weights;
    int64_t total = 0, value;
    int count, i;
    assert(configuration != NULL && error != NULL);
    strcpy(configuration, source);
    root = toml_parse(configuration, error, 200);
    assert(root != NULL);
    weights = toml_array_in(root, "weights");
    assert(weights != NULL);
    count = toml_array_nelem(weights);
    for (i = 0; i < count; ++i) {
        assert(toml_rtoi(toml_raw_at(weights, i), &value) == 0);
        total += value;
    }
    assert(count == 3 && total == 16);
    printf("weights: %d, total: %d\n", count, (int)total);
    toml_free(root);
    free(error);
    free(configuration);
    return 0;
}
