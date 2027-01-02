/* Local MPI operations used by PnetCDF for contiguous collective file I/O. */
#ifndef LMX_LOCAL_MPI_H
#define LMX_LOCAL_MPI_H
#include <stdint.h>
#include <stddef.h>

#define MPI_VERSION 3
#define MPI_MAX_ERROR_STRING 128
#define MPI_MAX_INFO_VAL 256
#define MPI_MAX_PROCESSOR_NAME 64
#define MPI_KEYVAL_INVALID (-1)
#define MPI_UNDEFINED (-2)
#define MPI_IN_PLACE ((void *)1)
#define MPI_BOTTOM NULL
#define MPI_COMM_NULL_COPY_FN NULL
#define MPI_INFO_NULL NULL
#define MPI_COMM_NULL NULL
#define MPI_FILE_NULL NULL
#define MPI_STATUSES_IGNORE NULL
#define MPI_OFFSET MPI_LONG_LONG_INT
#define MPI_COUNT MPI_LONG_LONG_INT
#define MPI_COMM_TYPE_SHARED 1
#define MPI_MODE_CREATE 1
#define MPI_MODE_EXCL 2
#define MPI_MODE_RDONLY 4
#define MPI_MODE_RDWR 8
enum {MPI_SUCCESS, MPI_ERR_ACCESS, MPI_ERR_AMODE, MPI_ERR_BAD_FILE,
      MPI_ERR_FILE_EXISTS, MPI_ERR_INFO_VALUE, MPI_ERR_IO, MPI_ERR_KEYVAL,
      MPI_ERR_NOT_SAME, MPI_ERR_NO_SPACE, MPI_ERR_NO_SUCH_FILE, MPI_ERR_QUOTA,
      MPI_ERR_READ_ONLY};
enum {MPI_DATATYPE_NULL, MPI_BYTE, MPI_CHAR, MPI_SIGNED_CHAR, MPI_UNSIGNED_CHAR, MPI_SHORT,
      MPI_UNSIGNED_SHORT, MPI_INT, MPI_UNSIGNED, MPI_LONG, MPI_UNSIGNED_LONG, MPI_LONG_LONG_INT,
      MPI_UNSIGNED_LONG_LONG, MPI_FLOAT, MPI_DOUBLE};
enum {MPI_COMBINER_NAMED, MPI_COMBINER_CONTIGUOUS, MPI_COMBINER_VECTOR, MPI_COMBINER_HVECTOR,
      MPI_COMBINER_INDEXED, MPI_COMBINER_HINDEXED, MPI_COMBINER_STRUCT, MPI_COMBINER_RESIZED,
      MPI_COMBINER_DUP, MPI_COMBINER_INDEXED_BLOCK, MPI_COMBINER_SUBARRAY, MPI_COMBINER_DARRAY,
      MPI_COMBINER_F90_INTEGER, MPI_COMBINER_F90_REAL, MPI_COMBINER_F90_COMPLEX};
enum {MPI_DISTRIBUTE_NONE, MPI_DISTRIBUTE_DFLT_DARG};
enum {MPI_MIN = 1, MPI_MAX};
typedef int MPI_Datatype, MPI_Group, MPI_Request, MPI_Fint;
typedef intptr_t MPI_Aint;
static inline MPI_Aint MPI_Aint_add(MPI_Aint base, MPI_Aint displacement) { return base + displacement; }
typedef long long MPI_Offset, MPI_Count;
typedef struct { int bytes; } MPI_Status;
typedef struct info *MPI_Info;
typedef struct lmx_mpi_file_handle *MPI_File;
typedef struct communicator *MPI_Comm;
#if defined(_WIN32) || defined(LMX_MPI_POSIX)
/* Single-rank by default. A launcher connects two ranks with anonymous pipes.
 * Accessors keep the ABI identical for DLL imports and static linking. */
MPI_Comm lmx_mpi_world(void);
MPI_Comm lmx_mpi_self(void);
int lmx_mpi_pair(int rank, uintptr_t incoming, uintptr_t outgoing);
#define MPI_COMM_WORLD lmx_mpi_world()
#define MPI_COMM_SELF lmx_mpi_self()
#else
extern struct communicator world, self;
#define MPI_COMM_WORLD (&world)
#define MPI_COMM_SELF (&self)
#endif
typedef int (*copy_fn)(MPI_Comm,int,void *,void *,void *,int *);
typedef int (*delete_fn)(MPI_Comm,int,void *,void *);

