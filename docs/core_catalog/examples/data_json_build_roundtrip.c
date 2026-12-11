#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "cJSON.h"
int main(void)
{
    cJSON *root = cJSON_CreateObject(), *restored;
    char *encoded;
    assert(root != NULL);
    assert(cJSON_AddStringToObject(root, "name", "Ada \"L.\"") != NULL);
    assert(cJSON_AddNumberToObject(root, "tasks", 3) != NULL);
    encoded = cJSON_PrintUnformatted(root);
    assert(encoded != NULL);
    assert(strcmp(encoded, "{\"name\":\"Ada \\\"L.\\\"\",\"tasks\":3}") == 0);
    restored = cJSON_Parse(encoded);
    assert(restored != NULL && cJSON_Compare(root, restored, 1));
    puts(encoded);
    cJSON_Delete(restored);
    cJSON_free(encoded);
    cJSON_Delete(root);
    return 0;
}
