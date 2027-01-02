#include "common.h"
typedef struct mat_t mat_t;
typedef struct matvar_t matvar_t;
enum { MAT_FT_MAT5 = 0x0100, MAT_T_INT32 = 5, MAT_C_INT32 = 12 };
extern mat_t *Mat_CreateVer(const char *, const char *, int);
extern mat_t *Mat_Open(const char *, int);
extern int Mat_Close(mat_t *);
extern matvar_t *Mat_VarCreate(const char *, int, int, int, size_t *, void *, int);
extern int Mat_VarWrite(mat_t *, matvar_t *, int);
extern matvar_t *Mat_VarReadInfo(mat_t *, const char *);
extern int Mat_VarReadDataLinear(mat_t *, matvar_t *, void *, int, int, int);
extern void Mat_VarFree(matvar_t *);

int main(void)
{
    int32_t src[] = {-123, 0, 42}, dst[3] = {0};
    size_t dims[] = {3, 1};
    mat_t *f = Mat_CreateVer("vector.mat", NULL, MAT_FT_MAT5);
    CHECK(f);
    matvar_t *v = Mat_VarCreate("values", MAT_C_INT32, MAT_T_INT32, 2, dims, src, 0);
    CHECK(v && !Mat_VarWrite(f, v, 0));
    Mat_VarFree(v);
    CHECK(!Mat_Close(f));
    f = Mat_Open("vector.mat", 0);
    CHECK(f);
    v = Mat_VarReadInfo(f, "values");
    CHECK(v && !Mat_VarReadDataLinear(f, v, dst, 0, 1, 3));
    printf("%d %d %d", (int)dst[0], (int)dst[1], (int)dst[2]);
    Mat_VarFree(v);
    CHECK(!Mat_Close(f));
    return 0;
}
