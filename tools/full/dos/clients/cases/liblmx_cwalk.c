#include "common.h"
#include "cwalk/include/cwalk.h"

int main(void)
{
    char buf[128];
    CHECK(cwk_path_join("/tmp/a", "../b", buf, sizeof buf) == 6);
    printf("%s", buf);
    return 0;
}
