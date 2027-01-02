/* Serial round trips. Node creates the private directory, and instantiates
 * one WASI reactor per call. The only preopen is mapped to /tmp. */
#include "hdf5.h"
#include "hdf5_hl.h"
#include "matio.h"
#include "netcdf.h"
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

#define FILE_NAME "/tmp/vector"
#define NAME "values"

int lmx_hdf5(const int32_t *source, size_t count, int32_t *dest) {
    hsize_t size = count;
    hid_t file = H5Fcreate(FILE_NAME, H5F_ACC_TRUNC, H5P_DEFAULT, H5P_DEFAULT);
    if (file < 0) return 1;
    int status = H5LTmake_dataset_int(file, NAME, 1, &size, source);
    if (H5Fclose(file) < 0 || status < 0) return 2;
    file = H5Fopen(FILE_NAME, H5F_ACC_RDONLY, H5P_DEFAULT);
    if (file < 0) return 3;
    status = H5LTread_dataset_int(file, NAME, dest);
    return H5Fclose(file) < 0 || status < 0 ? 4 : 0;
}

int lmx_mat(const int32_t *source, size_t count, int32_t *dest, int hdf) {
    mat_t *file = Mat_CreateVer(FILE_NAME, NULL, hdf ? MAT_FT_MAT73 : MAT_FT_MAT5);
    if (!file) return 1;
    size_t dims[2] = {count, 1};
    matvar_t *entry = Mat_VarCreate(NAME, MAT_C_INT32, MAT_T_INT32, 2, dims, (void*)source, 0);
    int status = entry ? Mat_VarWrite(file, entry, MAT_COMPRESSION_NONE) : -1;
    if (entry) Mat_VarFree(entry);
    if (Mat_Close(file) || status) return 2;
    file = Mat_Open(FILE_NAME, MAT_ACC_RDONLY);
    if (!file) return 3;
    entry = Mat_VarRead(file, NAME);
    status = !entry || !entry->data || entry->data_type != MAT_T_INT32 ||
             entry->nbytes != count * sizeof(*dest);
    if (!status) memcpy(dest, entry->data, entry->nbytes);
    if (entry) Mat_VarFree(entry);
    return Mat_Close(file) || status ? 4 : 0;
}

int lmx_netcdf(const int32_t *source, size_t count, int32_t *dest, int format) {
    int file, dim, var;
    int mode = format == 1 ? NC_NETCDF4 : format == 2 ? NC_64BIT_DATA : NC_CLOBBER;
    int rc = nc_create(FILE_NAME, mode, &file);
    if (rc) return rc;
    if (!(rc = nc_def_dim(file, "n", count, &dim)) &&
        !(rc = nc_def_var(file, NAME, NC_INT, 1, &dim, &var)) &&
        !(rc = nc_enddef(file)))
        rc = nc_put_var_int(file, var, source);
    int closed = nc_close(file);
    if (rc || closed) return rc ? rc : closed;
    if ((rc = nc_open(FILE_NAME, NC_NOWRITE, &file))) return rc;
    if (!(rc = nc_inq_varid(file, NAME, &var)))
        rc = nc_get_var_int(file, var, dest);
    closed = nc_close(file);
    return rc ? rc : closed;
}
