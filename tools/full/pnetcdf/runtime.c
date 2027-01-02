/* Local PnetCDF communicator. Ranks have separate address spaces and open
 * independent file descriptors. Only the transport is platform-specific. */
#include <pnetcdf.h>
#include <fcntl.h>
#include <unistd.h>
#include <errno.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <limits.h>

#if defined(LMX_MPI_POSIX)
#include "sockets.h"
#define REQUIRE(test) do { if (!(test)) return MPI_ERR_IO; } while (0)
#elif defined(_WIN32)
#include "exchange.h"
#define REQUIRE(test) do { if (!(test)) return MPI_ERR_IO; } while (0)
#elif defined(__DJGPP__)
/* A DOS process has its own single-rank communicator. MPI collectives
 * complete locally. Reject attempts to use a foreign transport. */
#define REQUIRE(test) do { if (!(test)) return MPI_ERR_IO; } while (0)
#define exchange(...) MPI_ERR_NOT_SAME
/* Each file has a private descriptor. llseek keeps MPI_Offset at 64 bits. */
static ssize_t dos_read_at(int fd, void *dst, size_t len, MPI_Offset pos)
{
    if (llseek(fd, pos, SEEK_SET) != pos) return -1;
    return read(fd, dst, len);
}
static ssize_t dos_write_at(int fd, const void *src, size_t len, MPI_Offset pos)
{
    if (llseek(fd, pos, SEEK_SET) != pos) return -1;
    return write(fd, src, len);
}
#define pread dos_read_at
#define pwrite dos_write_at
#else
__attribute__((import_module("lmx_mpi"), import_name("exchange")))
void wasi_exchange(int tag, const void *src, void *dst, int bytes);
static int exchange(int tag, const void *src, void *dst, int bytes) {
    wasi_exchange(tag, src, dst, bytes); /* Node throws on transport failure */
    return MPI_SUCCESS;
}
#define REQUIRE(test) do { if (!(test)) unsupported(__func__); } while (0)
#endif

#define CHECK(call) do { int result = (call); if (result != 0) return result; } while (0)

enum {KEYS=4};
struct communicator { int rank, size; void *attr[KEYS]; unsigned present; };
#if defined(_WIN32) || defined(LMX_MPI_POSIX)
static struct communicator world = {0,1}, self = {0,1};
MPI_Comm lmx_mpi_world(void) { return &world; }
MPI_Comm lmx_mpi_self(void) { return &self; }
int lmx_mpi_pair(int rank, uintptr_t read_pipe, uintptr_t write_pipe) {
    REQUIRE(rank == 0 || rank == 1);
#ifdef LMX_MPI_POSIX
    REQUIRE(read_pipe <= INT_MAX && write_pipe <= INT_MAX);
    incoming = (int)read_pipe;
    outgoing = (int)write_pipe;
#else
    REQUIRE(read_pipe && write_pipe);
    incoming = (HANDLE)read_pipe;
    outgoing = (HANDLE)write_pipe;
#endif
    my_rank = world.rank = rank;
    world.size = 2;
    return MPI_SUCCESS;
}
#elif defined(__DJGPP__)
struct communicator world = {0,1}, self = {0,1};
#else
struct communicator world, self;
#endif
static struct { copy_fn copy; delete_fn release; void *data; } attrs[KEYS];
static int keys;

