#include <assert.h>
#include <stdio.h>
#include <string.h>
#include <mpi.h>
#include <pnetcdf.h>

int main(void)
{
    int file, dimension, variable;
    int input[] = {3, 6, 9}, output[3];
    assert(MPI_Init(NULL, NULL) == MPI_SUCCESS);
    assert(ncmpi_create(MPI_COMM_SELF, "parallel.nc", NC_CLOBBER, MPI_INFO_NULL, &file) == NC_NOERR);
    assert(ncmpi_def_dim(file, "sample", 3, &dimension) == NC_NOERR);
    assert(ncmpi_def_var(file, "readings", NC_INT, 1, &dimension, &variable) == NC_NOERR);
    assert(ncmpi_enddef(file) == NC_NOERR);
    assert(ncmpi_put_var_int_all(file, variable, input) == NC_NOERR);
    assert(ncmpi_close(file) == NC_NOERR);
    assert(ncmpi_open(MPI_COMM_SELF, "parallel.nc", NC_NOWRITE, MPI_INFO_NULL, &file) == NC_NOERR);
    assert(ncmpi_inq_varid(file, "readings", &variable) == NC_NOERR);
    assert(ncmpi_get_var_int_all(file, variable, output) == NC_NOERR);
    assert(memcmp(input, output, sizeof input) == 0);
    assert(ncmpi_close(file) == NC_NOERR && remove("parallel.nc") == 0);
    assert(MPI_Finalize() == MPI_SUCCESS);
    puts("PnetCDF collective values: 3, 6, 9");
    return 0;
}
