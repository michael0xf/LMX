#include "common.h"
extern int64_t apr_time_now(void);

int main(void)
{
    int64_t a = apr_time_now(), b = apr_time_now();
    printf("%d %d", a > 0, b >= a);
    return 0;
}
