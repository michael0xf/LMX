#include "common.h"
#include "hdf5.h"
#include "hdf5_hl.h"

int main(void)
{
    int src[] = {-123, 0, 42}, dst[3];
    hsize_t n = 3;
    hid_t f = H5Fcreate("vector.h5", H5F_ACC_TRUNC, H5P_DEFAULT, H5P_DEFAULT);
    CHECK(f >= 0);
    CHECK(!H5LTmake_dataset_int(f, "values", 1, &n, src));
    CHECK(!H5Fclose(f));
    f = H5Fopen("vector.h5", H5F_ACC_RDONLY, H5P_DEFAULT);
    if (f < 0)
        H5Eprint2(H5E_DEFAULT, stdout);
    CHECK(f >= 0);
    CHECK(!H5LTread_dataset_int(f, "values", dst));
    CHECK(!H5Fclose(f));
    printf("%d %d %d", dst[0], dst[1], dst[2]);
    return 0;
}
