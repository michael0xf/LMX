#include "common.h"
#include "jsmn/jsmn.h"

int main(void)
{
    jsmn_parser p;
    jsmntok_t t[16];
    jsmn_init(&p);
    printf("%d", jsmn_parse(&p, "{\"a\":1}", 7, t, 16));
    return 0;
}