int MPI_Comm_create_keyval(copy_fn copy, delete_fn release, int *key, void *data) {
    REQUIRE(keys < KEYS);
    *key = keys++;
    attrs[*key].copy = copy;
    attrs[*key].release = release;
    attrs[*key].data = data;
    return MPI_SUCCESS;
}
int MPI_Comm_free_keyval(int *key) {
    REQUIRE(*key >= 0 && *key < keys);
    *key = MPI_KEYVAL_INVALID; /* existing attributes retain their callbacks */
    return MPI_SUCCESS;
}
int MPI_Comm_rank(MPI_Comm c, int *rank) { *rank = c->rank; return MPI_SUCCESS; }
int MPI_Comm_size(MPI_Comm c, int *size) { *size = c->size; return MPI_SUCCESS; }
int MPI_Comm_get_attr(MPI_Comm c, int key, void *data, int *found) {
    REQUIRE(key >= 0 && key < keys);
    *found = !!(c->present & (1u << key));
    if (*found) *(void **)data = c->attr[key];
    return MPI_SUCCESS;
}
int MPI_Comm_set_attr(MPI_Comm c, int key, void *data) {
    REQUIRE(key >= 0 && key < keys);
    if ((c->present & (1u << key)) && attrs[key].release)
        CHECK(attrs[key].release(c, key, c->attr[key], attrs[key].data));
    c->present |= 1u << key;
    c->attr[key] = data;
    return MPI_SUCCESS;
}
static int release_attrs(MPI_Comm c) {
    for (int i = 0; i < keys; i++)
        if ((c->present & (1u << i)) && attrs[i].release)
            CHECK(attrs[i].release(c, i, c->attr[i], attrs[i].data));
    c->present = 0;
    return MPI_SUCCESS;
}
static MPI_Comm new_comm(MPI_Comm c) {
    MPI_Comm result = calloc(1, sizeof(*result));
    if (!result) return NULL;
    result->rank = c->rank;
    result->size = c->size;
    return result;
}
int MPI_Comm_dup(MPI_Comm c, MPI_Comm *out) {
    *out = new_comm(c);
    REQUIRE(*out);
    for (int i = 0; i < keys; i++) {
        if (!(c->present & (1u << i)) || !attrs[i].copy) continue;
        int present = 0;
        void *value;
        CHECK(attrs[i].copy(c, i, attrs[i].data, c->attr[i], &value, &present));
        if (present) CHECK(MPI_Comm_set_attr(*out, i, value));
    }
    return MPI_SUCCESS;
}
int MPI_Comm_free(MPI_Comm *c) {
    REQUIRE(*c && *c != MPI_COMM_SELF && *c != MPI_COMM_WORLD);
    CHECK(release_attrs(*c));
    free(*c);
    *c = MPI_COMM_NULL;
    return MPI_SUCCESS;
}
int MPI_Comm_split_type(MPI_Comm c, int kind, int key, MPI_Info info, MPI_Comm *out) {
    /* Both ranks execute on the same machine. */
    REQUIRE(kind == MPI_COMM_TYPE_SHARED && key == 0 && !info);
    *out = new_comm(c);
    REQUIRE(*out);
    return MPI_SUCCESS;
}

static int item_size(MPI_Datatype type) {
    static const unsigned char sizes[] = {0,1,1,1,1,2,2,4,4,sizeof(long),sizeof(long),8,8,4,8};
    if (type <= 0 || type >= (int)sizeof(sizes)) return 0;
    return sizes[type];
}
static int length(int count, MPI_Datatype type) {
    const int size = item_size(type);
    if (!size || count < 0 || count > INT_MAX / size) return -1;
    return count * size;
}
int MPI_Type_size(MPI_Datatype type, int *size) { *size = item_size(type); REQUIRE(*size); return MPI_SUCCESS; }
int MPI_Type_size_x(MPI_Datatype type, MPI_Count *size) { *size = item_size(type); REQUIRE(*size); return MPI_SUCCESS; }
int MPI_Type_get_envelope(MPI_Datatype type, int *ints, int *adds, int *types, int *combiner) {
    REQUIRE(item_size(type));
    *ints = *adds = *types = 0;
    *combiner = MPI_COMBINER_NAMED;
    return MPI_SUCCESS;
}
int MPI_Get_address(const void *address, MPI_Aint *ptr) { *ptr = (MPI_Aint)address; return MPI_SUCCESS; }
int MPI_Get_count(const MPI_Status *status, MPI_Datatype type, int *count) {
    int n = item_size(type);
    REQUIRE(n);
    *count = status->bytes % n ? MPI_UNDEFINED : status->bytes / n;
    return MPI_SUCCESS;
}
int MPI_Error_class(int code, int *kind) { *kind = code; return MPI_SUCCESS; }
int MPI_Error_string(int code, char *msg, int *size) {
    *size = snprintf(msg, MPI_MAX_ERROR_STRING, "Local MPI error %d", code);
    return MPI_SUCCESS;
}
int MPI_Barrier(MPI_Comm c) {
    if (c->size == 2) return exchange(1, NULL, NULL, 0);
    return MPI_SUCCESS;
}
int MPI_Bcast(void *data, int count, MPI_Datatype type, int root, MPI_Comm c) {
    int bytes = length(count, type);
    REQUIRE(bytes >= 0 && root >= 0 && root < c->size);
    if (c->size == 2)
        return exchange(2 + root, c->rank == root ? data : NULL, c->rank == root ? NULL : data, bytes);
    return MPI_SUCCESS;
}
int MPI_Allgather(const void *src, int n, MPI_Datatype t, void *dst, int n2, MPI_Datatype t2, MPI_Comm c) {
    REQUIRE(t == t2 && n == n2);
    int bytes = length(n, t);
    REQUIRE(bytes >= 0);
    void *mine = (char *)dst + c->rank * bytes;
    if (src != MPI_IN_PLACE) memcpy(mine, src, bytes);
    if (c->size == 2) return exchange(4, mine, (char *)dst + (1 - c->rank) * bytes, bytes);
    return MPI_SUCCESS;
}
int MPI_Allreduce(const void *src, void *dst, int n, MPI_Datatype t, int op, MPI_Comm c) {
    REQUIRE(op == MPI_MIN || op == MPI_MAX);
    const int bytes = length(n, t);
    REQUIRE(bytes >= 0);
    if (src != MPI_IN_PLACE) memcpy(dst, src, bytes);
    if (c->size == 1 || !bytes) return MPI_SUCCESS;
    void *peer = malloc(bytes);
    REQUIRE(peer);
    int rc = exchange(100 * op + t, dst, peer, bytes);
    if (rc) { free(peer); return rc; }
#define REDUCE(T) do { \
    T *a = dst, *b = peer; \
    for (int i = 0; i < n; i++) \
        if (op == MPI_MIN ? a[i] > b[i] : a[i] < b[i]) a[i] = b[i]; \
} while (0)
    switch (t) {
        case MPI_INT: REDUCE(int); break;
        case MPI_LONG_LONG_INT: REDUCE(long long); break;
        default: free(peer); return UNSUPPORTED(MPI_Allreduce);
    }
    free(peer);
    return MPI_SUCCESS;
}

