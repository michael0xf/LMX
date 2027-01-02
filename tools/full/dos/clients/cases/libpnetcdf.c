#include "common.h"
#include "pnetcdf.h"

int main(void)
{
    int f, dim, var, src[] = {-153, 42}, dst[2];
    MPI_Offset start = 0, count = 2;
    CHECK(!ncmpi_create(MPI_COMM_WORLD, "rank.nc", NC_CLOBBER, MPI_INFO_NULL, &f));
    CHECK(!ncmpi_def_dim(f, "n", count, &dim));
    CHECK(!ncmpi_def_var(f, "value", NC_INT, 1, &dim, &var));
    CHECK(!ncmpi_enddef(f));
    CHECK(!ncmpi_put_vara_int_all(f, var, &start, &count, src));
    CHECK(!ncmpi_close(f));
    CHECK(!ncmpi_open(MPI_COMM_WORLD, "rank.nc", NC_NOWRITE, MPI_INFO_NULL, &f));
    CHECK(!ncmpi_inq_varid(f, "value", &var));
    CHECK(!ncmpi_get_vara_int_all(f, var, &start, &count, dst));
    CHECK(!ncmpi_close(f));
    printf("%d %d", dst[0], dst[1]);
    return 0;
}
