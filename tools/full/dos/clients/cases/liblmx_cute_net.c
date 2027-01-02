#include "common.h"
#include "cute_net.h"

int main(void)
{
    cn_endpoint_t ep;
    char text[64];
    CHECK(!cn_endpoint_init(&ep, "127.0.0.1:39500"));
    cn_endpoint_to_string(ep, text, sizeof text);
    printf("%s", text);
    return 0;
}