struct info {
    int count;
    struct { char key[128], value[MPI_MAX_INFO_VAL + 1]; } pairs[64];
};
int MPI_Info_create(MPI_Info *out) {
    *out = calloc(1, sizeof(**out));
    return *out ? MPI_SUCCESS : MPI_ERR_IO;
}
int MPI_Info_free(MPI_Info *p) {
    free(*p);
    *p = MPI_INFO_NULL;
    return MPI_SUCCESS;
}
int MPI_Info_dup(MPI_Info from, MPI_Info *out) {
    CHECK(MPI_Info_create(out));
    if (from) **out = *from;
    return MPI_SUCCESS;
}
int MPI_Info_get(MPI_Info p, const char *key, int max, char *value, int *found) {
    REQUIRE(max >= 0);
    *found = 0;
    if (!p) return MPI_SUCCESS;
    for (int i = 0; i < p->count; i++)
        if (!strcmp(key, p->pairs[i].key)) {
            *found = 1;
            snprintf(value, (size_t)max + 1, "%s", p->pairs[i].value);
            break;
        }
    return MPI_SUCCESS;
}
int MPI_Info_set(MPI_Info p, const char *key, const char *value) {
    REQUIRE(p && strlen(key) < sizeof(p->pairs[0].key) && strlen(value) <= MPI_MAX_INFO_VAL);
    int i = 0;
    while (i < p->count && strcmp(key, p->pairs[i].key)) ++i;
    REQUIRE(i < 64);
    if (i == p->count) p->count++;
    strcpy(p->pairs[i].key, key);
    strcpy(p->pairs[i].value, value);
    return MPI_SUCCESS;
}

