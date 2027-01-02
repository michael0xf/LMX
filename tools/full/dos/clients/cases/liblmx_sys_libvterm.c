#include "common.h"
#include "libvterm/include/vterm.h"

int main(void)
{
    VTerm *v = vterm_new(24, 80);
    CHECK(v);
    vterm_set_size(v, 27, 96);
    int h, w;
    vterm_get_size(v, &h, &w);
    printf("%d %d", h, w);
    vterm_free(v);
    return 0;
}
