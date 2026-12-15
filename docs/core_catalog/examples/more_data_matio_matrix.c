#include <assert.h>
#include <stdio.h>
#include <string.h>
#include <matio.h>

int main(void)
{
    size_t dimensions[] = {2, 2};
    double values[] = {1, 2, 3, 4};
    mat_t *file = Mat_CreateVer("matrix.mat", "Example matrix", MAT_FT_MAT5);
    matvar_t *variable;
    assert(file != NULL);
    variable = Mat_VarCreate("samples", MAT_C_DOUBLE, MAT_T_DOUBLE, 2, dimensions, values, 0);
    assert(variable != NULL && Mat_VarWrite(file, variable, MAT_COMPRESSION_NONE) == 0);
    Mat_VarFree(variable); assert(Mat_Close(file) == 0);
    file = Mat_Open("matrix.mat", MAT_ACC_RDONLY);
    assert(file != NULL);
    variable = Mat_VarRead(file, "samples");
    assert(variable != NULL && variable->rank == 2 && variable->dims[0] == 2 && variable->dims[1] == 2);
    assert(variable->class_type == MAT_C_DOUBLE && memcmp(variable->data, values, sizeof values) == 0);
    Mat_VarFree(variable); assert(Mat_Close(file) == 0);
    assert(remove("matrix.mat") == 0);
    puts("MAT samples: 2 x 2 matrix restored");
    return 0;
}
