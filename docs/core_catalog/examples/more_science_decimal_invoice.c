#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "decDouble.h"

int main(void)
{
    decContext ctx;
    decDouble a, b, total;
    char text[DECDOUBLE_String];
    decContextDefault(&ctx, DEC_INIT_DECIMAL64);
    decDoubleFromString(&a, "0.10", &ctx);
    decDoubleFromString(&b, "0.20", &ctx);
    decDoubleAdd(&total, &a, &b, &ctx);
    decDoubleToString(&total, text);
    assert(strcmp(text, "0.30") == 0);
    assert(ctx.status == 0);
    puts("decimal total = 0.30");
    return 0;
}
