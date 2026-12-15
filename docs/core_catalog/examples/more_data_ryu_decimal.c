#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "ryu/ryu.h"

int main(void)
{
    char price[32], small[32];
    int price_length = d2fixed_buffered_n(12.5, 2, price);
    int small_length = d2s_buffered_n(0.000000125, small);
    assert(price_length > 0 && price_length < 32);
    assert(small_length > 0 && small_length < 32);
    price[price_length] = 0; small[small_length] = 0;
    assert(strcmp(price, "12.50") == 0);
    assert(strcmp(small, "1.25E-7") == 0);
    printf("price %s; small %s\n", price, small);
    return 0;
}
