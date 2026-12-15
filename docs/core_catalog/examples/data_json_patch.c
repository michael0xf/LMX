#include <assert.h>
#include <stdio.h>
#include "cJSON.h"
#include "cJSON_Utils.h"
int main(void)
{
    cJSON *root = cJSON_Parse("{\"priority\":1,\"tags\":[\"todo\"]}");
    cJSON *patch = cJSON_Parse("[{\"op\":\"replace\",\"path\":\"/priority\",\"value\":3},{\"op\":\"add\",\"path\":\"/tags/-\",\"value\":\"review\"}]");
    char *encoded;
    assert(root != NULL && patch != NULL);
    assert(cJSONUtils_ApplyPatchesCaseSensitive(root, patch) == 0);
    assert(cJSON_GetNumberValue(cJSON_GetObjectItemCaseSensitive(root, "priority")) == 3);
    assert(cJSON_GetArraySize(cJSON_GetObjectItemCaseSensitive(root, "tags")) == 2);
    encoded = cJSON_PrintUnformatted(root);
    assert(encoded != NULL);
    puts(encoded);
    cJSON_free(encoded);
    cJSON_Delete(patch);
    cJSON_Delete(root);
    return 0;
}
