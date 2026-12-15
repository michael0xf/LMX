#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "divsufsort.h"

int main(void)
{
    const sauchar_t text[] = "banana";
    const saidx_t expected[] = {5, 3, 1, 0, 4, 2};
    saidx_t suffixes[6], first = -1;
    assert(divsufsort(text, suffixes, 6) == 0);
    assert(sufcheck(text, suffixes, 6, 0) == 0);
    assert(memcmp(suffixes, expected, sizeof expected) == 0);
    assert(sa_search(text, 6, (const sauchar_t *)"ana", 3, suffixes, 6, &first) == 2);
    assert(first == 1 && suffixes[first] == 3 && suffixes[first + 1] == 1);
    puts("banana: ana occurs at positions 1 and 3");
    return 0;
}
