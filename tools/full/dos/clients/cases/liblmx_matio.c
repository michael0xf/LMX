#include "common.h"
#include "matio.h"

int main(void)
{
    int32_t src[] = {-123, 0, 42};
    size_t dims[] = {3, 1};
    mat_t *f = Mat_CreateVer("vector.mat", NULL, MAT_FT_MAT5);
    CHECK(f);
    matvar_t *v = Mat_VarCreate("values", MAT_C_INT32, MAT_T_INT32, 2, dims, src, 0);
    CHECK(v && !Mat_VarWrite(f, v, MAT_COMPRESSION_NONE));
    Mat_VarFree(v);
    CHECK(!Mat_Close(f));
    f = Mat_Open("vector.mat", MAT_ACC_RDONLY);
    CHECK(f);
    v = Mat_VarRead(f, "values");
    CHECK(v && v->data && v->data_type == MAT_T_INT32 && v->nbytes == sizeof src);
    int32_t *dst = v->data;
    printf("%d %d %d", (int)dst[0], (int)dst[1], (int)dst[2]);
    Mat_VarFree(v);
    CHECK(!Mat_Close(f));
    return 0;
}
