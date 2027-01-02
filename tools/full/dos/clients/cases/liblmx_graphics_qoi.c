#include "common.h"
#include "qoi/qoi.h"

int main(void)
{
    unsigned char in[] = {2, 4, 8, 255};
    qoi_desc d = {1, 1, 4, 0};
    int n;
    void *data = qoi_encode(in, &d, &n);
    CHECK(data);
    void *pixels = qoi_decode(data, n, &d, 4);
    CHECK(pixels);
    hex(pixels, 4);
    free(pixels);
    free(data);
    return 0;
}