/* Separate fd per worker, one preopened directory for a single new dataset. */
struct lmx_mpi_file_handle { int fd; MPI_Offset view; int collective; };
static int io_status(void) {
    if (errno == EEXIST) return MPI_ERR_FILE_EXISTS;
    if (errno == ENOENT) return MPI_ERR_NO_SUCH_FILE;
    if (errno == EACCES) return MPI_ERR_ACCESS;
    return MPI_ERR_IO;
}
int MPI_File_open(MPI_Comm c, const char *path, int mode, MPI_Info info, MPI_File *out) {
    REQUIRE(!(mode & ~(MPI_MODE_CREATE|MPI_MODE_EXCL|MPI_MODE_RDONLY|MPI_MODE_RDWR)));
    int flags = (mode & MPI_MODE_RDWR) ? O_RDWR : O_RDONLY;
#ifdef __DJGPP__
    flags |= O_BINARY;
#endif
    int error = 0, fd = -1;
    if (c->rank == 0) {
        int create = (mode & MPI_MODE_CREATE) ? O_CREAT : 0;
        if (mode & MPI_MODE_EXCL) create |= O_EXCL;
        fd = open(path, flags | create, 0600);
        if (fd < 0) error = io_status();
    }
    CHECK(MPI_Bcast(&error, 1, MPI_INT, 0, c));
    if (error) return error;
    if (c->rank && (fd = open(path, flags)) < 0) error = io_status();
    CHECK(MPI_Allreduce(MPI_IN_PLACE, &error, 1, MPI_INT, MPI_MAX, c));
    if (error) { if (fd >= 0) close(fd); return error; }
    *out = calloc(1, sizeof(**out));
    REQUIRE(*out);
    (*out)->fd = fd;
    (*out)->collective = c->size == 2;
    return MPI_SUCCESS;
}
static int fence(MPI_File file, int code) {
    if (file->collective) return exchange(code, NULL, NULL, 0);
    return MPI_SUCCESS;
}
int MPI_File_close(MPI_File *file) {
    int rc = close((*file)->fd);
    int peer = fence(*file, 5);
    free(*file);
    *file = MPI_FILE_NULL;
    return rc ? MPI_ERR_IO : peer;
}
int MPI_File_sync(MPI_File file) {
    int rc = fsync(file->fd);
    int peer = fence(file, 6);
    return rc ? MPI_ERR_IO : peer;
}
int MPI_File_get_info(MPI_File file, MPI_Info *out) { return MPI_Info_create(out); }
int MPI_File_set_view(MPI_File file, MPI_Offset view, MPI_Datatype unit, MPI_Datatype type,
                      const char *rep, MPI_Info info) {
    REQUIRE(view >= 0 && unit == MPI_BYTE && type == MPI_BYTE && !strcmp(rep, "native"));
    file->view = view;
    return fence(file, 7);
}
int MPI_File_read_at(MPI_File file, MPI_Offset off, void *dst, int count, MPI_Datatype type, MPI_Status *status) {
    int bytes = length(count, type), done = 0;
    REQUIRE(bytes >= 0 && off >= 0 && off <= LLONG_MAX - file->view - bytes);
    while (done < bytes) {
        ssize_t n = pread(file->fd, (char *)dst + done, bytes - done, file->view + off + done);
        if (n < 0) return io_status();
        if (!n) break;
        done += (int)n;
    }
    if (status) status->bytes = done;
    return MPI_SUCCESS;
}
int MPI_File_read_at_all(MPI_File f, MPI_Offset off, void *dst, int n, MPI_Datatype t, MPI_Status *s) {
    int rc = MPI_File_read_at(f, off, dst, n, t, s);
    CHECK(fence(f, 8));
    return rc;
}
int MPI_File_write_at(MPI_File file, MPI_Offset off, const void *src, int count, MPI_Datatype type, MPI_Status *status) {
    int bytes = length(count, type), done = 0;
    REQUIRE(bytes >= 0 && off >= 0 && off <= LLONG_MAX - file->view - bytes);
    while (done < bytes) {
        ssize_t n = pwrite(file->fd, (const char *)src + done, bytes - done, file->view + off + done);
        if (n <= 0) return io_status();
        done += (int)n;
    }
    if (status) status->bytes = done;
    return MPI_SUCCESS;
}
int MPI_File_write_at_all(MPI_File f, MPI_Offset off, const void *src, int n, MPI_Datatype t, MPI_Status *s) {
    int rc = MPI_File_write_at(f, off, src, n, t, s);
    CHECK(fence(f, 9));
    return rc;
}

#if !defined(_WIN32) && !defined(__DJGPP__) && !defined(LMX_MPI_POSIX)
int lmx_pnetcdf(int rank, int size, int *src, int *dst) {
    REQUIRE((rank == 0 || rank == 1) && size >= 2 && size <= 65536);
    world.rank = rank;
    world.size = 2;
    self.size = 1;
    const char *path = "/job/vector.nc";
    int id, dim, var;
    CHECK(ncmpi_create(MPI_COMM_WORLD, path, NC_NOCLOBBER, MPI_INFO_NULL, &id));
    CHECK(ncmpi_def_dim(id, "rank", size, &dim));
    CHECK(ncmpi_def_var(id, "value", NC_INT, 1, &dim, &var));
    CHECK(ncmpi_enddef(id));
    const MPI_Offset mid = size / 2;
    MPI_Offset start = rank ? mid : 0, count = rank ? size - mid : mid;
    CHECK(ncmpi_put_vara_int_all(id, var, &start, &count, src));
    CHECK(ncmpi_close(id));
    /* Read the peer's slice, never the data this worker wrote. */
    CHECK(ncmpi_open(MPI_COMM_WORLD, path, NC_NOWRITE, MPI_INFO_NULL, &id));
    CHECK(ncmpi_inq_varid(id, "value", &var));
    start = rank ? 0 : mid;
    count = rank ? mid : size - mid;
    CHECK(ncmpi_get_vara_int_all(id, var, &start, &count, dst));
    CHECK(ncmpi_close(id));
    CHECK(release_attrs(&world));
    CHECK(release_attrs(&self));
    return NC_NOERR;
}
#endif
