#include "common.h"
#include "hdf5.h"

int main(void)
{
    hsize_t dims[] = {2, 3, 4}, readback[3] = {0};
    hid_t s = H5Screate_simple(3, dims, NULL);
    CHECK(s >= 0);
    CHECK(H5Sget_simple_extent_dims(s, readback, NULL) == 3);
    printf("%d %d %d %d", (int)readback[0], (int)readback[1], (int)readback[2],
           (int)H5Sget_simple_extent_npoints(s));
    CHECK(!H5Sclose(s));
    return 0;
}
