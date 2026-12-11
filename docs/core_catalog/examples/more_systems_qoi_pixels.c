#include <assert.h>
#include <stdio.h>
#include "qoi.h"
#include <stdlib.h>
#include <string.h>

int main(void) {
    const unsigned char pixels[] = {255,0,0,255, 0,255,0,128, 0,0,255,0};
    qoi_desc format = {3,1,4,QOI_SRGB}, restored;
    int size = 0;
    void *encoded = qoi_encode(pixels, &format, &size);
    assert(encoded && size > 0);
    void *decoded = qoi_decode(encoded, size, &restored, 4);
    assert(decoded && restored.width == 3 && restored.height == 1 && restored.channels == 4);
    assert(memcmp(decoded, pixels, sizeof(pixels)) == 0);
    free(decoded);
    free(encoded);
    puts("QOI: 3 RGBA pixels preserved");
    return 0;
}
