#include "common.h"
typedef uint64_t hsize_t;
typedef int64_t hid_t;
enum { H5F_ACC_RDONLY = 0, H5F_ACC_TRUNC = 2, H5P_DEFAULT = 0 };
extern hid_t H5Fcreate(const char *, unsigned, hid_t, hid_t);
extern hid_t H5Fopen(const char *, unsigned, hid_t);
extern int H5Fclose(hid_t);
extern int H5LTmake_dataset_int(hid_t, const char *, int, const hsize_t *, const int *);
extern int H5LTread_dataset_int(hid_t, const char *, int *);

int main(void)
{
    int src[] = {-123, 0, 42}, dst[3];
    hsize_t n = 3;
    hid_t f = H5Fcreate("vector.h5", H5F_ACC_TRUNC, H5P_DEFAULT, H5P_DEFAULT);
    CHECK(f >= 0);
    CHECK(!H5LTmake_dataset_int(f, "values", 1, &n, src));
    CHECK(!H5Fclose(f));
    f = H5Fopen("vector.h5", H5F_ACC_RDONLY, H5P_DEFAULT);
    CHECK(f >= 0);
    CHECK(!H5LTread_dataset_int(f, "values", dst));
    CHECK(!H5Fclose(f));
    printf("%d %d %d", dst[0], dst[1], dst[2]);
    return 0;
}
