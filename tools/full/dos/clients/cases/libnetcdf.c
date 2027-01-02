#include "common.h"
#include "netcdf.h"

int main(void)
{
    int f, d, v, src[] = {-123, 0, 42}, dst[3];
    CHECK(!nc_create("vector.nc", NC_CLOBBER, &f));
    CHECK(!nc_def_dim(f, "n", 3, &d));
    CHECK(!nc_def_var(f, "values", NC_INT, 1, &d, &v));
    CHECK(!nc_enddef(f));
    CHECK(!nc_put_var_int(f, v, src));
    CHECK(!nc_close(f));
    CHECK(!nc_open("vector.nc", NC_NOWRITE, &f));
    CHECK(!nc_inq_varid(f, "values", &v));
    CHECK(!nc_get_var_int(f, v, dst));
    CHECK(!nc_close(f));
    printf("%d %d %d", dst[0], dst[1], dst[2]);
    return 0;
}
