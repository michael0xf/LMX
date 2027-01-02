#include "common.h"
extern int ncmpi_inq_file_format(const char *, int *);

int main(void)
{
    /* This independent PnetCDF operation works with both the MPI runtime
       and the local MPI-IO port, without host MPI headers or mpiexec. */
    const unsigned char headers[][8] = {"CDF\1", "CDF\2", "CDF\5"};
    for (int i = 0; i < 3; i++) {
        int format = 0;
        CHECK(save("data.nc", headers[i], 8));
        CHECK(!ncmpi_inq_file_format("data.nc", &format));
        printf("%s%d", i ? " " : "", format);
    }
    return 0;
}
