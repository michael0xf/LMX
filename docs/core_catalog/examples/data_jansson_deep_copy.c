#include <assert.h>
#include <stdio.h>
#include "jansson.h"
int main(void)
{
    json_t *original = json_loads("{\"settings\":{\"retries\":3}}", 0, NULL);
    json_t *copy, *settings, *replacement;
    assert(original != NULL);
    copy = json_deep_copy(original);
    assert(copy != NULL);
    settings = json_object_get(copy, "settings");
    assert(settings != NULL);
    replacement = json_integer(7);
    assert(replacement != NULL);
    assert(json_object_set_new(settings, "retries", replacement) == 0);
    assert(json_integer_value(json_object_get(json_object_get(original, "settings"), "retries")) == 3);
    assert(json_integer_value(json_object_get(settings, "retries")) == 7);
    json_decref(copy);
    json_decref(original);
    puts("retries: original 3, copy 7");
    return 0;
}
