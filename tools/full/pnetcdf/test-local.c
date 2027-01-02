/* Use the final shared library. Each process reopens the dataset and reads
 * only the other process's contribution. */
#ifdef _WIN32
#define main windows_pair
#include "../nt/test-pair.c"
#undef main
#include <io.h>
#include <string.h>

extern void *kopen(const char *, int *);
extern int kclose(void *);

int main(int argc, char **argv) {
    if (argc == 1) {
        int fd = -1;
        void *handle = kopen("sample.zip", &fd);
        if (!handle || fd < 0) return 5;
        char magic[4];
        int ok = _read(fd, magic, sizeof magic) == sizeof magic && !memcmp(magic, "PK\003\004", 4);
        if (_close(fd) || kclose(handle) || !ok) return 6;
        puts("klib: opened and read the ZIP header");
    }
    return windows_pair(argc, argv);
}
#else
#include <pnetcdf.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/socket.h>
#include <sys/wait.h>
#include <unistd.h>

#define CHECK(expr) do { int status = (expr); if (status) { \
    fprintf(stderr, "rank %d failed %s (%d)\n", rank, #expr, status); return 1; } } while (0)

static int run_rank(const char *path, int rank, int fd) {
    CHECK(lmx_mpi_pair(rank, fd, fd));
    int id, dim, var;
    long value = 4294967296L + rank;
    MPI_Offset start = rank, count = 1;
    CHECK(ncmpi_create(MPI_COMM_WORLD, path, NC_64BIT_DATA | NC_NOCLOBBER, MPI_INFO_NULL, &id));
    CHECK(ncmpi_def_dim(id, "rank", 2, &dim));
    CHECK(ncmpi_def_var(id, "value", NC_INT64, 1, &dim, &var));
    CHECK(ncmpi_enddef(id));
    CHECK(ncmpi_put_vara_long_all(id, var, &start, &count, &value));
    CHECK(ncmpi_close(id));
    CHECK(ncmpi_open(MPI_COMM_WORLD, path, NC_NOWRITE, MPI_INFO_NULL, &id));
    CHECK(ncmpi_inq_varid(id, "value", &var));
    start = 1 - rank;
    value = 0;
    CHECK(ncmpi_get_vara_long_all(id, var, &start, &count, &value));
    CHECK(ncmpi_close(id));
    return value != 4294967297L - rank;
}

int main(void) {
    char path[] = "pair-XXXXXX";
    int fd = mkstemp(path), sockets[2];
    if (fd < 0 || close(fd) || unlink(path) || socketpair(AF_UNIX, SOCK_STREAM, 0, sockets)) return 2;
    pid_t pid = fork();
    if (pid < 0) return 3;
    int rank = pid == 0;
    close(sockets[1-rank]);
    int result = run_rank(path, rank, sockets[rank]);
    close(sockets[rank]);
    if (rank) _exit(result);
    int status;
    if (waitpid(pid, &status, 0) != pid || !WIFEXITED(status) || WEXITSTATUS(status)) result = 4;
    FILE *file = fopen(path, "rb");
    char magic[4];
    if (!file || fread(magic, 1, sizeof magic, file) != sizeof magic || memcmp(magic, "CDF\005", 4))
        result = 5;
    if (file) fclose(file);
    if (unlink(path)) result = 6;
    if (!result) puts("PnetCDF: both ranks read the peer's 64-bit CDF-5 value");
    return result;
}
#endif
