#include <assert.h>
#include <stdio.h>
#include "more_systems_nanojpeg.h"
#include "more_systems_fixtures.h"

int main(void) {
    njInit();
    assert(njDecode(more_systems_jpeg, MORE_SYSTEMS_JPEG_SIZE) == NJ_OK);
    assert(njGetWidth() == 8 && njGetHeight() == 8 && !njIsColor());
    assert(njGetImageSize() == 64);
    unsigned char *pixels = njGetImage();
    assert(pixels);
    for (int i = 0; i < 64; ++i) assert(pixels[i] == 128);
    njDone();
    puts("JPEG: 8x8 grey, all pixels = 128");
    return 0;
}
