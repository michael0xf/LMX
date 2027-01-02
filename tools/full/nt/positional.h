/* The PnetCDF backend owns one binary descriptor per rank. */
#ifndef LMX_NT_FILE_IO_H
#define LMX_NT_FILE_IO_H
#include <stdio.h>
#include <string.h>
#include <fcntl.h>
#include <io.h>
#include <unistd.h>
#include <sys/stat.h>
static inline int lmx_open_file(const char *path,int flags,...) {
    return _open(path,flags|_O_BINARY,_S_IREAD|_S_IWRITE);
}
#define open lmx_open_file
static inline int lmx_pread(int fd,void *dst,unsigned len,long long off) {
    if (_lseeki64(fd,off,SEEK_SET)<0) return -1;
    return _read(fd,dst,len);
}
static inline int lmx_pwrite(int fd,const void *src,unsigned len,long long off) {
    if (_lseeki64(fd,off,SEEK_SET)<0) return -1;
    return _write(fd,src,len);
}
#define pread lmx_pread
#define pwrite lmx_pwrite
#define fsync _commit
int lmx_nt_ftruncate(int fd, long long size);
int lmx_nt_truncate(const char *path, long long size);
#undef ftruncate
#undef truncate
#define ftruncate lmx_nt_ftruncate
#define truncate lmx_nt_truncate
#endif
