/* Both processes write disjoint elements of the same CDF variable and
   reopen the file to read each other's value. Works with either link mode. */
#include <windows.h>
#include <pnetcdf.h>
#include <stdio.h>
#include <stdlib.h>

#define CHECK(expr) do { int status=(expr); if (status != 0) { \
    fprintf(stderr, "rank %d failed %s (%d)\n", rank, #expr, status); return 1; } } while (0)

static int run_rank(const char *path, int rank, HANDLE incoming, HANDLE outgoing) {
    CHECK(lmx_mpi_pair(rank, (uintptr_t)incoming, (uintptr_t)outgoing));
    int id, dim, var, value=41+rank;
    MPI_Offset start=rank, count=1;
    MPI_Comm comm=lmx_mpi_world();
    CHECK(ncmpi_create(comm, path, NC_NOCLOBBER, MPI_INFO_NULL, &id));
    CHECK(ncmpi_def_dim(id, "rank", 2, &dim));
    CHECK(ncmpi_def_var(id, "value", NC_INT, 1, &dim, &var));
    CHECK(ncmpi_enddef(id));
    CHECK(ncmpi_put_vara_int_all(id, var, &start, &count, &value));
    CHECK(ncmpi_close(id));
    CHECK(ncmpi_open(comm, path, NC_NOWRITE, MPI_INFO_NULL, &id));
    CHECK(ncmpi_inq_varid(id, "value", &var));
    start=1-rank;
    value=0;
    CHECK(ncmpi_get_vara_int_all(id, var, &start, &count, &value));
    CHECK(ncmpi_close(id));
    return value != 42-rank;
}

int main(int argc, char **argv) {
    if (argc == 4)
        return run_rank(argv[1], 1, (HANDLE)(uintptr_t)strtoul(argv[2], NULL, 10),
                        (HANDLE)(uintptr_t)strtoul(argv[3], NULL, 10));
    char exe[MAX_PATH], path[MAX_PATH], args[2*MAX_PATH+80];
    HANDLE in0, out0, in1, out1;
    SECURITY_ATTRIBUTES sa={sizeof sa,NULL,TRUE};
    STARTUPINFOA start={sizeof start};
    PROCESS_INFORMATION child;
    if (!GetModuleFileNameA(NULL,exe,sizeof exe) ||
        !GetTempFileNameA(".","lmx",0,path) || !DeleteFileA(path) ||
        !CreatePipe(&in0,&out1,&sa,0) || !CreatePipe(&in1,&out0,&sa,0) ||
        !SetHandleInformation(in0,HANDLE_FLAG_INHERIT,0) ||
        !SetHandleInformation(out0,HANDLE_FLAG_INHERIT,0)) return 2;
    snprintf(args,sizeof args,"\"%s\" \"%s\" %lu %lu",exe,path,
             (unsigned long)(uintptr_t)in1,(unsigned long)(uintptr_t)out1);
    if (!CreateProcessA(exe,args,NULL,NULL,TRUE,0,NULL,NULL,&start,&child)) return 3;
    CloseHandle(in1);
    CloseHandle(out1);
    CloseHandle(child.hThread);
    int rc=run_rank(path,0,in0,out0);
    CloseHandle(in0);
    CloseHandle(out0);
    DWORD peer;
    if (WaitForSingleObject(child.hProcess,30000)!=WAIT_OBJECT_0 ||
        !GetExitCodeProcess(child.hProcess,&peer) || peer!=0) rc=4;
    CloseHandle(child.hProcess);
    DeleteFileA(path);
    if (!rc) puts("PnetCDF NT: two processes wrote and read each other's CDF elements");
    return rc;
}
