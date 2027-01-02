#include "common.h"
#include "libnsgif/include/nsgif.h"
#include "pixel_gif.h"

static unsigned char pixel[4];
static void destroy(void *p) {}
static unsigned char *get(void *p) { return p; }
static void *create(int w, int h) { return (w == 1 && h == 1) ? pixel : NULL; }

int main(void)
{
    nsgif_bitmap_cb_vt cb = {create, destroy, get};
    nsgif_t *g;
    CHECK(!nsgif_create(&cb, 0, &g));
    CHECK(!nsgif_data_scan(g, sizeof image, image));
    nsgif_data_complete(g);
    nsgif_bitmap_t *out;
    CHECK(!nsgif_frame_decode(g, 0, &out) && out == pixel);
    hex(out, 4);
    nsgif_destroy(g);
    return 0;
}
