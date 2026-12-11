#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "jansson.h"
int main(void)
{
    json_t *invalid = json_loads("{\"mode\":\"safe\",\"mode\":\"fast\"}", JSON_REJECT_DUPLICATES, NULL);
    json_t *root;
    const char *name;
    assert(invalid == NULL);
    root = json_loads("{\"name\":\"\\u03b1\",\"count\":42}", JSON_REJECT_DUPLICATES, NULL);
    assert(root != NULL);
    name = json_string_value(json_object_get(root, "name"));
    assert(name != NULL && strcmp(name, "α") == 0);
    assert(json_integer_value(json_object_get(root, "count")) == 42);
    printf("decoded name: %s\n", name);
    json_decref(root);
    return 0;
}
