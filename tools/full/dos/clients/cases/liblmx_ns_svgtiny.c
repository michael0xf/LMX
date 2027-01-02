#include "common.h"
#include "libsvgtiny/include/svgtiny.h"

int main(void)
{
    struct svgtiny_diagram *d = svgtiny_create();
    CHECK(d);
    const char s[] = "<svg width=\"16\" height=\"16\"><rect width=\"3\" height=\"4\"/></svg>";
    CHECK(!svgtiny_parse(d, s, sizeof s - 1, "test.svg", 16, 16));
    printf("%d %d %d", d->width, d->height, (int)d->shape_count);
    svgtiny_free(d);
    return 0;
}
