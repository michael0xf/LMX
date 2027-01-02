#include "common.h"
#include "cjson/cJSON.h"

int main(void)
{
    cJSON *v = cJSON_Parse("42");
    CHECK(v);
    printf("%.0f", cJSON_GetNumberValue(v));
    cJSON_Delete(v);
    return 0;
}
