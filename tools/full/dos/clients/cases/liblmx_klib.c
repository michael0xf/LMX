#include "common.h"
#include "klib/kstring.h"

int main(void)
{
    char text[] = "one,два,three";
    int n = 0, *offsets = NULL;
    int count = ksplit_core(text, ',', &n, &offsets);
    CHECK(count == 3);
    printf("%s %s %s", text + offsets[0], text + offsets[1], text + offsets[2]);
    free(offsets);
    return 0;
}
