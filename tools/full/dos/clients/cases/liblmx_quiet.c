#include "common.h"
#include "quiet/include/quiet.h"

int main(void)
{
    size_t n = 0;
    char **keys = quiet_profile_keys_str("{\"profile\":{}}", &n);
    CHECK(keys && n == 1 && keys[0]);
    printf("%d %s", (int)n, keys[0]);
    free(keys[0]);
    free(keys);
    return 0;
}
