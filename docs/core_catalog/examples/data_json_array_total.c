#include <assert.h>
#include <stdio.h>
#include "cJSON.h"
int main(void)
{
    cJSON *root = cJSON_Parse("{\"prices\":[12,18,7]}");
    cJSON *prices;
    double total = 0;
    int count, i;
    assert(root != NULL);
    prices = cJSON_GetObjectItemCaseSensitive(root, "prices");
    assert(cJSON_IsArray(prices));
    count = cJSON_GetArraySize(prices);
    for (i = 0; i < count; ++i)
        total += cJSON_GetNumberValue(cJSON_GetArrayItem(prices, i));
    assert(count == 3 && total == 37);
    cJSON_Delete(root);
    printf("prices: %d, total: %.0f\n", count, total);
    return 0;
}
