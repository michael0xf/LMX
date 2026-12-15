#include <assert.h>
#include <stdio.h>
#include "more_systems_tjpg_callbacks.h"

int main(void) {
    JDEC decoder;
    unsigned char workspace[4096];
    more_systems_jpeg_io io = {0,0};
    assert(jd_prepare(&decoder, more_systems_jpeg_read, workspace, sizeof(workspace), &io) == JDR_OK);
    assert(decoder.width == 8 && decoder.height == 8);
    assert(jd_decomp(&decoder, more_systems_jpeg_write, 0) == JDR_OK);
    assert(io.pixels == 64);
    puts("TJpgDec: 64 RGB pixels received");
    return 0;
}
