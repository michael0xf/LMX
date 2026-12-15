#include <assert.h>
#include <stdio.h>
#include <string.h>
#include <netcdf.h>

int main(void)
{
    int file, dimension, variable;
    int input[] = {5, 10, 15}, output[3];
    assert(nc_create("readings.nc", NC_CLOBBER, &file) == NC_NOERR);
    assert(nc_def_dim(file, "sample", 3, &dimension) == NC_NOERR);
    assert(nc_def_var(file, "readings", NC_INT, 1, &dimension, &variable) == NC_NOERR);
    assert(nc_enddef(file) == NC_NOERR);
    assert(nc_put_var_int(file, variable, input) == NC_NOERR);
    assert(nc_close(file) == NC_NOERR);
    assert(nc_open("readings.nc", NC_NOWRITE, &file) == NC_NOERR);
    assert(nc_inq_varid(file, "readings", &variable) == NC_NOERR);
    assert(nc_get_var_int(file, variable, output) == NC_NOERR);
    assert(memcmp(input, output, sizeof input) == 0);
    assert(nc_close(file) == NC_NOERR && remove("readings.nc") == 0);
    puts("netCDF readings: 5, 10, 15");
    return 0;
}