int MPI_Comm_rank(MPI_Comm,int *);
int MPI_Comm_size(MPI_Comm,int *);
int MPI_Comm_dup(MPI_Comm,MPI_Comm *);
int MPI_Comm_free(MPI_Comm *);
int MPI_Comm_split_type(MPI_Comm,int,int,MPI_Info,MPI_Comm *);
int MPI_Comm_create_keyval(copy_fn,delete_fn,int *,void *);
int MPI_Comm_free_keyval(int *);
int MPI_Comm_get_attr(MPI_Comm,int,void *,int *);
int MPI_Comm_set_attr(MPI_Comm,int,void *);
int MPI_Barrier(MPI_Comm);
int MPI_Bcast(void *,int,MPI_Datatype,int,MPI_Comm);
int MPI_Allgather(const void *,int,MPI_Datatype,void *,int,MPI_Datatype,MPI_Comm);
int MPI_Allreduce(const void *,void *,int,MPI_Datatype,int,MPI_Comm);
int MPI_Info_create(MPI_Info *);
int MPI_Info_free(MPI_Info *);
int MPI_Info_dup(MPI_Info,MPI_Info *);
int MPI_Info_get(MPI_Info,const char *,int,char *,int *);
int MPI_Info_set(MPI_Info,const char *,const char *);
int MPI_File_open(MPI_Comm,const char *,int,MPI_Info,MPI_File *);
int MPI_File_close(MPI_File *);
int MPI_File_get_info(MPI_File,MPI_Info *);
int MPI_File_set_view(MPI_File,MPI_Offset,MPI_Datatype,MPI_Datatype,const char *,MPI_Info);
int MPI_File_read_at(MPI_File,MPI_Offset,void *,int,MPI_Datatype,MPI_Status *);
int MPI_File_read_at_all(MPI_File,MPI_Offset,void *,int,MPI_Datatype,MPI_Status *);
int MPI_File_write_at(MPI_File,MPI_Offset,const void *,int,MPI_Datatype,MPI_Status *);
int MPI_File_write_at_all(MPI_File,MPI_Offset,const void *,int,MPI_Datatype,MPI_Status *);
int MPI_File_sync(MPI_File);
int MPI_Get_count(const MPI_Status *,MPI_Datatype,int *);
int MPI_Get_address(const void *,MPI_Aint *);
int MPI_Type_size(MPI_Datatype,int *);
int MPI_Type_size_x(MPI_Datatype,MPI_Count *);
int MPI_Type_get_envelope(MPI_Datatype,int *,int *,int *,int *);
int MPI_Error_class(int,int *);
int MPI_Error_string(int,char *,int *);

/* A new datatype, communication pattern or file operation must be
 * implemented before an additional entry point can depend on it. */
#if defined(_WIN32) || defined(__DJGPP__) || defined(LMX_MPI_POSIX)
#define UNSUPPORTED(name) MPI_ERR_IO
#else
__attribute__((import_module("lmx_mpi"), import_name("unsupported"), noreturn))
void unsupported(const char *);
#define UNSUPPORTED(name) (unsupported(#name), MPI_ERR_IO)
#endif
#define MPI_Type_get_contents(...) UNSUPPORTED(MPI_Type_get_contents)
#define MPI_Type_contiguous(...) UNSUPPORTED(MPI_Type_contiguous)
#define MPI_Type_create_hvector(...) UNSUPPORTED(MPI_Type_create_hvector)
#define MPI_Type_create_hindexed(...) UNSUPPORTED(MPI_Type_create_hindexed)
#define MPI_Type_vector(...) UNSUPPORTED(MPI_Type_vector)
#define MPI_Type_dup(...) UNSUPPORTED(MPI_Type_dup)
#define MPI_Type_commit(...) UNSUPPORTED(MPI_Type_commit)
#define MPI_Type_free(...) UNSUPPORTED(MPI_Type_free)
#define MPI_Comm_split(...) UNSUPPORTED(MPI_Comm_split)
#define MPI_Comm_group(...) UNSUPPORTED(MPI_Comm_group)
#define MPI_Comm_create(...) UNSUPPORTED(MPI_Comm_create)
#define MPI_Group_free(...) UNSUPPORTED(MPI_Group_free)
#define MPI_Group_incl(...) UNSUPPORTED(MPI_Group_incl)
#define MPI_File_delete(...) UNSUPPORTED(MPI_File_delete)
#define MPI_File_set_size(...) UNSUPPORTED(MPI_File_set_size)
#define MPI_Irecv(...) UNSUPPORTED(MPI_Irecv)
#define MPI_Recv(...) UNSUPPORTED(MPI_Recv)
#define MPI_Isend(...) UNSUPPORTED(MPI_Isend)
#define MPI_Send(...) UNSUPPORTED(MPI_Send)
#define MPI_Waitall(...) UNSUPPORTED(MPI_Waitall)
#define MPI_Pack(...) UNSUPPORTED(MPI_Pack)
#define MPI_Unpack(...) UNSUPPORTED(MPI_Unpack)
#endif
