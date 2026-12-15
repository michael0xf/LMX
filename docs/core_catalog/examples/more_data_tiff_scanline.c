#include <assert.h>
#include <stdio.h>
#include <stdint.h>
#include <tiffio.h>
#include "more_data_tiff_fixture.h"

int main(void)
{
    FILE *file = fopen("pixels.tif", "wb");
    TIFF *image;
    uint8_t pixels[2];
    assert(file != NULL && fwrite(more_data_tiff, 1, sizeof more_data_tiff, file) == sizeof more_data_tiff);
    assert(fclose(file) == 0);
    image = TIFFOpen("pixels.tif", "r");
    assert(image != NULL && TIFFScanlineSize(image) == 2);
    assert(TIFFReadScanline(image, pixels, 0, 0) == 1);
    assert(pixels[0] == 0 && pixels[1] == 255);
    TIFFClose(image);
    assert(remove("pixels.tif") == 0);
    puts("TIFF grayscale row: 0, 255");
    return 0;
}
