#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "kstring.h"

int main(void)
{
    kstring_t text = {0, 0, NULL};
    char *owned;
    assert(kputs("sensor-", &text) >= 0);
    assert(kputw(42, &text) >= 0);
    assert(ks_len(&text) == 9 && strcmp(ks_str(&text), "sensor-42") == 0);
    owned = ks_release(&text);
    assert(owned != NULL && text.s == NULL && text.l == 0);
    puts(owned);
    free(owned);
    return 0;
}
