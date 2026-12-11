#include <assert.h>
#include <stdio.h>
#include <string.h>
#include <hdf5.h>

int main(void)
{
    hsize_t dimensions[] = {3};
    int input[] = {2, 4, 8}, output[3];
    hid_t file = H5Fcreate("samples.h5", H5F_ACC_TRUNC, H5P_DEFAULT, H5P_DEFAULT);
    hid_t space, dataset;
    assert(file >= 0);
    space = H5Screate_simple(1, dimensions, NULL); assert(space >= 0);
    dataset = H5Dcreate2(file, "samples", H5T_STD_I32LE, space, H5P_DEFAULT, H5P_DEFAULT, H5P_DEFAULT);
    assert(dataset >= 0);
    assert(H5Dwrite(dataset, H5T_NATIVE_INT, H5S_ALL, H5S_ALL, H5P_DEFAULT, input) >= 0);
    assert(H5Dclose(dataset) >= 0 && H5Sclose(space) >= 0 && H5Fclose(file) >= 0);
    file = H5Fopen("samples.h5", H5F_ACC_RDONLY, H5P_DEFAULT); assert(file >= 0);
    dataset = H5Dopen2(file, "samples", H5P_DEFAULT); assert(dataset >= 0);
    assert(H5Dread(dataset, H5T_NATIVE_INT, H5S_ALL, H5S_ALL, H5P_DEFAULT, output) >= 0);
    assert(memcmp(input, output, sizeof input) == 0);
    assert(H5Dclose(dataset) >= 0 && H5Fclose(file) >= 0 && remove("samples.h5") == 0);
    puts("HDF5 samples: 2, 4, 8");
    return 0;
}
